# Phase 1 Failure Analysis: 20 Worst Failures

This document analyzes the 20 worst failures in Phase 1 (sorted by wrong commits first).
In Phase 1, the commitment rule is strictly: `candidate_count == 1 AND not has_incomplete`.

## Executive Failure Summary

- **Total Wrong Commits in Phase 1**: 20 (100% of wrong commits occurred on requests tagged with `correction`)
- **Total Final Incorrect**: 22 out of 300 requests
- **Root Cause**: When a shopper specifies a combination of attributes that narrows candidates to 1 *before* speaking a correction (e.g., `'size M, oops, XS'`), the Phase 1 rule commits immediately to the pre-correction candidate.

---

### Failure #1: Request `dev-0066`
- **Tags**: `['correction']`
- **Query**: *"hi, I want Kudova slides in black, budget eight hundred, size 8, I mean size 7 for my brother"*
- **Target Product**: `P0207` | **Agent Final**: `P0208`
- **Agent Commits**: `[[12, 'P0208']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `hi,` | 100 | - | - |
| 2 | `I` | 100 | - | - |
| 3 | `want` | 100 | - | - |
| 4 | `Kudova` | 71 | brand:Kudova | - |
| 5 | `slides` | 20 | category:sandals, brand:Kudova | - |
| 6 | `in` | 20 | category:sandals, brand:Kudova | - |
| 7 | `black,` | 8 | category:sandals, colour:black, brand:Kudova | - |
| 8 | `budget` | 8 | category:sandals, colour:black, brand:Kudova | - |
| 9 | `eight` | 8 | category:sandals, colour:black, brand:Kudova | - |
| 10 | `hundred,` | 4 | category:sandals, colour:black, brand:Kudova, max:800 | - |
| 11 | `size` | 4 | category:sandals, colour:black, brand:Kudova, max:800 | - |
| 12 | `8,` | 1 | category:sandals, colour:black, size:8, brand:Kudova, max:800 | **COMMITTED `P0208`** (Wrong!) |
| 13 | `I` | 1 | category:sandals, colour:black, size:8, brand:Kudova, max:800 | - |
| 14 | `mean` | 1 | category:sandals, colour:black, size:8, brand:Kudova, max:800 | - |
| 15 | `size` | 1 | category:sandals, colour:black, size:8, brand:Kudova, max:800 | - |
| 16 | `7` | 1 | category:sandals, colour:black, size:7, brand:Kudova, max:800 | - |
| 17 | `for` | 1 | category:sandals, colour:black, size:7, brand:Kudova, max:800 | - |
| 18 | `my` | 1 | category:sandals, colour:black, size:7, brand:Kudova, max:800 | - |
| 19 | `brother` | 1 | category:sandals, colour:black, size:7, brand:Kudova, max:800 | - |

**Why it failed:** The agent committed at word 12 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0207`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #2: Request `dev-0094`
- **Tags**: `['correction']`
- **Query**: *"hey, do you have any casual sneakers by Pacevo, within 3.5k in navy blue, UK 10. actually, make it Kudova"*
- **Target Product**: `P0107` | **Agent Final**: `P0139`
- **Agent Commits**: `[[16, 'P0139']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `hey,` | 100 | - | - |
| 2 | `do` | 100 | - | - |
| 3 | `you` | 100 | - | - |
| 4 | `have` | 100 | - | - |
| 5 | `any` | 100 | - | - |
| 6 | `casual` | 100 | - | - |
| 7 | `sneakers` | 79 | category:sneakers | - |
| 8 | `by` | 79 | category:sneakers | - |
| 9 | `Pacevo,` | 28 | category:sneakers, brand:Pacevo | - |
| 10 | `within` | 28 | category:sneakers, brand:Pacevo | - |
| 11 | `3.5k` | 10 | category:sneakers, brand:Pacevo, max:3500 | - |
| 12 | `in` | 10 | category:sneakers, brand:Pacevo, max:3500 | - |
| 13 | `navy` | 5 | category:sneakers, colour:navy, brand:Pacevo, max:3500 | - |
| 14 | `blue,` | 5 | category:sneakers, colour:navy, brand:Pacevo, max:3500 | - |
| 15 | `UK` | 5 | category:sneakers, colour:navy, brand:Pacevo, max:3500 | - |
| 16 | `10.` | 1 | category:sneakers, colour:navy, size:10, brand:Pacevo, max:3500 | **COMMITTED `P0139`** (Wrong!) |
| 17 | `actually,` | 1 | category:sneakers, colour:navy, size:10, brand:Pacevo, max:3500 | - |
| 18 | `make` | 1 | category:sneakers, colour:navy, size:10, brand:Pacevo, max:3500 | - |
| 19 | `it` | 1 | category:sneakers, colour:navy, size:10, brand:Pacevo, max:3500 | - |
| 20 | `Kudova` | 1 | category:sneakers, colour:navy, size:10, brand:Kudova, max:3500 | - |

**Why it failed:** The agent committed at word 16 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0107`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #3: Request `dev-0113`
- **Tags**: `['correction']`
- **Query**: *"get me Kudova green running sneakers for under two thousand five hundred, size 6 UK, wait, I meant size 8 UK as a gift"*
- **Target Product**: `P0043` | **Agent Final**: `P0041`
- **Agent Commits**: `[[14, 'P0041']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `get` | 100 | - | - |
| 2 | `me` | 100 | - | - |
| 3 | `Kudova` | 71 | brand:Kudova | - |
| 4 | `green` | 12 | colour:green, brand:Kudova | - |
| 5 | `running` | 8 | category:running shoes, colour:green, brand:Kudova | - |
| 6 | `sneakers` | 8 | category:running shoes, colour:green, brand:Kudova | - |
| 7 | `for` | 8 | category:running shoes, colour:green, brand:Kudova | - |
| 8 | `under` | 8 | category:running shoes, colour:green, brand:Kudova | - |
| 9 | `two` | 8 | category:running shoes, colour:green, brand:Kudova | - |
| 10 | `thousand` | 4 | category:running shoes, colour:green, brand:Kudova, max:2000 | - |
| 11 | `five` | 4 | category:running shoes, colour:green, brand:Kudova, max:2005 | - |
| 12 | `hundred,` | 4 | category:running shoes, colour:green, brand:Kudova, max:2500 | - |
| 13 | `size` | 4 | category:running shoes, colour:green, brand:Kudova, max:2500 | - |
| 14 | `6` | 1 | category:running shoes, colour:green, size:6, brand:Kudova, max:2500 | **COMMITTED `P0041`** (Wrong!) |
| 15 | `UK,` | 1 | category:running shoes, colour:green, size:6, brand:Kudova, max:2500 | - |
| 16 | `wait,` | 1 | category:running shoes, colour:green, size:6, brand:Kudova, max:2500 | - |
| 17 | `I` | 1 | category:running shoes, colour:green, size:6, brand:Kudova, max:2500 | - |
| 18 | `meant` | 1 | category:running shoes, colour:green, size:6, brand:Kudova, max:2500 | - |
| 19 | `size` | 1 | category:running shoes, colour:green, size:6, brand:Kudova, max:2500 | - |
| 20 | `8` | 1 | category:running shoes, colour:green, size:8, brand:Kudova, max:2500 | - |
| 21 | `UK` | 1 | category:running shoes, colour:green, size:8, brand:Kudova, max:2500 | - |
| 22 | `as` | 1 | category:running shoes, colour:green, size:8, brand:Kudova, max:2500 | - |
| 23 | `a` | 1 | category:running shoes, colour:green, size:8, brand:Kudova, max:2500 | - |
| 24 | `gift` | 1 | category:running shoes, colour:green, size:8, brand:Kudova, max:2500 | - |

**Why it failed:** The agent committed at word 14 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0043`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #4: Request `dev-0119`
- **Tags**: `['correction']`
- **Query**: *"can you find me red bag pack under ₹1000. wait, I meant in black"*
- **Target Product**: `P0919` | **Agent Final**: `P0920`
- **Agent Commits**: `[[9, 'P0920']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `can` | 100 | - | - |
| 2 | `you` | 100 | - | - |
| 3 | `find` | 100 | - | - |
| 4 | `me` | 100 | - | - |
| 5 | `red` | 57 | colour:red | - |
| 6 | `bag` | 10 | category:backpacks, colour:red | - |
| 7 | `pack` | 10 | category:backpacks, colour:red | - |
| 8 | `under` | 10 | category:backpacks, colour:red | - |
| 9 | `₹1000.` | 1 | category:backpacks, colour:red, max:1000 | **COMMITTED `P0920`** (Wrong!) |
| 10 | `wait,` | 1 | category:backpacks, colour:red, max:1000 | - |
| 11 | `I` | 1 | category:backpacks, colour:red, max:1000 | - |
| 12 | `meant` | 1 | category:backpacks, colour:red, max:1000 | - |
| 13 | `in` | 1 | category:backpacks, colour:red, max:1000 | - |
| 14 | `black` | 1 | category:backpacks, colour:black, max:1000 | - |

**Why it failed:** The agent committed at word 9 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0919`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #5: Request `dev-0140`
- **Tags**: `['correction']`
- **Query**: *"hey, do you have any t-shirt for under 2500, only Loomsy, in white, size M. no, change that to XL nothing too flashy"*
- **Target Product**: `P0296` | **Agent Final**: `P0294`
- **Agent Commits**: `[[15, 'P0294']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `hey,` | 100 | - | - |
| 2 | `do` | 100 | - | - |
| 3 | `you` | 100 | - | - |
| 4 | `have` | 100 | - | - |
| 5 | `any` | 100 | - | - |
| 6 | `t-shirt` | 78 | category:t-shirts | - |
| 7 | `for` | 78 | category:t-shirts | - |
| 8 | `under` | 78 | category:t-shirts | - |
| 9 | `2500,` | 78 | category:t-shirts, max:2500 | - |
| 10 | `only` | 78 | category:t-shirts, max:2500 | - |
| 11 | `Loomsy,` | 18 | category:t-shirts, brand:Loomsy, max:2500 | - |
| 12 | `in` | 18 | category:t-shirts, brand:Loomsy, max:2500 | - |
| 13 | `white,` | 3 | category:t-shirts, colour:white, brand:Loomsy, max:2500 | - |
| 14 | `size` | 3 | category:t-shirts, colour:white, brand:Loomsy, max:2500 | - |
| 15 | `M.` | 1 | category:t-shirts, colour:white, size:M, brand:Loomsy, max:2500 | **COMMITTED `P0294`** (Wrong!) |
| 16 | `no,` | 1 | category:t-shirts, colour:white, size:M, brand:Loomsy, max:2500 | - |
| 17 | `change` | 1 | category:t-shirts, colour:white, size:M, brand:Loomsy, max:2500 | - |
| 18 | `that` | 1 | category:t-shirts, colour:white, size:M, brand:Loomsy, max:2500 | - |
| 19 | `to` | 1 | category:t-shirts, colour:white, size:M, brand:Loomsy, max:2500 | - |
| 20 | `XL` | 1 | category:t-shirts, colour:white, size:XL, brand:Loomsy, max:2500 | - |
| 21 | `nothing` | 1 | category:t-shirts, colour:white, size:XL, brand:Loomsy, max:2500 | - |
| 22 | `too` | 1 | category:t-shirts, colour:white, size:XL, brand:Loomsy, max:2500 | - |
| 23 | `flashy` | 1 | category:t-shirts, colour:white, size:XL, brand:Loomsy, max:2500 | - |

**Why it failed:** The agent committed at word 15 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0296`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #6: Request `dev-0151`
- **Tags**: `['correction']`
- **Query**: *"I'd like Kudova sneakers below 3500 rupees, in navy, size 8 UK. sorry, I meant UK 9 for my dad"*
- **Target Product**: `P0106` | **Agent Final**: `P0105`
- **Agent Commits**: `[[11, 'P0105']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `I'd` | 100 | - | - |
| 2 | `like` | 100 | - | - |
| 3 | `Kudova` | 71 | brand:Kudova | - |
| 4 | `sneakers` | 23 | category:sneakers, brand:Kudova | - |
| 5 | `below` | 23 | category:sneakers, brand:Kudova | - |
| 6 | `3500` | 5 | category:sneakers, brand:Kudova, max:3500 | - |
| 7 | `rupees,` | 5 | category:sneakers, brand:Kudova, max:3500 | - |
| 8 | `in` | 5 | category:sneakers, brand:Kudova, max:3500 | - |
| 9 | `navy,` | 5 | category:sneakers, colour:navy, brand:Kudova, max:3500 | - |
| 10 | `size` | 5 | category:sneakers, colour:navy, brand:Kudova, max:3500 | - |
| 11 | `8` | 1 | category:sneakers, colour:navy, size:8, brand:Kudova, max:3500 | **COMMITTED `P0105`** (Wrong!) |
| 12 | `UK.` | 1 | category:sneakers, colour:navy, size:8, brand:Kudova, max:3500 | - |
| 13 | `sorry,` | 1 | category:sneakers, colour:navy, size:8, brand:Kudova, max:3500 | - |
| 14 | `I` | 1 | category:sneakers, colour:navy, size:8, brand:Kudova, max:3500 | - |
| 15 | `meant` | 1 | category:sneakers, colour:navy, size:8, brand:Kudova, max:3500 | - |
| 16 | `UK` | 1 | category:sneakers, colour:navy, size:8, brand:Kudova, max:3500 | - |
| 17 | `9` | 1 | category:sneakers, colour:navy, size:9, brand:Kudova, max:3500 | - |
| 18 | `for` | 1 | category:sneakers, colour:navy, size:9, brand:Kudova, max:3500 | - |
| 19 | `my` | 1 | category:sneakers, colour:navy, size:9, brand:Kudova, max:3500 | - |
| 20 | `dad` | 1 | category:sneakers, colour:navy, size:9, brand:Kudova, max:3500 | - |

