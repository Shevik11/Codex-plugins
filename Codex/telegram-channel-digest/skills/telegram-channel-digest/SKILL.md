---
name: telegram-channel-digest
description: Read a chosen number of recent posts from a saved public Telegram channel and present linked one-line topics grouped by subject. Use for digest requests or terse channel-and-count requests such as "Ціна держави 90".
---

# Telegram channel digest

Use this skill for public Telegram channels saved in `channels.json`. The starting channel is **Ціна держави** (`costukraine`). A saved display name, alias, or `@username` can identify a channel.

Interpret a bare saved channel name plus a number (for example, `Ціна держави 90`) as a request for that many latest posts, grouped by subject.

## Fetch posts

Run `scripts/fetch_posts.py --list` to see saved channels. For a digest, run:

```text
python scripts/fetch_posts.py --channel "Ціна держави" --count 90 --output <workspace-work-file>.json
```

Resolve the paths relative to this `SKILL.md` directory. The script fetches public `t.me/s/<username>` pages and stores the full text, post URL, ID, and timestamp. It skips Telegram service messages such as pin notices. Read the generated JSON and confirm the returned count. If the script cannot reach Telegram, request network permission where available or use a browsing tool to read the public channel. Do not silently invent missing posts.

If the user names an unsaved channel, ask for its public `t.me/<username>` link when the username cannot be determined. When the user supplies a link, add the channel and any requested aliases to `channels.json`, then fetch it. Do not use or request Telegram login credentials. Private channels and the user's exact unread boundary are outside the public page; explain that the result is the latest *N* public posts, unless the user supplies a boundary.

## Present the digest

Group posts by **subject**, not publication date. Choose a small set of useful categories based on the actual posts, such as Україна: економіка й бізнес, Війна й оборона, Світова економіка й політика, Технології, and Оголошення. A post belongs in one category. Within each category, keep newer posts first.

Give every post a short, neutral Ukrainian topic line linked to its `url`. Paraphrase instead of copying headlines. Mark repeated or follow-up posts. Include media-only posts as such and report any skipped service messages separately. State the number and date span of posts, and that public-channel claims were not independently verified if presenting them as claims. Do not imply these are exactly the user's unread posts without an unread boundary.

When the user asks to add, remove, or rename a saved channel, update `channels.json`; keep the JSON valid and preserve unrelated entries.
