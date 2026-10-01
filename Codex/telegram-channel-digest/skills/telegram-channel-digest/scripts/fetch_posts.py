#!/usr/bin/env python3
"""Fetch recent public Telegram channel posts configured in channels.json."""

import argparse
import json
import re
import sys
from pathlib import Path

import requests
from bs4 import BeautifulSoup


SKILL_DIR = Path(__file__).resolve().parent.parent
CHANNELS_FILE = SKILL_DIR / "channels.json"
USERNAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]{3,31}$")
SERVICE_RE = re.compile(r"\bpinned\s+(?:a|an|the)\b", re.IGNORECASE)


def load_channels():
    data = json.loads(CHANNELS_FILE.read_text(encoding="utf-8"))
    channels = data.get("channels", [])
    for channel in channels:
        if not USERNAME_RE.fullmatch(channel.get("username", "")):
            raise ValueError(f"Invalid Telegram username: {channel.get('username')!r}")
    return channels


def resolve_channel(name, channels):
    query = name.strip().removeprefix("@").casefold()
    for channel in channels:
        names = [channel["name"], channel["username"], *channel.get("aliases", [])]
        if query in (item.strip().removeprefix("@").casefold() for item in names):
            return channel
    raise ValueError(f"Unknown saved channel: {name}. Run --list or add it to channels.json.")


def parse_page(html, username):
    soup = BeautifulSoup(html, "html.parser")
    posts = []
    for node in soup.select("div.tgme_widget_message[data-post]"):
        ref = node.get("data-post", "")
        if not ref.startswith(username + "/"):
            continue
        try:
            post_id = int(ref.rsplit("/", 1)[1])
        except ValueError:
            continue
        body = node.select_one(".tgme_widget_message_text")
        text = body.get_text("\n", strip=True) if body else ""
        if not text:
            service = node.select_one(".tgme_widget_message_service")
            text = service.get_text(" ", strip=True) if service else ""
        if SERVICE_RE.search(text):
            continue
        timestamp = node.select_one("time[datetime]")
        posts.append(
            {
                "id": post_id,
                "url": f"https://t.me/{username}/{post_id}",
                "date": timestamp.get("datetime") if timestamp else None,
                "text": text,
                "has_media": bool(
                    node.select_one(
                        ".tgme_widget_message_photo_wrap, "
                        ".tgme_widget_message_video_player, "
                        ".tgme_widget_message_document_wrap"
                    )
                ),
            }
        )
    return posts


def fetch_posts(username, count):
    session = requests.Session()
    session.headers["User-Agent"] = "Mozilla/5.0 (compatible; TelegramChannelDigest/1.0)"
    posts = {}
    before = None
    skipped = 0
    while len(posts) < count:
        params = {"before": before} if before is not None else None
        response = session.get(f"https://t.me/s/{username}", params=params, timeout=30)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        batch_nodes = soup.select("div.tgme_widget_message[data-post]")
        if not batch_nodes:
            break
        batch = parse_page(response.text, username)
        skipped += len(batch_nodes) - len(batch)
        for post in batch:
            posts[post["id"]] = post
        ids = []
        for node in batch_nodes:
            try:
                ids.append(int(node["data-post"].rsplit("/", 1)[1]))
            except ValueError:
                pass
        oldest = min(ids) if ids else None
        if oldest is None or oldest == before:
            break
        before = oldest
    result = sorted(posts.values(), key=lambda post: post["id"], reverse=True)[:count]
    return result, skipped


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="List saved channels")
    parser.add_argument("--channel", help="Saved channel name, alias, or @username")
    parser.add_argument("--count", type=int, default=20, help="Number of recent posts (1–500)")
    parser.add_argument("--output", type=Path, help="Write JSON to this file")
    args = parser.parse_args()
    try:
        channels = load_channels()
        if args.list:
            for channel in channels:
                print(f"{channel['name']} — @{channel['username']}")
            return 0
        if not args.channel:
            parser.error("--channel is required unless --list is used")
        if not 1 <= args.count <= 500:
            parser.error("--count must be between 1 and 500")
        channel = resolve_channel(args.channel, channels)
        posts, skipped = fetch_posts(channel["username"], args.count)
        payload = {"channel": channel, "requested": args.count, "returned": len(posts),
                   "skipped_service_messages": skipped, "posts": posts}
        serialized = json.dumps(payload, ensure_ascii=False, indent=2)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(serialized, encoding="utf-8")
            print(f"Saved {len(posts)} posts to {args.output} ({skipped} service messages skipped)")
        else:
            print(serialized)
        return 0 if len(posts) == args.count else 2
    except (ValueError, requests.RequestException, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
