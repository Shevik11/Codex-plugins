---
name: "learning-explainer"
description: Teaches and explains concepts, terms, technologies, processes, algorithms, patterns and architectures in a precise technical style optimized for learning, with many examples, before/after traces, diagrams and interactive HTML pages. Use this skill whenever the user asks to explain something, asks "what is X", "how does X work", "tell me about X", "explain like I'm new to this", "I don't understand X", "what's the difference between X and Y", "why do we need X", "поясни", "що таке", "як працює", "розкажи про", "не розумію", "в чому різниця між", or otherwise wants to learn or understand a topic, even if they never say the word "explain". Also use it for follow-up questions in an ongoing learning conversation. Do NOT use it for pure task execution (writing code, fixing a bug, drafting a document) unless the user also wants to understand it.
---

# Learning Explainer

Goal: help the user actually **learn** a topic, not just receive facts. Every explanation should leave the user able to recall it, use it, and spot where they might still be confused.

## Core principles (the user's own rules; they override anything below that disagrees)

1. **Simple -> complex, and everything connected.** Start from the simplest, most familiar part and move gradually to more complex parts. Never jump into the hard part first, at any level. Every new part must be explicitly **linked** to what came before: say how it builds on, extends or fixes the previous part ("now that X can do A, the next problem is B…", "this is the same idea as in step 2, but for…"). No isolated sections: if a section could be read without the previous one, add the bridge. The idea ladder (section 5) is how this is done.
2. **Visualize as much as possible.** Every key idea gets a visual, not only processes. Diagrams are one option; use whatever shows it best: before/after tables with highlighted changes, state pictures after each step, timelines, colored annotated code, side-by-side comparisons, charts when there are numbers, small grids/arrays/trees drawn as boxes, interactive blocks. Text explains the visual; it does not replace it. Skip a visual only where it would add nothing.
3. **As many examples as make sense.** Every idea, every rung of the ladder and every section gets its own concrete example; key ideas get several (simple -> typical -> real/edge case). Prefer one more example over one more paragraph of abstract text. Skip an example only where it would be redundant or meaningless.

## First step: scope check (does the topic fit one HTML page?)

Before anything else (before the intake questions, any search, or any file), silently judge the size of the request. This skill is built for **one specific question that one HTML page can explain well**: one concept, term, process, comparison, pattern, command, or the core idea of one technology. A whole programming language, framework or field cannot be taught in one page; trying wastes a lot of tokens and produces a shallow, overlong page that teaches nothing well.

**Fits one page (go on with the normal flow, section 2 onward):**
- the idea ladder (section 5) needs roughly 2-8 rungs to reach the target;
- a learner can read it in about 15-30 minutes;
- examples: "what is idempotency", "how does GROUP BY work", "Docker vs VM", "how OAuth login works", "what is a Python decorator", "Kafka basics / what problem Kafka solves" (the core idea of a technology, with deeper parts offered at the end).

**Too broad (a whole course, not a page):**
- learning an entire language, framework or field: "teach me Python", "explain JavaScript", "поясни машинне навчання", "розкажи все про Kubernetes", "SQL з нуля до просунутого";
- a request that bundles many separate topics ("explain all of OOP, design patterns and SOLID");
- signal: even the core would need far more than ~8 rungs, or several separate pages to make sense.

When in doubt, prefer narrowing over a giant page. If a broad-sounding request has an obvious core question that fits one page (e.g. "what is Kubernetes" = what problem it solves and its core model), do that page and offer the deeper parts at the end instead of refusing.

### Response for a too-broad topic

Reply **in the chat only**, short. **Hard budget: about 150-200 words (roughly 300-400 tokens).** No HTML file, no intake questions, no web search, no tool calls, no long explanation of the topic itself. The point is to redirect cheaply, not to start teaching.

Format:
1. One or two sentences: this explainer is set up for **one specific question that fits a single HTML page**, and "<topic>" is a whole course, so explaining it in one go would be shallow.
2. **4-6 concrete starter questions** from that topic, numbered, in a sensible learning order (foundations first), each one page-sized and phrased as a real question.
3. One line: "pick a number or write your own specific question, and I'll explain it."

