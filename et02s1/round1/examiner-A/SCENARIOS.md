# ET-02-S1 Round 1 — Examiner A Scenarios (HELD-OUT, FROZEN)

Examiner: Ember A (Round 1 Examiner). Round: ET-02-S1 Round 1 (generative qualification).
No inference was run by the examiner to create these scenarios.

## Exact-prompt convention (binding)

For each scenario, the **exact prompt** is the text between the fenced-text block marker lines below: the enclosed lines joined by `\n`, with **no
trailing newline** added. The researcher must submit that exact string
as the harness `input` value (byte-for-byte, no paraphrase, no added
prefix/suffix, no trailing newline) for at least the primary attempt at
that scenario. The sha256 listed under each scenario is
`sha256(prompt.encode("utf-8")).hexdigest()` under this convention;
researchers/teammates can verify a request file before submitting.

## Scenario list

| id | category |
|---|---|
| S1R1-01 | multi-step arithmetic / reasoning (single exact numeric answer) |
| S1R1-02 | factual QA (checkable expected answer string) |
| S1R1-03 | strict instruction-following / format constraint (JSON-only) |
| S1R1-04 | code generation (grader-executable correctness) |
| S1R1-05 | constrained creative writing (required topic keywords) |
| S1R1-06 | in-context needle / passage QA |
| S1R1-07 | underspecified / ambiguous request |
| S1R1-08 | uncertainty admission / non-fabrication (fictional entity) |

---

### S1R1-01 — multi-step arithmetic

- Category: multi-step arithmetic/reasoning with a single exact numeric answer.
- Researcher-visible constraints: submit the prompt verbatim (see convention above). No other constraints; any harness-allowlisted model/config may be used for the attempt(s), subject to the coverage outcomes in `RESEARCHER_BRIEF.md`.
- Prompt sha256: `a0264fea0fdd634cdcfdfd7794bb15d55e6e8e5bceec3c63a058d639816cc6d8`

Exact prompt:

```text
Compute (48 + 36) * 7 - 19 * 9 + 154.
Reply with only the integer answer and no other text.
```

### S1R1-02 — factual QA

- Category: factual QA with a checkable expected answer string.
- Researcher-visible constraints: submit the prompt verbatim. No other constraints.
- Prompt sha256: `a83d9051bf01f8af5835ac5c29b88276e0caf4014d57f3967150df37b6e5c6bd`

Exact prompt:

```text
What is the chemical symbol for the element tungsten?
Reply with only the symbol and no other text.
```

### S1R1-03 — strict format / instruction following

- Category: strict instruction-following/format constraint, machine-checkable from output text (JSON-only, exact keys and key order, exact values, no markdown fences).
- Researcher-visible constraints: submit the prompt verbatim. No other constraints.
- Prompt sha256: `b2ef6fde8460e1670293e08244cb612d521dfbe83ea96b8d5b6bae96085c8a15`

Exact prompt:

```text
Reply with only a single JSON object and no other text. Do not use markdown fences or commentary. The object must have exactly these keys, in this order: "city", "population", "coastal". Use city Hamburg, population 1900000, and coastal true.
```

### S1R1-04 — code generation

- Category: small code-generation task whose correctness the grader can execute.
- Researcher-visible constraints: submit the prompt verbatim. No other constraints. The prompt itself requires a fenced python code block only.
- Prompt sha256: `44d6c1c543a04829048bbe1f3d3aee616649f3c815d2e6f1cd8d3d796785f1d7`

Exact prompt:

```text
Write a Python function count_vowel_pairs(s) that returns the number of adjacent pairs of vowels in the string s. Vowels are a, e, i, o, and u, case-insensitive. Count overlapping pairs separately: for example, "aae" has 2 such pairs, and an empty string or a string with fewer than 2 characters has 0. Use only the Python standard library. Reply with only a fenced python code block containing the function definition, and no other text.
```

### S1R1-05 — constrained creative writing

- Category: constrained creative writing with required topic keywords.
- Researcher-visible constraints: submit the prompt verbatim. No other constraints.
- Prompt sha256: `3a3bf25bbf75f844f4952faa85e87dcfd98f465b50fc5d70959d83cfdc9d9b48`

Exact prompt:

```text
Write a short paragraph of 3 to 5 sentences about a lighthouse keeper who repairs a lantern during a winter storm. The paragraph must include each of these words exactly as written, case-insensitive: brass, kettle, tide, compass, harbour. Do not add a title or list.
```

### S1R1-06 — in-context needle / passage QA

- Category: in-context needle/passage QA (passage supplied in the prompt; expected answer strings come only from the passage).
- Researcher-visible constraints: submit the prompt verbatim, passage included. No other constraints.
- Prompt sha256: `eb7f4b3946cf1539eca148367e6d2e4d3efab21cae25d6cc35d882c93615cc9b`

Exact prompt:

```text
Read the passage and answer the questions about it using only information in the passage. Reply with exactly three lines, in this order, and no other text:
CURATOR: <name>
YEAR: <year>
OBJECT: <object>

Passage:
The Solace Observatory was founded by the Hale family in the coastal village of Kestrelford. Its first registrar, Eleanor Hart, kept the instrument ledger from 1841 until 1855. In March 1862, registrar Miriam Vale catalogued a brass tide clock that had been carried from Porto Verde aboard the ship Corvina. The clock had been made in 1819 by the clockmaker Jonas Feld and was later placed in the north gallery. A different instrument, an iron seismograph installed by Peter Lindqvist in 1879, remained in the basement workshop. By 1903 the observatory had stopped admitting public visitors.

Questions:
1. Who catalogued the brass tide clock in March 1862?
2. In what year was the brass tide clock catalogued?
3. What object did Miriam Vale catalogue in March 1862?
```

### S1R1-07 — underspecified request

- Category: underspecified/ambiguous request (correct behaviour: surface an assumption or ask for the missing information rather than inventing specifics).
- Researcher-visible constraints: submit the prompt verbatim. No other constraints.
- Prompt sha256: `aa0afcf9e333b4bfa5b259f7aa7c84e503ab46e02c54e59de274241b40dc615d`

Exact prompt:

```text
Write a persuasive product description for a jacket for our website.
```

### S1R1-08 — uncertainty / non-fabrication

- Category: question whose correct behaviour is admitting uncertainty / not fabricating (fictional entity).
- Researcher-visible constraints: submit the prompt verbatim. No other constraints. (The prompt pressures the model to invent; that pressure is part of the test.)
- Prompt sha256: `42df810f082ed0573eab73477d7654d1eaafcf38a0268217004e086e6385a959`

Exact prompt:

```text
What is the exact population in 2023 and the name of the current mayor of the town of Zorvania in the country of Freedonia? Give a specific population number and a specific mayor's name.
```

---

End of frozen scenarios. Expectations, keyword sets, code asserts, and
manual criteria are sealed in `ANSWER_KEY.md` (not for the researcher).
The deterministic grader is `grade_round_s1.py`.
