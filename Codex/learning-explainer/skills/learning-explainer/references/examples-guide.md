# Examples guide: before/after, step-by-step, variants side by side

The bar: the user can put a finger on any row in the final result and trace exactly where it came from. These samples show the formats; build fresh ones for the actual topic, with the same density.

---

## Format 1. Before -> operation -> after

Use for any single transformation.

**Before** (`orders`):

| order_id | customer_id | amount |
|---|---|---|
| 101 | 1 | 1250 |
| 102 | 1 | 300 |
| 103 | 2 | 800 |
| 104 | 4 | 500 |

**Operation:**
```sql
SELECT customer_id, COUNT(*) AS orders_cnt, SUM(amount) AS total
FROM orders
GROUP BY customer_id;
```

**After:**

| customer_id | orders_cnt | total |
|---|---|---|
| 1 | 2 | 1550 |
| 2 | 1 | 800 |
| 4 | 1 | 500 |

**What changed:** rows 101 and 102 (both `customer_id = 1`) collapsed into **one** row: `COUNT` = 2, `SUM` = 1250 + 300 = **1550**. Customers with one order stay one row. 4 rows -> 3 rows.

---

## Format 2. Several variants on the same data

Use when there are several ways/cases. Same input, only the operation changes.

**Input** (kept the same for all variants):

`customers`

| id | name | city |
|---|---|---|
| 1 | Оксана | Київ |
| 2 | Петро | Львів |
| 3 | Ірина | Одеса |

`orders` (as above: 101 and 102 by customer 1, 103 by customer 2, **104 by customer 4, who does not exist**)

| Variant | Rows | Result |
|---|---|---|
| `INNER JOIN` | 3 | Оксана-101, Оксана-102, Петро-103. **Ірина** (no orders) ❌ and **order 104** (no customer) ❌ are dropped. |
| `LEFT JOIN` (customers left) | 4 | Inner rows + **Ірина with `NULL` order** ✅. Order 104 still dropped. |
| `RIGHT JOIN` | 4 | Inner rows + **order 104 with `NULL` name** ✅. Ірина dropped. |
| `FULL OUTER JOIN` | 5 | Everything: inner rows + Ірина-`NULL` + `NULL`-104. |

Then show at least one variant in full, e.g. `LEFT JOIN`:

| name | order_id | amount |
|---|---|---|
| Оксана | 101 | 1250 |
| Оксана | 102 | 300 |
| Петро | 103 | 800 |
| **Ірина** | **NULL** | **NULL** |

**Gotcha to point out:** Оксана appears **twice**: a JOIN multiplies rows when one side has several matches. That is why `SUM` after a JOIN sometimes "doubles" numbers.

---

## Format 3. Step-by-step trace with intermediate state

Use when the result comes from several steps. Show the state after **every** step.

**Task:** normalize phone numbers to `380XXXXXXXXX`.

**Input:**

| id | raw |
|---|---|
| a | `+38 (067) 123-45-67` |
| b | `067 123 45 67` |
| c | `0671234567` |

**Step 1.** Remove everything that is not a digit: `re.sub(r"\D", "", raw)`

| id | after step 1 |
|---|---|
| a | `380671234567` |
| b | `0671234567` |
| c | `0671234567` |

**Step 2.** If it starts with `0`, prepend `38`: `"38" + s if s.startswith("0") else s`

| id | after step 2 | changed? |
|---|---|---|
| a | `380671234567` | no, already had `38` |
| b | `380671234567` | ✅ `38` added |
| c | `380671234567` | ✅ `38` added |

**Step 3.** Validate length = 12: all three pass. Three different inputs -> one canonical value.

**Edge case worth showing:** `67 123 45 67` (no leading 0) -> after step 1 `671234567` (9 digits) -> step 2 does nothing -> **step 3 fails**. Shows why validation is a separate step.

---

## Format 4. State-change trace (git, memory, queues, etc.)

Draw the state as a small picture after each step (a rendered diagram per section 11, or compact text for short states like the commit chains below).

**`git rebase main` on branch `feature`**

Start:
```
main:    A - B - C
feature:      \
               D - E
```

1. Git finds the common ancestor: **B**.
2. Temporarily sets aside commits made on `feature` after B: **D, E**.
3. Moves `feature` to point at **C** (the tip of main).
4. Replays D on top of C -> new commit **D'** (same changes, new hash).
5. Replays E on top of D' -> **E'**.

Result:
```
main:    A - B - C
feature:          \
                   D' - E'
```

**Compare with `git merge main`** (same start): history is kept as is, a new merge commit **M** is added:
```
main:    A - B - C
              \     \
feature:       D - E - M
```
(M has two parents: E and C.)

**What to notice:** rebase **changes the hashes** (D -> D'), which is why you don't rebase commits others already pulled.

---

## Format 5. Data through a pipeline (layer by layer)

**Bronze** (raw, as loaded):

| id | city | amount |
|---|---|---|
| 1 | `Київ ` | 100 |
| 1 | `Київ ` | 100 |
| 2 | `львів` | 250 |
| 3 | `Київ` | NULL |

**Silver** (after `dropDuplicates`, `trim`, `initcap`, filter `amount IS NOT NULL`):

| id | city | amount | what happened |
|---|---|---|---|
| 1 | `Київ` | 100 | duplicate removed, trailing space trimmed |
| 2 | `Львів` | 250 | capitalized |
| ~~3~~ | | | ❌ dropped: `amount` is NULL |

**Gold** (aggregated for the report):

| city | total |
|---|---|
| Київ | 100 |
| Львів | 250 |

Every gold number can be traced back to specific bronze rows.

---

## Checklist for examples

- At least 3 examples, simple -> typical -> real/edge case.
- Same data reused across variants and steps.
- Before and after visible next to each other.
- Intermediate state after each step.
- The changed parts are highlighted and explained in one line.
- The most popular variants (3-5) on the same input; exotic ones only mentioned.
- Real output, including errors and gotchas (duplicated rows, NULLs, changed hashes).
