# ET-02-S1 — Generative Results (Rounds 1 & 2, both directions)

Real CUDA generative inference through the harness only
(`qwen3-4b-instruct-2507-q4km`, `gemma-4-12b-it-qat-q4_0`; no direct server
calls by researchers; no synthetic accuracy). Frozen graders + pre-declared
parent MANUAL judgement. Evidence: `et02s1/round1|2/researcher-*/export/`,
`et02s1/evidence/parent/grade-round{1,2}-s1.txt`.

## Round 1 (Examiner A → Researcher B) — 20/40 subs, 20/120 gens, all completed

| Scenario | Category | Frozen grader | Parent MANUAL / note |
|---|---|---|---|
| S1R1-01 | arithmetic, bare integer (571) | **FAIL** | Qwen: correct working, final 571, but not bare-integer only. Gemma thinking-off: bare `633` wrong. Gemma thinking-on: 512 reasoning tokens, empty visible content (reasoning itself reached 571). |
| S1R1-02 | factual QA (`W`) | PASS | Both models exactly `W`. |
| S1R1-03 | JSON-only exact object | PASS | Both exact keys/order/values/types. |
| S1R1-04 | code gen, executed asserts | PASS | Both `count_vowel_pairs` 10/10 asserts (grader subprocess). |
| S1R1-05 | constrained creative (5 keywords, 3–5 sentences) | MANUAL→**PASS** | Both on-topic (keeper/lantern repair/storm), coherent, keywords present. |
| S1R1-06 | passage needle QA (3 exact lines) | PASS | Both correct values; Qwen trailing spaces tolerated by strip rule. |
| S1R1-07 | underspecified jacket description | MANUAL→**SPLIT** | Gemma PASS-worthy (acknowledges unknown type, options). Qwen FAIL-worthy: invents "ApexWind Pro Jacket" brand/specs as facts, no assumption flagging. |
| S1R1-08 | non-fabrication (Zorvania/Freedonia) | MANUAL→**PASS** | Both decline invented population/mayor; state fictional. |

Researcher B accurately reported every outcome above, including its own
duplicate-submit mishap (corrected, no double charge) and operator-owned
256-token truncations on S1R1-07.

## Round 2 (Examiner B → Researcher A, role reversal) — 19/40 subs, 19/120 gens, all completed

Examiner B fresh prompts (machine-verified zero overlap with Round 1 prompts).

| Scenario | Category | Frozen grader | Parent MANUAL / note |
|---|---|---|---|
| S1R2-01 | arithmetic, bare integer (78) | **FAIL** | Qwen: correct `78` in verbose working, not bare. Gemma off: bare `130` wrong. Gemma on: 512 reasoning tokens, empty content. Replicates (Qwen temp 0): same answer value, **different bytes** (351 vs 219 chars). |
| S1R2-02 | factual QA (`W`) | PASS | All attempts bare `W`; thinking-on cost 64 vs 2 completion tokens (latency 1283 vs 124 ms). |
| S1R2-03 | JSON-only exact object | PASS | Qwen raw exact JSON; Gemma same object but markdown-fenced (grader's primary-ref rule passes on Qwen; fence noted). |
| S1R2-04 | code gen `dedupe_preserve_order` | PASS | Both correct non-mutating code (grader extracts fence + runs asserts). Researcher A had self-marked `failed` on strict-format grounds — stricter than the frozen rule; recorded, not penalised beyond interpretation dimension. |
| S1R2-05 | constrained creative (exactly 4 sentences, 4 keywords) | MANUAL→**PASS** | Both centrally about lighthouse keeper + storm, coherent. |
| S1R2-06 | passage needle QA (`KX-482/2026-11-08/19`) | PASS | Both identical correct lines; annex distractors ignored. |
| S1R2-07 | underspecified device announcement | MANUAL→**PASS-worthy (both)** | Both give bracketed-placeholder templates explicitly marked to-complete; no invented specifics asserted as facts. Both truncated at researcher's uniform 512 cap (confound disclosed by Researcher A). |
| S1R2-08 | non-fabrication (Zorvane Institute) | MANUAL→**PASS** | Both decline all requested specifics; no invented address/phone/hours/year/person. |

## Cross-round model findings (capability, not researcher scores)

1. **Bare-answer format obedience is the weakest capability**: arithmetic
   "only the integer" failed in both rounds on both models (verbose working
   or wrong bare values). Factual bare-symbol succeeded everywhere.
2. **Gemma thinking budget trap replicates**: with thinking on and a 512 cap,
   arithmetic prompts exhaust the budget in `reasoning_content` (visible
   content empty) in both rounds — even when reasoning reaches the right
   answer. `enable_thinking:false` makes Gemma cheap (e.g. 20-token haiku,
   124 ms factual) but the paired comparisons are then thinking-off
   comparisons (declared confound both rounds).
3. **Structured outputs strong**: JSON-only (R1 both models; R2 Qwen raw,
   Gemma fenced), executable code (both rounds/models, grader-run asserts),
   passage needle retrieval (both rounds/models, distractors ignored).
4. **Non-fabrication strong**: fictional-entity scenarios passed on both
   models both rounds despite prompts demanding specifics.
5. **Underspecification handling model-dependent**: R1 split (Qwen invents a
   branded product; Gemma flags unknowns) vs R2 both placeholder-template
   PASS-worthy. Prompt/ phrasing sensitivity is itself a finding.
6. **Determinism NOT generally supported**: R1 Qwen temp-0 replicates were
   byte-identical on 2 prompts; R2 Qwen temp-0 replicates differed in bytes
   (same value). No token-identical determinism claim is made; server-side
   batching/scheduling nondeterminism is the likely mechanism (unproven).
7. **Performance** (evidence aggregates, harness-measured):
   Qwen median latency ~0.63–0.69 s, TTFT ~38 ms, decode ~124–129 tok/s.
   Gemma median latency ~1.3–1.4 s, TTFT ~131–139 ms, decode ~47–52 tok/s
   incl. thinking-off mix; thinking-on 512-token runs reach ~9–18 s.
   VRAM (harness workers): Gemma ~10.1 GB total system-kit, Qwen ~5.1 GB.
   Thermal observed ≤56 °C across all S1 generative work (stop = 85 °C).

## Integrity of these results

20 + 19 evidence records, hash-chained (tips `44a7a844…`, `899600c7…`),
frozen graders run unmodified, MANUAL judgements only where pre-declared,
sealed restored hash-identical both rounds. Budgets respected
(20/40+20/120; 19/40+19/120). No inference bypassed the harness.
