# Idea ladder: worked examples

The goal: the user walks from something they already know to the target concept through small, problem-driven steps, and each official term appears only after its idea is already clear. A good ladder makes the technology feel *inevitable*: "of course you'd build it this way".

## Anatomy of a rung

```
Rung N
  Where we are:   the solution from the previous rung (one sentence)
  Problem:        a concrete situation where it breaks (numbers if possible)
  Small idea:     the smallest change that fixes it (one idea only)
  Example:        tiny before -> after on the running example data
  Term:           "this is called X"
```

## How one rung looks on the page

The ladder tables in this file are the *plan*. On the page, each rung is its own section with three layers (never a stack of problem/idea cards up front). Example rung from a Power BI semantic model explanation:

> **Крок 2. Зв'язки між таблицями**
>
> Ми вже розклали дані на продажі і довідники товарів і магазинів.
>
> **Проблема: категорія в одній таблиці, гроші в іншій.** Хочемо «продажі за категорією», але в `Sales` немає слова «Випічка», лише код `P3`.
>
> **Простими словами:** один раз кажемо моделі, що `Sales[product_id]` і `Products[product_id]` означають одне й те саме. Тоді вибір «Випічка» в довіднику сам відсіює потрібні продажі. Це називається **relationship**.
>
> **Як це зроблено в Power BI:** Model view, перетягуєш колонку на колонку; кардинальність one-to-many, напрям фільтра single; star schema на діаграмі; покроково, що стається при кліку «Випічка» (P3 → рядки 1001 і 1004 → 55 + 110 = 165); інтерактив з filter context; пастка: що буде без зв'язку (однакове число в усіх рядках).

Layer 3 is the biggest: settings, code, mechanics, before/after, diagrams and interactive blocks all live there.

## Checks for a good ladder

- Rung 0 is something the user surely knows (from their diagnostic answer, or everyday life).
- Every problem follows from the previous rung. No "and another feature of Kafka is...".
- Each idea is small enough that the user could guess it.
- The term comes last in the rung, never first.
- The last rung is exactly the target concept, and a recap table maps rung -> term.
- If you need "trust me" anywhere, a rung is missing.

## Bad vs good

Bad (a list of parts): "Kafka consists of topics, partitions, brokers, producers, consumers, consumer groups and offsets. A topic is... A partition is..."

Good (a ladder): "Take a file where you only append lines. Three programs want to read new lines. If reading deleted the line, only one would see it, so each program just remembers which line it reached. That number is the **offset**..."

---

## Example 1. Database index

Running data: a `users` table with 40 million rows; we search `WHERE email = 'kateryna@example.com'`.

| # | Where we are -> problem | Small idea | Term |
|---|---|---|---|
| 0 | A phone contact list sorted by name: you find "Катерина" instantly by jumping to К | (known) | sorted data |
| 1 | The table is stored in insertion order, not sorted: to find one email the database reads all 40M rows | (problem, shown with timing: seconds) | full table scan |
| 2 | We can't keep the whole table sorted by every column | Keep a **separate** small sorted list: `email -> row location` | index |
| 3 | In a sorted list you can halve the search each time | 40M rows -> about 26 comparisons instead of 40M | binary search |
| 4 | Inserting into a sorted array means shifting millions of entries | Store the sorted list as a tree of pages, each page holds hundreds of keys; 3-4 page reads find any key, inserts touch one page | B-tree |
| 5 | Every `INSERT`/`UPDATE` must now update each index too | Indexes speed up reads but slow down writes and take disk space, so index only columns you filter/join by | index trade-off |
| = | | | **Database index** |

Example per rung: rung 1 shows `EXPLAIN` with `Seq Scan` and the time; rung 3 shows the 26 halving steps on a small sorted list of 16 emails; rung 5 shows insert time with 0 vs 5 indexes.

## Example 2. RAG (retrieval-augmented generation)

Running data: a company with HR policy documents; the question "скільки днів відпустки після 3 років роботи?".

| # | Where we are -> problem | Small idea | Term |
|---|---|---|---|
| 0 | Open-book exam: you don't memorize the book, you look up the right page | (known) | |
| 1 | The LLM only knows its training data, not your company's policy | Paste the document into the prompt | context / prompt stuffing |
| 2 | Works for 5 docs, but 4000 docs ≈ millions of tokens: doesn't fit, costs too much, the model misses details | Paste only the **relevant** pieces | retrieval |
| 3 | Docs are 40 pages long; one relevant paragraph is buried | Cut docs into small pieces of ~300-800 tokens | chunking |
| 4 | Ctrl+F needs exact words: the doc says "щорічна оплачувана відпустка", the user asks "скільки днів відпочинку" | Turn each chunk and the question into vectors where similar meaning = close vectors | embeddings |
| 5 | Comparing the question to millions of vectors one by one is slow | A special index that finds the nearest vectors fast | vector database / ANN index |
| 6 | Put the top 3-5 chunks into the prompt and ask the model to answer only from them, with sources | | augmented generation |
| = | | | **RAG** |

Example per rung: rung 4 shows three chunks, the question, and their similarity scores (0.82, 0.31, 0.12); rung 6 shows the final prompt and the answer with a citation.

## Example 3. Git branches (short ladder for a narrower topic)

| # | Where we are -> problem | Small idea | Term |
|---|---|---|---|
| 0 | Saving copies `diploma_v1.docx`, `diploma_v2_final.docx` | (known) | |
| 1 | Copies are huge and you can't see what changed | Save only snapshots with a message and a pointer to the previous one | commit |
| 2 | You want to try a risky change without breaking the working version | A movable label pointing to the latest commit of your experiment | branch |
| 3 | The experiment worked; now both lines must become one | Create a commit with two parents | merge |
| = | | | **Git branching** |