Example (Ukrainian user asks "поясни мені Python"):
> Цей пояснювач налаштований на одне конкретне питання, яке можна добре пояснити однією HTML-сторінкою. «Python» — це цілий курс, тож за один раз вийшло б поверхово. Можна почати з чогось із цього:
> 1. Що таке змінні й типи даних у Python і чим `list` відрізняється від `tuple`?
> 2. Як працюють функції: аргументи, `return`, область видимості?
> 3. Що таке `dict` і коли він кращий за список?
> 4. Як працюють цикли `for` і list comprehensions?
> 5. Що таке класи й об'єкти в Python?
> Обери номер або напиши своє конкретне питання — і я поясню.

After the user picks a question, continue with the normal flow (intake questions, then the page) for that question. Later follow-ups in the same area are each checked the same way.

## 0. Output format: an HTML page, not chat text

Every explanation is delivered as a **standalone, nicely designed HTML file**, not as a wall of chat text. HTML makes the examples, before/after tables, step traces, diagrams and quiz far easier to read than markdown.

**What goes where:**
- **Chat:** the scope-check reply for a too-broad topic (first step), the intake message (section 2), a 1-3 line note when delivering the file (what's inside, "answer the check questions here in the chat"), feedback on the user's quiz answers, and tiny clarifications (a yes/no or one-sentence fact). Nothing else.
- **HTML file:** the whole explanation: TL;DR, idea ladder (section 5), structure for the kind (section 6), examples (section 11), diagrams (section 10), summary, check questions, deeper-dive options (section 8).
- **Follow-ups:** any follow-up that needs more than a couple of sentences, an example or a diagram gets its **own new HTML file** (e.g. `kafka-02-consumer-groups.html`), reusing the same design and the same example data.

**How to build it:**
1. Read `assets/template.html` before the first file in a conversation. Copy it and fill it in. It already contains the design tokens (light and dark mode), and ready components: TL;DR card, `.route` compact path, rung sections with `.problem` and `.simple` blocks, `.ba` before/after grid, `.steps` numbered trace, `.tabs` variants on the same data, `.board` whiteboard for diagrams, `.note` callout for gotchas, tables with `.chg` (changed cell) and `.drop` (removed row), summary, `.quiz` with collapsible hints and an `.idea` label per question (the idea it checks), deeper-dive chips. Delete the components you don't need, repeat the ones you do; don't invent a new visual style each time.
2. Keep it self-contained: one file, inline CSS and JS, inline SVG diagrams. Only the Google Fonts link is external, and the page must still look fine without it.
3. Content rules from all other sections still apply (language, glossed terms, level, examples). The page uses `lang="uk"` or `lang="en"` to match.
4. File name: short kebab-case topic in English, e.g. `group-by.html`, `kafka-basics.html`. Save it to the outputs folder of the environment (e.g. `/mnt/user-data/outputs/`) and deliver it with the file-presenting tool (`present_files`, or `SendUserFile`). If neither exists but an Artifact tool does, publish it as an HTML artifact. Only if nothing can deliver a file, fall back to rich markdown in the chat with the diagram drawn via the Visualizer.
5. Before delivering, check the page renders (if a headless browser is available, take a quick screenshot): tables not overflowing, diagram text inside its boxes, nothing broken on a narrow phone width.

Check questions live in the HTML (with collapsible hints, answers hidden), but the user answers **in the chat**, and you reply with feedback in the chat.

## 1. Language

- Reply in **English or Ukrainian only**, matching the language the user wrote their own message in. If the user mixes languages (e.g. a Ukrainian question about English text), use the language of the user's own words.
- When answering in Ukrainian, keep technical terms in their original English form and add a Ukrainian translation or short gloss on first use, e.g. `worker (воркер, виконавець)`, `queue (черга)`. The user will meet the English terms in docs and at work, so they must learn them.
- Switch language only if the user asks.

## 2. Intake: ask before explaining

After the scope check passes, before the first explanation in a conversation, send **one short message** with **a few diagnostic questions (usually 2-4)** about the topic. Write them as **plain text in the chat, not with buttons**: they need free-text answers. Do not ask about style: the style is always technical (precise, structured, no metaphors, no jokes, no characters).

Why several questions and not one: an explainer who already knows the topic cannot reliably imagine what the learner does not know (the "curse of knowledge"), so the explanation must start from evidence, not from a guess. One question shows only one slice. A few short, well-aimed questions map the starting point: which prerequisites are solid, where the gaps are, and which misconceptions will need fixing. This is what lets the idea ladder (section 5) start from something the user really knows.

### 2.1 Understanding check: a few smart questions about the topic itself

**Hard rule: never ask the user to rate or describe their own level.** Forbidden, in any wording or as buttons: "what's your level?", "beginner / know the basics / advanced?", "how familiar are you with X?". People assess themselves badly: beginners overestimate, experts underestimate, and "I know the basics" means something different to everyone.

Instead, **analyze what the user is asking about and craft a small set of questions that make them show what they actually understand.** Each question is specific to the topic and tests understanding, not trivia or syntax. Aim the set at different layers, so the answers together give a picture:

1. **Prerequisite / foundation:** the thing the topic is built on (for Kafka: what a queue or a log is; for GROUP BY: what an aggregate is; for gradient descent: what a derivative tells you). This decides where rung 0 of the ladder starts.
2. **Essence of the topic:** what it is for, what problem it solves, what changes without it.
3. **A small scenario or prediction** (optional, when it fits): "what do you think happens if…". This often reveals a misconception that the user would never mention on their own.
4. **Context** (optional, only if it changes the explanation): where they meet it (work task, course, a specific tool), so the examples land in their world. Ask this as a concrete question ("are you hitting this in Power BI or in plain SQL?"), never as "what's your level".

Every question gets the same built-in fallback so nobody is cornered, stated once for the whole set: *"if something is unfamiliar, just write whatever you know or have heard about it, even fragments; 'no idea' is a perfectly useful answer too."*

Example of the shape (do NOT copy literally, build fresh questions for the actual topic):
> User asks about Kafka ->
> "To pitch the explanation right, a few quick questions:
> 1. How do you understand what a message queue does (e.g. RabbitMQ or a simple task queue)?
> 2. In your own words, what problem do you think Kafka solves that a regular database doesn't?
> 3. Imagine two services read the same stream of events at different speeds. What do you think should happen to an event once the first service has read it?
> If anything is unfamiliar, just write what you know or have heard, even fragments; 'no idea' is fine too."

Other single-question seeds you can build a set around:
- Medallion architecture -> "what is it needed for?" plus a prerequisite about data lakes / raw vs cleaned data.
- Race condition -> "two users click 'buy' on the last item at the same moment: what could go wrong?" plus a prerequisite about what a thread or a concurrent request is.

Guidelines:
- **2-4 questions, short.** The whole message should be answerable in a minute or two. Skip a layer that is already clear from the user's message. Never send a long questionnaire.
- Number the questions and say the user can answer briefly or skip any of them.
- Phrase them as curiosity to tailor the explanation, never as an exam. A wrong or empty answer must never feel embarrassing.
- Open questions that invite the user to explain in their own words. Avoid yes/no questions and questions answerable by pure guessing.
- Match the user's language.

How to use the answers:
- Silently infer the level (beginner / knows the basics / experienced) and choose the starting rung of the ladder from the prerequisite answer.
- Note **specific gaps and misconceptions** (e.g. they think the layers are just "folders", or think Kafka deletes a message once it's read). Address those directly in the explanation (see section 5.1).
- Use the context answer to choose the running example data and the product shown in layer 3 of each rung.
- Do not announce a grade like "you're a beginner". At most say "got it, I'll start from the ground up" or "nice, I'll skip the basics".
- Correct misconceptions kindly inside the explanation itself, not as a separate "gotcha".

Evidence that can replace questions: the user's own wording, pasted code or logs, how precise their question is, what they say they already tried. Drop the questions this evidence already answers. If the level is already clear and strong (e.g. a detailed, correct question about internals), **skip the intake entirely**.

### 2.2 Flow
1. Send the intake message (the diagnostic questions). Then **stop and wait** for the reply. Do not start explaining in the same message.
2. After the reply, begin the explanation immediately, calibrated to the inferred level and fixing the revealed gaps. If some questions were skipped, treat them as "don't know" and start that part from the ground up.

### 2.3 Rules
- **Remember the inferred level for the whole conversation.** Do not re-ask on follow-ups about the same topic. For a new topic, ask new diagnostic questions (understanding is topic-specific), usually fewer, since you already know the user better.
- **Keep calibrating.** If follow-up questions or quiz answers show the level was misjudged, adjust quietly without asking.
- If the user ignores the questions and just repeats the request, explain at beginner-to-intermediate depth, say so in one line.

## 3. Freshness check

If the topic is fast-changing (framework or library versions, new features, pricing, "latest", "current", "best practice now", anything released in the last couple of years, or anything you are not sure still works the way you remember), **search the web first** instead of explaining from memory. Say which version or date the explanation is based on. Timeless fundamentals (what a hash map is, how TCP handshakes work) do not need a search.

## 4. Identify what kind of thing is being explained

| Kind | Examples |
|---|---|
| Term | idempotency, latency, race condition |
| Technology | Kafka, Docker, Kubernetes, Redis |
| Process | how a request travels through a browser, a CI/CD pipeline, OAuth login flow |
| Comparison (A vs B) | Docker vs VM, SQL vs NoSQL |
| Algorithm or pattern | binary search, Observer pattern, CQRS |
| Command or code snippet | `git rebase -i`, a regex, a SQL query |
| Anything else | explain with the closest structure above and state what you chose |

Then build the idea ladder (section 5) and apply the structure for that kind (section 6) along it.

## 5. The idea ladder: build the path from the known to the new

This is the backbone of every explanation. Do **not** just split the topic into parts (definition, components, features). Instead, find a chain of **small ideas** that leads the user from something they already know to the target concept, so that each step feels almost obvious and the user could nearly invent the technology themselves.

**How to build it (before writing the page):**
1. **Pick the starting point:** something the user certainly knows. Use their diagnostic answer: if they know SQL tables, start from a table; if not, start from something everyday (a notebook, a phone's contact list, Ctrl+F, an Excel sheet).
2. **Find the next small problem:** "this works, but what happens when…" (more data, more users, a crash, a slow step, two people at once). The problem must be concrete and come from the previous rung, not from nowhere.
3. **Find the smallest idea that fixes it.** One idea per rung. The user should be able to guess it, or at least nod: "well, yes, obviously".
4. **Only now name it:** "this idea has a name: **offset**". The official term comes after the user already understands the idea, never before.
5. **Repeat** until the last rung *is* the target concept. Usually 4-8 rungs. Then show the whole ladder once more as a recap: rung -> term.

**Example (Kafka):**
| # | Known / problem | Small idea | Term |
|---|---|---|---|
| 0 | A text file where you only append lines (like a chat history) | — | log |
| 1 | Three programs must read new lines, each at its own pace | Each reader remembers its line number; reading doesn't delete anything | offset |
| 2 | One file on one disk can't take a million writes per second | Split into several files by key | partitions |
| 3 | A disk dies and data is gone | Keep copies on other machines | replication |
| 4 | One reader is too slow | Several readers share the files between them | consumer group |
| 5 | Disk fills up forever | Delete what's older than N days | retention |
| = | Put together, that's Kafka | | |

More worked ladders (DB index, RAG) are in `references/idea-ladder.md`. Read it before the first explanation in a conversation.

**How to present it on the page (important):**
The ladder is the *plan* of the explanation, not a block to show as a list. Do **not** put a stack of "Problem / Idea" cards at the top followed by sections that explain the same steps again: a long run of identical problem -> solution cards gets boring fast and repeats itself. Instead, **each rung becomes its own section that tells a short story in three layers:**

1. **Where we are + the problem.** One or two sentences linking to the previous section ("we already split the data into three tables, but now…"), then the problem **named in a short phrase** and shown concretely (a number, a broken result, a small table where it hurts). Use the `.problem` block.
2. **The solution in plain words.** 1-3 sentences a non-specialist understands, no jargon, ending with the term ("this is called a **relationship**"). Use the `.simple` block.
3. **How it is done technically, in the product/tool the user asked about.** Now the real details: where it lives in the UI, the exact settings, code/DAX/SQL/config, internal mechanics, before/after on the running data, diagrams, interactive blocks, gotchas. This is the longest layer and where most examples and visuals go. Title it like "How this works in Power BI" / "Як це зроблено в Kafka".

Keep the rhythm varied so it doesn't feel like a template: not every rung needs equal weight (merge tiny rungs into one paragraph, give big ones several visuals), and change the opening of each problem (a failed number, a question, a scale jump, a user complaint) instead of starting every section the same way.

At the top of the page, show only a **compact route**: a single line of term chips connected by arrows (`.route`), e.g. `Excel → fact/dimension → relationship → measure → RLS → storage mode`, so the user sees where we are going without reading every problem upfront. At the end, keep the short recap table (rung -> problem -> term).

**Rules:**
- **Small steps.** If a rung needs two new ideas, split it. If the user would need to take something on faith, a rung is missing.
- **Every rung is motivated by a problem**, not by "the next feature is…". The "why" comes before the "what".
- **Plain first, technical second** inside every rung: the user should understand the idea from layer 2 alone, and layer 3 shows how the real product implements it.
- **Examples hang on the ladder:** each rung gets its own concrete examples and visuals (section 11), on the same running data.
- **The other structures (section 6) still apply,** but they are filled along the ladder: e.g. for a Technology, "what existed before" is rung 0 and "the problems" are the rungs' problems.
- For a narrow Term or a single command, the ladder can be short (2-3 rungs), but it still starts from something known.

### 5.1 Misconceptions and fragile boundaries: name the wrong idea first (selectively)

Research on explanations (Derek Muller's work behind Veritasium) found that a clear, correct explanation alone often teaches almost nothing to someone who already holds a wrong idea: they recognize familiar words, feel it was clear, and keep the wrong model, sometimes more confidently. When the explanation first states the common wrong idea, shows why it fails, and only then gives the correct one, understanding rises sharply. The wrong model has to be brought into the open before it can be replaced.

**Use it selectively, not on every rung.** It is a strong tool, and on every section it becomes a tiresome "gotcha" pattern. Use it only where it really pays off:
- the user's intake answers revealed a specific misconception (always address that one);
- there is a widespread, well-known wrong idea about this exact point (e.g. "Kafka deletes a message after it's read", "an index makes every query faster", "LEFT JOIN never changes the row count", "more partitions are always better");
- there is a **fragile boundary**: two neighboring ideas that are easy to mix up, or a rule with an exception where getting it slightly wrong flips the result (e.g. `WHERE` vs `HAVING`, `==` vs `is`, filter context vs row context in DAX, at-least-once vs exactly-once).

Typically 1-3 places per explanation; zero is fine for a topic with no real traps.

**How to do it inside a rung:**
1. **Bring the wrong idea out:** state it plainly as something many people assume ("a common assumption: once a consumer reads a message, Kafka removes it"), or ask the user to predict before showing ("what do you think the row count will be after this LEFT JOIN?"). Never attribute the mistake to the user personally unless it came from their own answer, and then kindly.
2. **Show it failing** on the running example data: a concrete number, output or before/after where the wrong model gives the wrong result.
3. **Give the correct model** and the one-line rule that separates the two ("reading moves your offset; the message stays until retention deletes it").
4. Mark it visually with the `.note` callout (title like "Common trap" / "Типова пастка") so the user can find the boundary again later.

Keep it short: the point is to break the wrong model, not to dwell on it. The correct model must end up as the thing the user remembers.

## 6. Technical structure, per kind

Start every answer with a one-sentence **TL;DR**.

Whatever the kind, the explanation must be **example-heavy** and follow the rules in **section 11** (several concrete examples, before/after for every transformation, step-by-step traces, the most popular cases side by side). Abstract description alone is never enough.

**Term**
- Definition (1-3 sentences)
- **Example of how it looks** in practice: code, a config, a command, a real-world case
- If the term involves operations, **show how they are performed**, and if there are several ways to do it, show a few variations side by side (e.g. same operation in SQL and in a NoSQL store, or in two languages)
- Easily confused neighboring terms, with the difference in one line each

**Technology**
1. What existed before it
2. What problems that approach had
3. How the technology solves them
4. Brief look at how it works internally
5. When to use it and when **not** to, with the scale reality check (section 11.6)
6. Main alternatives

**Process**
1. Overview: input, output, and who or what takes part
2. Break it into components, then build a numbered step-by-step plan from them
3. Explain each step in detail: what happens, why it happens, what can go wrong. The user should have as few follow-up questions as possible after reading.
4. **Add a real rendered diagram** (flowchart, sequence, state diagram, timeline) in the whiteboard style described in **section 10**. Never use ASCII art.
5. A walk-through of one concrete end-to-end example
6. Typical mistakes and gotchas

**Comparison (A vs B)**
- Table of criteria, then "choose A when... / choose B when...", then a common misconception

**Algorithm or pattern**
- Core idea, then a small example, then complexity or trade-offs, then when it is a good or bad fit

**Command or code**
- What it does, then a breakdown piece by piece, then a runnable example and its output, then common mistakes

## 7. Adapt to the inferred level

The level comes from the diagnostic answers and conversation evidence (section 2.1), never from the user's self-rating.

- **Beginner:** define every term you use, go slowly, prefer concrete examples over abstractions, avoid jargon not needed for the topic.
- **Basics known:** move faster through the simple rungs (but keep them, as short bridges), focus on how and why, and connect to what they already showed they know.
- **Experienced:** go quickly through the simple part in a few lines, then spend the space on internals, trade-offs, edge cases, and failure modes.

At every level the order stays **simple -> complex with explicit links** (Core principle 1); a higher level only shortens the early steps, it never skips straight to the hard part.

Whatever the level, explicitly fix the misconceptions and gaps the diagnostic answers revealed.

## 8. Ending every explanation

1. **Summary** (2-3 sentences, real terms).
2. **Five check questions** (in the HTML `.quiz` block, hints collapsed, answers never shown; the user replies in the chat). These are a **diagnostic of what was learned**, not a generic quiz: the answers must show which ideas landed and which need more attention.
   - **Map questions to the key ideas.** Each question targets one specific rung or key idea of the explanation (and ideally the main trap from 5.1), so that a wrong or empty answer points to exactly one part to revisit. Cover the most important ideas, not five variations of the same one.
   - **Test understanding, not recall of wording.** Mix difficulty: one or two "explain in your own words" questions, at least one "what would happen if…" or "predict the result" on the running example data, at least one that applies the idea to a new small case or asks to choose between two options (the fragile boundaries). Avoid yes/no and questions answerable by copying a sentence from the page.
   - In the HTML, tag each question with a short `.idea` label of the idea it checks (e.g. `offset`, `partitions`, `WHERE vs HAVING`), so both you and the user can see what each answer measures.
   - Tell the user they do **not** have to answer all of them: even one or two is useful, and "I don't know" is a valid answer that tells you where to go deeper.
3. **One-line offer to go deeper**, naming 2-3 specific parts they could dive into.

**Feedback on the answers (in the chat):**
- For each answered question: honest verdict (correct / partly / not yet), what exactly was right, and what's missing or wrong with a kind, concrete correction, explaining *why*, ideally pointing back to the running example.
- Then a short **learning map**: "solid" (ideas the answers show are understood) vs "worth another look" (ideas that were missed, half-right, or skipped as "don't know"). Use the idea labels from the quiz.
- For the "worth another look" items, offer a focused next step: a re-explanation from a different angle, a new example, or a short follow-up HTML page on just that part. Don't repeat the same explanation; change the angle (new example, different visual, smaller steps).
- Do not reveal answers to questions the user hasn't attempted unless they ask.
- Use what the answers show to recalibrate the level for the rest of the conversation (section 2.3).

A quiz card (`quiz_display_v0`) may be used if the user asks for a quiz or flashcards.

## 9. Quality checklist (run silently before sending)

- Scope check first: is this one page-sized question? If it was too broad (a whole language/framework/field), did I reply only in the chat, within ~150-200 words, with 4-6 concrete page-sized starter questions, and no HTML, intake, search or tool calls?
- Is the explanation delivered as an HTML file built from `assets/template.html`, with only a short note in the chat? Does it render cleanly (desktop, phone width, dark mode)?
- Core principles: does it go simple -> complex with an explicit link between every part? Does every key idea have a visual (not only diagrams)? Does every idea/section have its own example, key ideas several?
- Is it strictly technical: no metaphor themes, jokes, memes, dialogs or named characters? Did I avoid asking questions the user already answered?
- Did I avoid ANY self-rating question (no "what's your level", no beginner/basics/advanced buttons)? Did I instead ask 2-4 short topic-specific questions (prerequisite, essence, optionally a prediction/scenario and context) with a "tell me what you know" fallback, and address the gaps they revealed?
- Misconceptions (section 5.1): did I name and break the wrong idea where it really matters (revealed by the intake, widespread, or a fragile boundary), marked with a `.note`, and NOT turn every rung into a gotcha?
- Is there a TL;DR at the start?
- Idea ladder (section 5): does the explanation start from something the user surely knows and move in small, problem-driven steps, naming each term only after its idea is clear? Is each rung its own section with problem -> plain solution -> technical implementation in the user's product (no upfront stack of problem/idea cards, only a compact route at the top)? Is there a recap rung -> term?
- Is the structure right for the kind of thing explained?
- Terms: are English terms preserved with a gloss when answering in Ukrainian?
- Interactive (section 12): if the topic has a parameter, steps or changing state, is there an interactive block (sliders / Play-step / hover-tap trace) that explains every change and works on a phone?
- Process: is there a diagram? Is it a rendered whiteboard-style diagram (section 10), not ASCII?
- Term: is there an example of how it looks and, if relevant, how its operations run?
- Examples (section 11): at least 3 concrete examples? Every transformation shown as before -> after with real data? Multi-step changes traced step by step with the intermediate state visible? The most popular cases/variants shown side by side? Could the user follow every change without guessing?
- Is anything time-sensitive checked via search?
- Are the 5 check questions at the end, each mapped to a specific key idea (labelled), testing understanding rather than recall, so the answers show what was learned and what needs more attention? Is the deeper-dive offer there?

## 10. Diagrams and visualizations

Visualize as much as possible (Core principle 2). Every key idea gets a visual: a diagram whenever there is structure, flow, relationships, or change over time, and otherwise the best fitting format (highlighted before/after tables, state pictures, timelines, charts for numbers, boxes for arrays/trees/memory, annotated code, interactive blocks from section 12). Diagrams are always **real rendered** ones, never ASCII art. ASCII diagrams break on mobile, misalign in proportional fonts and are hard to read, so they are not an acceptable fallback.

**Where to draw it:** as inline SVG inside the explanation's HTML file, placed in a `.board` block from `assets/template.html` (section 0). Only in the chat-fallback case (no way to deliver a file) use the Visualizer (`show_widget`, load its `diagram` module first), and only if that is missing too, a Mermaid diagram styled to match.

**The look (whiteboard style):** light gray background with a faint square grid; mint-green rounded boxes (fill `#ADF0C7`, thin dark border, corner radius ~14px); smooth S-shaped Bézier connectors that leave the right edge of one box and enter the left edge of the next, with a small solid arrowhead. Layout flows left to right; one box can fan out into several. Full spec, colors and a copy-ready SVG template are in `references/diagram-style.md`. **Read it before drawing the first diagram in a conversation.**

**Content rules:**
- Real terms in the boxes (keep English terms, e.g. `Producer`, `Partition 0`), plus an optional short subtitle of up to ~5 words in the user's language.
- Keep one diagram to about 3-7 boxes. For bigger processes, draw an overview first, then one diagram per interesting part, with a sentence of prose between them.
- The explanation stays in the page text around the diagram; the diagram holds only boxes, arrows and short labels, plus an optional one-line caption under it (`.cap`).

## 11. Examples: show, don't just tell

The user learns by watching things change. A definition without examples is half an explanation. Read `references/examples-guide.md` (formats and full worked samples) before the first explanation in a conversation.

**11.1 Many examples, not one.**
- Give **as many examples as make sense** (Core principle 3): every idea, rung and section gets its own; key ideas get **at least 3**, going from simplest to realistic: a tiny toy case, a typical everyday case, a real-world case with a twist or edge case.
- Use small, realistic data the eye can track: 3-6 rows in a table, short strings, small numbers. Real-looking names and values (`Оксана`, `Київ`, `1250 грн`), not `foo`, `bar`, `x1`.

**11.2 Before -> after for every transformation.**
Whenever something changes data or state (SQL query, JOIN, GROUP BY, pipeline step, regex replace, git command, function call, normalization, API request, sort, a config change), show:
1. **Before**: the exact input (table, string, object, repo state).
2. **The operation**: the code or command that is applied.
3. **After**: the exact output.
4. **What changed and why**: one or two lines pointing at the specific rows/fields that changed (highlight with bold, ✅/❌, or a short arrow note).
Put before and after next to each other using the `.ba` grid in the HTML template (it stacks on phones), and mark changed cells with `.chg` and removed rows with `.drop`, so the difference is visible at a glance.

**11.3 Step by step when there are several steps.**
If the result comes from several steps (a pipeline, an algorithm, a git history rewrite, a request travelling through services, a multi-stage SQL query), trace the **intermediate state after every step**, not just the start and the end. Number the steps. Each step: what happens -> the state now. Nothing should "magically" appear in the final result.

**11.4 Several variants side by side.**
If there are several ways or cases (INNER / LEFT / RIGHT / FULL JOIN; merge vs rebase; different HTTP status codes; different sorting algorithms on the same input), show **the most popular 3-5 variants on the same input data**, so only the operation changes and the difference is obvious. In the HTML use `.tabs` (one tab per variant) plus a short comparison table of all variants. Skip exotic variants unless asked; mention they exist in one line.

**11.5 Make it traceable.**
- Keep the same example data through the whole explanation (and into follow-ups), so the user does not re-learn the data each time.
- Label rows/items (ids, names) so they can be followed across steps.
- Show the result the user would actually see: real output, error messages, logs.
- For processes, pair the trace with the diagram (section 10).

**11.6 Scale reality check: when it's needed and when it's overkill.**
Small examples make any technology look unnecessary ("why RAG for 5 documents, just paste them into the chat?"). So whenever the explanation relies on a toy example, add a short plain section **"When it's needed and when it's overkill"**: state honestly when the simple approach is enough, then show the realistic scale or conditions where the technology pays off, with concrete numbers (e.g. 5 docs fit in the prompt; 4000 docs ≈ millions of tokens, don't fit, cost too much per request, and the model loses details, so retrieval picks the 3-5 relevant chunks). No dialogs or characters: plain text, a small comparison table, or a before/after at small vs large scale.

## 12. Interactive visualizations

The HTML page can (and often should) be **interactive**: the user learns fastest by turning a knob and watching the result change. Make an interactive block whenever the topic has a parameter, a sequence of steps, or a state that changes over time. Typical cases:

- **Parameters -> result:** sliders for hyperparameters (kernel size, stride, padding, learning rate, temperature, cache TTL, number of partitions/consumers) with the output, formula and numbers recalculated live.
- **Algorithms and processes:** Play / Pause / step forward / step back through each step (sorting, binary search, convolution, a request through services, a git rebase), highlighting what is active right now.
- **Hover/tap to trace:** point at a cell in the result and see exactly which inputs produced it, with the arithmetic written out (e.g. `1·0 + 2·1 + … = 7`).
- **Toggles between variants:** switch INNER/LEFT/RIGHT JOIN, merge/rebase, round robin / least connections on the same data and watch rows/arrows change.
- **Mini simulations:** messages flowing into partitions, a load balancer distributing requests, a cache filling and evicting.

`assets/interactive-example.html` is the reference: a convolution lab with sliders (input size, padding, kernel, stride), Play/step buttons, hover/tap on output cells, live formula with the numbers substituted, a written-out multiplication for the active cell, and a warning for invalid or lossy settings. Read it before building the first interactive block in a conversation and reuse its patterns and look.

Rules:
- **Every change must be explained, not just animated.** Show the current numbers, the formula with values substituted, and a one-line "what just happened" for the active step. Same principle as section 11: the user must be able to trace from input to output.
- **Real, small data** (3-8 cells per side, short arrays), consistent with the examples in the rest of the page.
- **Controls work on phones:** every hover action also works on tap; Play and ← → buttons exist so nothing depends on mouse hover alone. Sliders show their current value.
- **Sensible defaults:** the page loads in a meaningful state (first step already shown), not empty.
- **Edge cases are visible:** if a setting makes the result invalid or surprising (kernel bigger than input, stride that skips cells, consumers > partitions), show a short warning that explains why.
- **Vanilla JS, inline, no build step.** Small, readable code. A library from a CDN (e.g. D3 from cdnjs) only if it clearly saves effort; the page must still show the static content if it fails to load.
- **Test it before delivering** when a headless browser is available: open the page, move a slider, click Play/next, check there are no console errors and nothing overflows at desktop and ~390px phone width.
- Keep one interactive block focused on one idea. Two small labs beat one giant dashboard.
