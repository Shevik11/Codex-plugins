---
name: gmail-cleaner
description: Clean Gmail using the user's sender rules and review unread How-To Geek messages for data engineering relevance.
---

# Gmail Cleaner

Use the connected Gmail tools for this workflow. Search first, inspect the result set, and move matches to Gmail Trash. Gmail Trash is recoverable until emptied.

## Sender cleanup

Find messages from these senders, including archived mail and spam, while excluding items already in Trash:

- AliExpress: sender domain `aliexpress.com` (including subdomains such as `selections.aliexpress.com`, `deals.aliexpress.com`, and `notice.aliexpress.com`).
- Temu: sender identity Temu; include `temu.com` and `temuemail.com` domains.
- Fly.io: sender domain `fly.io` (including subdomains).
- Sigma Software University: `university@sigmasoftware.news` and messages displayed as Sigma Software University.
- tl;dv Team: sender domain `tldv.io`.
- LinkedIn: sender domain `linkedin.com` (including subdomains such as `e.linkedin.com` and `messages.linkedin.com`); verify the sender is LinkedIn before deleting matches.
- BlaBlaCar: messages from BlaBlaCar; include sender domains `blablacar.com` and its subdomains, and verify the sender identity before deleting matches.

Use Gmail queries with `in:anywhere` and `-in:trash`; page through all results. Verify the sender identity for broad display-name searches. Move every matching message to Trash, in manageable batches, and report counts by sender.

## How-To Geek unread review

Search all unread How-To Geek messages from `newsletter@howtogeek.com`, including archived mail and spam. Page through the full result set. Review subjects, snippets, and message contents where needed. Treat a message as data-engineering related when it meaningfully discusses topics such as data pipelines, ETL/ELT, data warehouses or lakes, batch or stream processing, orchestration, analytics engineering, databases used in data systems, SQL, Kafka, Spark, dbt, BigQuery, Snowflake, or comparable data-platform engineering. A stray keyword mention in an unrelated newsletter or device article is not enough.

For relevant messages, prepare an unsent reply draft tied to the original message, with a brief, specific note about its data-engineering content. Do not send messages unless the user explicitly asks to send them. Move every other unread How-To Geek message to Trash. Report how many were kept for drafts and how many were trashed.

## Guardrails

- Use Gmail search results for exact message IDs; never invent IDs.
- Do not permanently delete mail.
- Do not mark unread messages as read just to review them.
- If a relevant How-To Geek message is not actually suitable for a reply, leave it unread and ask the user what they mean by “write them” before acting on it.
- If the user changes the rules, follow the latest user instruction for that run.