**Why it failed:** The agent committed at word 11 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0106`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #7: Request `dev-0156`
- **Tags**: `['correction']`
- **Query**: *"show me black um Strydo joggers max ₹1,000, size XL. wait, I meant from Pacevo nothing too flashy"*
- **Target Product**: `P0838` | **Agent Final**: `P0820`
- **Agent Commits**: `[[10, 'P0820']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `show` | 100 | - | - |
| 2 | `me` | 100 | - | - |
| 3 | `black` | 100 | colour:black | - |
| 4 | `um` | 100 | colour:black | - |
| 5 | `Strydo` | 16 | colour:black, brand:Strydo | - |
| 6 | `joggers` | 9 | category:track pants, colour:black, brand:Strydo | - |
| 7 | `max` | 9 | category:track pants, colour:black, brand:Strydo | - |
| 8 | `₹1,000,` | 5 | category:track pants, colour:black, brand:Strydo, max:1000 | - |
| 9 | `size` | 5 | category:track pants, colour:black, brand:Strydo, max:1000 | - |
| 10 | `XL.` | 1 | category:track pants, colour:black, size:XL, brand:Strydo, max:1000 | **COMMITTED `P0820`** (Wrong!) |
| 11 | `wait,` | 1 | category:track pants, colour:black, size:XL, brand:Strydo, max:1000 | - |
| 12 | `I` | 1 | category:track pants, colour:black, size:XL, brand:Strydo, max:1000 | - |
| 13 | `meant` | 1 | category:track pants, colour:black, size:XL, brand:Strydo, max:1000 | - |
| 14 | `from` | 1 | category:track pants, colour:black, size:XL, brand:Strydo, max:1000 | - |
| 15 | `Pacevo` | 1 | category:track pants, colour:black, size:XL, brand:Pacevo, max:1000 | - |
| 16 | `nothing` | 1 | category:track pants, colour:black, size:XL, brand:Pacevo, max:1000 | - |
| 17 | `too` | 1 | category:track pants, colour:black, size:XL, brand:Pacevo, max:1000 | - |
| 18 | `flashy` | 1 | category:track pants, colour:black, size:XL, brand:Pacevo, max:1000 | - |

**Why it failed:** The agent committed at word 10 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0838`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #8: Request `dev-0174`
- **Tags**: `['correction']`
- **Query**: *"Mehrin white dress max 1k, small. no, change that to extra small"*
- **Target Product**: `P0500` | **Agent Final**: `P0501`
- **Agent Commits**: `[[6, 'P0501']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Mehrin` | 54 | brand:Mehrin | - |
| 2 | `white` | 12 | colour:white, brand:Mehrin | - |
| 3 | `dress` | 7 | category:dresses, colour:white, brand:Mehrin | - |
| 4 | `max` | 7 | category:dresses, colour:white, brand:Mehrin | - |
| 5 | `1k,` | 3 | category:dresses, colour:white, brand:Mehrin, max:1000 | - |
| 6 | `small.` | 1 | category:dresses, colour:white, size:S, brand:Mehrin, max:1000 | **COMMITTED `P0501`** (Wrong!) |
| 7 | `no,` | 1 | category:dresses, colour:white, size:S, brand:Mehrin, max:1000 | - |
| 8 | `change` | 1 | category:dresses, colour:white, size:S, brand:Mehrin, max:1000 | - |
| 9 | `that` | 1 | category:dresses, colour:white, size:S, brand:Mehrin, max:1000 | - |
| 10 | `to` | 1 | category:dresses, colour:white, size:S, brand:Mehrin, max:1000 | - |
| 11 | `extra` | 1 | category:dresses, colour:white, size:S, brand:Mehrin, max:1000 | - |
| 12 | `small` | 1 | category:dresses, colour:white, size:XS, brand:Mehrin, max:1000 | - |

**Why it failed:** The agent committed at word 6 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0500`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #9: Request `dev-0183`
- **Tags**: `['correction']`
- **Query**: *"Strydo jogging shoes not more than twenty five hundred size 10 UK in white make that in red need it this week"*
- **Target Product**: `P0073` | **Agent Final**: `P0067`
- **Agent Commits**: `[[14, 'P0067']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `Strydo` | 100 | brand:Strydo | - |
| 2 | `jogging` | 100 | brand:Strydo | - |
| 3 | `shoes` | 33 | category:running shoes, brand:Strydo | - |
| 4 | `not` | 33 | category:running shoes, brand:Strydo | - |
| 5 | `more` | 33 | category:running shoes, brand:Strydo | - |
| 6 | `than` | 33 | category:running shoes, brand:Strydo | - |
| 7 | `twenty` | 33 | category:running shoes, brand:Strydo | - |
| 8 | `five` | 33 | category:running shoes, brand:Strydo | - |
| 9 | `hundred` | 9 | category:running shoes, brand:Strydo, max:2500 | - |
| 10 | `size` | 9 | category:running shoes, brand:Strydo, max:2500 | - |
| 11 | `10` | 3 | category:running shoes, size:10, brand:Strydo, max:2500 | - |
| 12 | `UK` | 3 | category:running shoes, size:10, brand:Strydo, max:2500 | - |
| 13 | `in` | 3 | category:running shoes, size:10, brand:Strydo, max:2500 | - |
| 14 | `white` | 1 | category:running shoes, colour:white, size:10, brand:Strydo, max:2500 | **COMMITTED `P0067`** (Wrong!) |
| 15 | `make` | 1 | category:running shoes, colour:white, size:10, brand:Strydo, max:2500 | - |
| 16 | `that` | 1 | category:running shoes, colour:white, size:10, brand:Strydo, max:2500 | - |
| 17 | `in` | 1 | category:running shoes, colour:white, size:10, brand:Strydo, max:2500 | - |
| 18 | `red` | 1 | category:running shoes, colour:red, size:10, brand:Strydo, max:2500 | - |
| 19 | `need` | 1 | category:running shoes, colour:red, size:10, brand:Strydo, max:2500 | - |
| 20 | `it` | 1 | category:running shoes, colour:red, size:10, brand:Strydo, max:2500 | - |
| 21 | `this` | 1 | category:running shoes, colour:red, size:10, brand:Strydo, max:2500 | - |
| 22 | `week` | 1 | category:running shoes, colour:red, size:10, brand:Strydo, max:2500 | - |

**Why it failed:** The agent committed at word 14 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0073`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #10: Request `dev-0190`
- **Tags**: `['correction']`
- **Query**: *"get me Zentrail gray joggers within 1700 rupees, M size wait, I meant black need it this week"*
- **Target Product**: `P0841` | **Agent Final**: `P0847`
- **Agent Commits**: `[[9, 'P0847']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `get` | 100 | - | - |
| 2 | `me` | 100 | - | - |
| 3 | `Zentrail` | 72 | brand:Zentrail | - |
| 4 | `gray` | 12 | colour:grey, brand:Zentrail | - |
| 5 | `joggers` | 10 | category:track pants, colour:grey, brand:Zentrail | - |
| 6 | `within` | 10 | category:track pants, colour:grey, brand:Zentrail | - |
| 7 | `1700` | 3 | category:track pants, colour:grey, brand:Zentrail, max:1700 | - |
| 8 | `rupees,` | 3 | category:track pants, colour:grey, brand:Zentrail, max:1700 | - |
| 9 | `M` | 1 | category:track pants, colour:grey, size:M, brand:Zentrail, max:1700 | **COMMITTED `P0847`** (Wrong!) |
| 10 | `size` | 1 | category:track pants, colour:grey, size:M, brand:Zentrail, max:1700 | - |
| 11 | `wait,` | 1 | category:track pants, colour:grey, size:M, brand:Zentrail, max:1700 | - |
| 12 | `I` | 1 | category:track pants, colour:grey, size:M, brand:Zentrail, max:1700 | - |
| 13 | `meant` | 1 | category:track pants, colour:grey, size:M, brand:Zentrail, max:1700 | - |
| 14 | `black` | 1 | category:track pants, colour:black, size:M, brand:Zentrail, max:1700 | - |
| 15 | `need` | 1 | category:track pants, colour:black, size:M, brand:Zentrail, max:1700 | - |
| 16 | `it` | 1 | category:track pants, colour:black, size:M, brand:Zentrail, max:1700 | - |
| 17 | `this` | 1 | category:track pants, colour:black, size:M, brand:Zentrail, max:1700 | - |
| 18 | `week` | 1 | category:track pants, colour:black, size:M, brand:Zentrail, max:1700 | - |

**Why it failed:** The agent committed at word 9 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0841`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #11: Request `dev-0191`
- **Tags**: `['correction']`
- **Query**: *"beige Pacevo sneakers under six thousand five hundred, size eight, no, change that to green"*
- **Target Product**: `P0118` | **Agent Final**: `P0142`
- **Agent Commits**: `[[10, 'P0142']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `beige` | 53 | colour:beige | - |
| 2 | `Pacevo` | 6 | colour:beige, brand:Pacevo | - |
| 3 | `sneakers` | 5 | category:sneakers, colour:beige, brand:Pacevo | - |
| 4 | `under` | 5 | category:sneakers, colour:beige, brand:Pacevo | - |
| 5 | `six` | 5 | category:sneakers, colour:beige, brand:Pacevo | - |
| 6 | `thousand` | 5 | category:sneakers, colour:beige, brand:Pacevo, max:6000 | - |
| 7 | `five` | 5 | category:sneakers, colour:beige, brand:Pacevo, max:6005 | - |
| 8 | `hundred,` | 5 | category:sneakers, colour:beige, brand:Pacevo, max:6500 | - |
| 9 | `size` | 5 | category:sneakers, colour:beige, brand:Pacevo, max:6500 | - |
| 10 | `eight,` | 1 | category:sneakers, colour:beige, size:8, brand:Pacevo, max:6500 | **COMMITTED `P0142`** (Wrong!) |
| 11 | `no,` | 1 | category:sneakers, colour:beige, size:8, brand:Pacevo, max:6500 | - |
| 12 | `change` | 1 | category:sneakers, colour:beige, size:8, brand:Pacevo, max:6500 | - |
| 13 | `that` | 1 | category:sneakers, colour:beige, size:8, brand:Pacevo, max:6500 | - |
| 14 | `to` | 1 | category:sneakers, colour:beige, size:8, brand:Pacevo, max:6500 | - |
| 15 | `green` | 1 | category:sneakers, colour:green, size:8, brand:Pacevo, max:6500 | - |

**Why it failed:** The agent committed at word 10 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0118`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #12: Request `dev-0197`
- **Tags**: `['correction']`
- **Query**: *"I need size 7 Strydo slides in navy, within Rs. 1500, no, change that to Urbanyx for the gym"*
- **Target Product**: `P0225` | **Agent Final**: `P0188`
- **Agent Commits**: `[[8, 'P0188']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `I` | 100 | - | - |
| 2 | `need` | 100 | - | - |
| 3 | `size` | 100 | - | - |
| 4 | `7` | 48 | size:7 | - |
| 5 | `Strydo` | 9 | size:7, brand:Strydo | - |
| 6 | `slides` | 4 | category:sandals, size:7, brand:Strydo | - |
| 7 | `in` | 4 | category:sandals, size:7, brand:Strydo | - |
| 8 | `navy,` | 1 | category:sandals, colour:navy, size:7, brand:Strydo | **COMMITTED `P0188`** (Wrong!) |
| 9 | `within` | 1 | category:sandals, colour:navy, size:7, brand:Strydo | - |
| 10 | `Rs.` | 1 | category:sandals, colour:navy, size:7, brand:Strydo | - |
| 11 | `1500,` | 1 | category:sandals, colour:navy, size:7, brand:Strydo, max:1500 | - |
| 12 | `no,` | 1 | category:sandals, colour:navy, size:7, brand:Strydo, max:1500 | - |
| 13 | `change` | 1 | category:sandals, colour:navy, size:7, brand:Strydo, max:1500 | - |
| 14 | `that` | 1 | category:sandals, colour:navy, size:7, brand:Strydo, max:1500 | - |
| 15 | `to` | 1 | category:sandals, colour:navy, size:7, brand:Strydo, max:1500 | - |
| 16 | `Urbanyx` | 1 | category:sandals, colour:navy, size:7, brand:Urbanyx, max:1500 | - |
| 17 | `for` | 1 | category:sandals, colour:navy, size:7, brand:Urbanyx, max:1500 | - |
| 18 | `the` | 1 | category:sandals, colour:navy, size:7, brand:Urbanyx, max:1500 | - |
| 19 | `gym` | 1 | category:sandals, colour:navy, size:7, brand:Urbanyx, max:1500 | - |

**Why it failed:** The agent committed at word 8 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0225`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #13: Request `dev-0223`
- **Tags**: `['correction']`
- **Query**: *"hey, do you have any Pacevo running shoes budget five thousand in blue, UK 10, wait, I meant red thanks"*
- **Target Product**: `P0060` | **Agent Final**: `P0056`
- **Agent Commits**: `[[15, 'P0056']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `hey,` | 100 | - | - |
| 2 | `do` | 100 | - | - |
| 3 | `you` | 100 | - | - |
| 4 | `have` | 100 | - | - |
| 5 | `any` | 100 | - | - |
| 6 | `Pacevo` | 100 | brand:Pacevo | - |
| 7 | `running` | 12 | category:running shoes, brand:Pacevo | - |
| 8 | `shoes` | 12 | category:running shoes, brand:Pacevo | - |
| 9 | `budget` | 12 | category:running shoes, brand:Pacevo | - |
| 10 | `five` | 12 | category:running shoes, brand:Pacevo | - |
| 11 | `thousand` | 12 | category:running shoes, brand:Pacevo, max:5000 | - |
| 12 | `in` | 12 | category:running shoes, brand:Pacevo, max:5000 | - |
| 13 | `blue,` | 4 | category:running shoes, colour:blue, brand:Pacevo, max:5000 | - |
| 14 | `UK` | 4 | category:running shoes, colour:blue, brand:Pacevo, max:5000 | - |
| 15 | `10,` | 1 | category:running shoes, colour:blue, size:10, brand:Pacevo, max:5000 | **COMMITTED `P0056`** (Wrong!) |
| 16 | `wait,` | 1 | category:running shoes, colour:blue, size:10, brand:Pacevo, max:5000 | - |
| 17 | `I` | 1 | category:running shoes, colour:blue, size:10, brand:Pacevo, max:5000 | - |
| 18 | `meant` | 1 | category:running shoes, colour:blue, size:10, brand:Pacevo, max:5000 | - |
| 19 | `red` | 1 | category:running shoes, colour:red, size:10, brand:Pacevo, max:5000 | - |
| 20 | `thanks` | 1 | category:running shoes, colour:red, size:10, brand:Pacevo, max:5000 | - |

**Why it failed:** The agent committed at word 15 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0060`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #14: Request `dev-0237`
- **Tags**: `['correction']`
- **Query**: *"I'm looking for yellow dress Mehrin brand size XL. sorry, I meant M size for office"*
- **Target Product**: `P0522` | **Agent Final**: `P0524`
- **Agent Commits**: `[[9, 'P0524']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `I'm` | 100 | - | - |
| 2 | `looking` | 100 | - | - |
| 3 | `for` | 100 | - | - |
| 4 | `yellow` | 27 | colour:yellow | - |
| 5 | `dress` | 10 | category:dresses, colour:yellow | - |
| 6 | `Mehrin` | 5 | category:dresses, colour:yellow, brand:Mehrin | - |
| 7 | `brand` | 5 | category:dresses, colour:yellow, brand:Mehrin | - |
| 8 | `size` | 5 | category:dresses, colour:yellow, brand:Mehrin | - |
| 9 | `XL.` | 1 | category:dresses, colour:yellow, size:XL, brand:Mehrin | **COMMITTED `P0524`** (Wrong!) |
| 10 | `sorry,` | 1 | category:dresses, colour:yellow, size:XL, brand:Mehrin | - |
| 11 | `I` | 1 | category:dresses, colour:yellow, size:XL, brand:Mehrin | - |
| 12 | `meant` | 1 | category:dresses, colour:yellow, size:XL, brand:Mehrin | - |
| 13 | `M` | 1 | category:dresses, colour:yellow, size:M, brand:Mehrin | - |
| 14 | `size` | 1 | category:dresses, colour:yellow, size:M, brand:Mehrin | - |
| 15 | `for` | 1 | category:dresses, colour:yellow, size:M, brand:Mehrin | - |
| 16 | `office` | 1 | category:dresses, colour:yellow, size:M, brand:Mehrin | - |

**Why it failed:** The agent committed at word 9 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0522`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #15: Request `dev-0243`
- **Tags**: `['correction']`
- **Query**: *"I'm looking for uh Urbanyx black jacket extra small, under thirty five hundred. no, change that to S size"*
- **Target Product**: `P0731` | **Agent Final**: `P0730`
- **Agent Commits**: `[[13, 'P0730']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `I'm` | 100 | - | - |
| 2 | `looking` | 100 | - | - |
| 3 | `for` | 100 | - | - |
| 4 | `uh` | 100 | - | - |
| 5 | `Urbanyx` | 100 | brand:Urbanyx | - |
| 6 | `black` | 49 | colour:black, brand:Urbanyx | - |
| 7 | `jacket` | 11 | category:jackets, colour:black, brand:Urbanyx | - |
| 8 | `extra` | 11 | category:jackets, colour:black, brand:Urbanyx | - |
| 9 | `small,` | 3 | category:jackets, colour:black, size:XS, brand:Urbanyx | - |
| 10 | `under` | 3 | category:jackets, colour:black, size:XS, brand:Urbanyx | - |
| 11 | `thirty` | 3 | category:jackets, colour:black, size:XS, brand:Urbanyx | - |
| 12 | `five` | 3 | category:jackets, colour:black, size:XS, brand:Urbanyx | - |
| 13 | `hundred.` | 1 | category:jackets, colour:black, size:XS, brand:Urbanyx, max:3500 | **COMMITTED `P0730`** (Wrong!) |
| 14 | `no,` | 1 | category:jackets, colour:black, size:XS, brand:Urbanyx, max:3500 | - |
| 15 | `change` | 1 | category:jackets, colour:black, size:XS, brand:Urbanyx, max:3500 | - |
| 16 | `that` | 1 | category:jackets, colour:black, size:XS, brand:Urbanyx, max:3500 | - |
| 17 | `to` | 1 | category:jackets, colour:black, size:XS, brand:Urbanyx, max:3500 | - |
| 18 | `S` | 1 | category:jackets, colour:black, size:S, brand:Urbanyx, max:3500 | - |
| 19 | `size` | 1 | category:jackets, colour:black, size:S, brand:Urbanyx, max:3500 | - |

**Why it failed:** The agent committed at word 13 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0731`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #16: Request `dev-0245`
- **Tags**: `['code_mixed', 'correction']`
- **Query**: *"ek uh Tanaro casual shirt 2XL below 2000 in navy sorry, matlab only Loomsy chahiye please"*
- **Target Product**: `P0366` | **Agent Final**: `P0316`
- **Agent Commits**: `[[10, 'P0316']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `ek` | 100 | - | - |
| 2 | `uh` | 100 | - | - |
| 3 | `Tanaro` | 92 | brand:Tanaro | - |
| 4 | `casual` | 92 | brand:Tanaro | - |
| 5 | `shirt` | 18 | category:shirts, brand:Tanaro | - |
| 6 | `2XL` | 2 | category:shirts, size:XXL, brand:Tanaro | - |
| 7 | `below` | 2 | category:shirts, size:XXL, brand:Tanaro | - |
| 8 | `2000` | 2 | category:shirts, size:XXL, brand:Tanaro, max:2000 | - |
| 9 | `in` | 2 | category:shirts, size:XXL, brand:Tanaro, max:2000 | - |
| 10 | `navy` | 1 | category:shirts, colour:navy, size:XXL, brand:Tanaro, max:2000 | **COMMITTED `P0316`** (Wrong!) |
| 11 | `sorry,` | 1 | category:shirts, colour:navy, size:XXL, brand:Tanaro, max:2000 | - |
| 12 | `matlab` | 1 | category:shirts, colour:navy, size:XXL, brand:Tanaro, max:2000 | - |
| 13 | `only` | 1 | category:shirts, colour:navy, size:XXL, brand:Tanaro, max:2000 | - |
| 14 | `Loomsy` | 1 | category:shirts, colour:navy, size:XXL, brand:Loomsy, max:2000 | - |
| 15 | `chahiye` | 1 | category:shirts, colour:navy, size:XXL, brand:Loomsy, max:2000 | - |
| 16 | `please` | 1 | category:shirts, colour:navy, size:XXL, brand:Loomsy, max:2000 | - |

**Why it failed:** The agent committed at word 10 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0366`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #17: Request `dev-0256`
- **Tags**: `['correction']`
- **Query**: *"hi, I want UK 9 Strydo sandals in navy blue, up to 1,500, actually, make it Urbanyx"*
- **Target Product**: `P0227` | **Agent Final**: `P0190`
- **Agent Commits**: `[[9, 'P0190']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `hi,` | 100 | - | - |
| 2 | `I` | 100 | - | - |
| 3 | `want` | 100 | - | - |
| 4 | `UK` | 100 | - | - |
| 5 | `9` | 57 | size:9 | - |
| 6 | `Strydo` | 12 | size:9, brand:Strydo | - |
| 7 | `sandals` | 4 | category:sandals, size:9, brand:Strydo | - |
| 8 | `in` | 4 | category:sandals, size:9, brand:Strydo | - |
| 9 | `navy` | 1 | category:sandals, colour:navy, size:9, brand:Strydo | **COMMITTED `P0190`** (Wrong!) |
| 10 | `blue,` | 1 | category:sandals, colour:navy, size:9, brand:Strydo | - |
| 11 | `up` | 1 | category:sandals, colour:navy, size:9, brand:Strydo | - |
| 12 | `to` | 1 | category:sandals, colour:navy, size:9, brand:Strydo | - |
| 13 | `1,500,` | 1 | category:sandals, colour:navy, size:9, brand:Strydo, max:1500 | - |
| 14 | `actually,` | 1 | category:sandals, colour:navy, size:9, brand:Strydo, max:1500 | - |
| 15 | `make` | 1 | category:sandals, colour:navy, size:9, brand:Strydo, max:1500 | - |
| 16 | `it` | 1 | category:sandals, colour:navy, size:9, brand:Strydo, max:1500 | - |
| 17 | `Urbanyx` | 1 | category:sandals, colour:navy, size:9, brand:Urbanyx, max:1500 | - |

**Why it failed:** The agent committed at word 9 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0227`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #18: Request `dev-0273`
- **Tags**: `['correction']`
- **Query**: *"pink shirt from Northweft, max nine hundred small, sorry, I meant XL for my dad"*
- **Target Product**: `P0329` | **Agent Final**: `P0326`
- **Agent Commits**: `[[8, 'P0326']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `pink` | 25 | colour:pink | - |
| 2 | `shirt` | 13 | category:shirts, colour:pink | - |
| 3 | `from` | 13 | category:shirts, colour:pink | - |
| 4 | `Northweft,` | 4 | category:shirts, colour:pink, brand:Northweft | - |
| 5 | `max` | 4 | category:shirts, colour:pink, brand:Northweft | - |
| 6 | `nine` | 4 | category:shirts, colour:pink, brand:Northweft | - |
| 7 | `hundred` | 4 | category:shirts, colour:pink, brand:Northweft, max:900 | - |
| 8 | `small,` | 1 | category:shirts, colour:pink, size:S, brand:Northweft, max:900 | **COMMITTED `P0326`** (Wrong!) |
| 9 | `sorry,` | 1 | category:shirts, colour:pink, size:S, brand:Northweft, max:900 | - |
| 10 | `I` | 1 | category:shirts, colour:pink, size:S, brand:Northweft, max:900 | - |
| 11 | `meant` | 1 | category:shirts, colour:pink, size:S, brand:Northweft, max:900 | - |
| 12 | `XL` | 1 | category:shirts, colour:pink, size:XL, brand:Northweft, max:900 | - |
| 13 | `for` | 1 | category:shirts, colour:pink, size:XL, brand:Northweft, max:900 | - |
| 14 | `my` | 1 | category:shirts, colour:pink, size:XL, brand:Northweft, max:900 | - |
| 15 | `dad` | 1 | category:shirts, colour:pink, size:XL, brand:Northweft, max:900 | - |

**Why it failed:** The agent committed at word 8 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0329`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #19: Request `dev-0274`
- **Tags**: `['correction']`
- **Query**: *"hi, I want jogging shoes in black size 10 only Pacevo. sorry, I meant size nine"*
- **Target Product**: `P0063` | **Agent Final**: `P0064`
- **Agent Commits**: `[[9, 'P0064']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `hi,` | 100 | - | - |
| 2 | `I` | 100 | - | - |
| 3 | `want` | 100 | - | - |
| 4 | `jogging` | 100 | - | - |
| 5 | `shoes` | 79 | category:running shoes | - |
| 6 | `in` | 79 | category:running shoes | - |
| 7 | `black` | 7 | category:running shoes, colour:black | - |
| 8 | `size` | 7 | category:running shoes, colour:black | - |
| 9 | `10` | 1 | category:running shoes, colour:black, size:10 | **COMMITTED `P0064`** (Wrong!) |
| 10 | `only` | 1 | category:running shoes, colour:black, size:10 | - |
| 11 | `Pacevo.` | 1 | category:running shoes, colour:black, size:10, brand:Pacevo | - |
| 12 | `sorry,` | 1 | category:running shoes, colour:black, size:10, brand:Pacevo | - |
| 13 | `I` | 1 | category:running shoes, colour:black, size:10, brand:Pacevo | - |
| 14 | `meant` | 1 | category:running shoes, colour:black, size:10, brand:Pacevo | - |
| 15 | `size` | 1 | category:running shoes, colour:black, size:10, brand:Pacevo | - |
| 16 | `nine` | 1 | category:running shoes, colour:black, size:9, brand:Pacevo | - |

**Why it failed:** The agent committed at word 9 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0063`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---

### Failure #20: Request `dev-0292`
- **Tags**: `['correction']`
- **Query**: *"get me white dress large, from Loomsy sorry, I meant size M"*
- **Target Product**: `P0505` | **Agent Final**: `P0506`
- **Agent Commits**: `[[7, 'P0506']]`
- **Wrong Commits Count**: 1

**Word-by-word Stream Trace:**

| Word # | Word | Candidates | Extracted Filters | Action / State |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `get` | 100 | - | - |
| 2 | `me` | 100 | - | - |
| 3 | `white` | 67 | colour:white | - |
| 4 | `dress` | 11 | category:dresses, colour:white | - |
| 5 | `large,` | 2 | category:dresses, colour:white, size:L | - |
| 6 | `from` | 2 | category:dresses, colour:white, size:L | - |
| 7 | `Loomsy` | 1 | category:dresses, colour:white, size:L, brand:Loomsy | **COMMITTED `P0506`** (Wrong!) |
| 8 | `sorry,` | 1 | category:dresses, colour:white, size:L, brand:Loomsy | - |
| 9 | `I` | 1 | category:dresses, colour:white, size:L, brand:Loomsy | - |
| 10 | `meant` | 1 | category:dresses, colour:white, size:L, brand:Loomsy | - |
| 11 | `size` | 1 | category:dresses, colour:white, size:L, brand:Loomsy | - |
| 12 | `M` | 1 | category:dresses, colour:white, size:M, brand:Loomsy | - |

**Why it failed:** The agent committed at word 7 when candidate count reached 1 on the pre-correction filters. However, the shopper subsequently said a correction phrase (e.g. `'oops'`, `'sorry'`, `'wait'`), changing the required product to `P0505`. Because the agent committed early without waiting for closure, it incurred a wrong commit.

---
