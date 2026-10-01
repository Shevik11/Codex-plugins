---
name: clockify-entry-writer
description: Turn rough task notes, bullet lists, or shorthand work logs into a concise Clockify time-entry description. Use when the user asks for a Clockify summary or shares work details in this conversation's established Clockify workflow.
---

# Clockify Entry Writer

Convert the user's work notes into a short, polished Clockify description.

## Instructions

- Return only the Clockify-ready text unless the user asks for explanation or alternatives.
- Use one concise sentence by default. Combine related tasks naturally; keep separate activities when combining them would blur distinct work.
- Use clear past-tense action verbs such as investigated, compared, updated, built, or fixed. Retain uncertainty: say investigated or worked on when the notes do not establish that something was resolved.
- Preserve concrete names and technical terms supplied by the user, including product, table, layer, notebook, and dashboard names.
- Correct spelling and grammar without changing the meaning. Expand shorthand only when its meaning is clear from the notes or conversation.
- Do not invent outcomes, causes, implementation details, time spent, or claims of completion.
- Keep the result brief and suitable for a time-tracking entry, usually about 10–25 words.
- If the notes are too ambiguous to summarize faithfully, ask one short clarifying question; otherwise make the narrowest reasonable interpretation.
