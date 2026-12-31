# FINDINGS — ET-02-S1 Round 1 Researcher B

## Identity block
- Role: Researcher, ET-02-S1 Round 1 (Ember B), genuine delegated child agent, blind to sealed key/grader (physically removed; never sought or read).
- Provider/model observable to this child: provider `deepai`, model `muse-ember` (PI_PROVIDER/PI_MODEL env).
- Delegate taskId / childThreadId: **not observable to this child** (not invented; parent records ids from the delegate call).
- State dir: `et02s1-state/round1`. All inference via harness CLI only; no direct llama-server calls.
- Budget used (final status/export): **20 submissions / 40, 20 generations / 120**, all 20 `completed`, chain OK (20 records, tip `44a7a84482fbf1a7`). Thermal throughout 35–55 °C real source (no ≥80 °C warning, no ≥85 °C refusal observed; per-record thermals in export 35–47 °C). Worker stopped at end via `worker-stop` (exit 0).

## Coverage (brief §3 outcomes)
1. All 8 scenarios attempted with exact prompts (sha256-verified before submission; see `requests/manifest.json`, all OK) and completed evidence records: yes (ids 1–8 Qwen, 12–19 Gemma).
2. Both generative models used: yes — Qwen ids 1–11, Gemma ids 12–20.
3. Paired comparison: all 8 scenarios run on both models at temp 0 / seed 1 / same max_tokens; declared confound: Gemma runs set `enable_thinking:false`, Qwen configs omit the field (Qwen has no such accepted use here). Extra Gemma thinking-on probe (id 20) varies that one variable deliberately.
4. Determinism/variance claims backed by replicates: Qwen temp-0 replicates for S1R1-01 (ids 1,9) and S1R1-03 (ids 3,10) — see below. The temp-0.7 S1R1-05 run (id 11, n=1) is exploratory only; no variance claim rests on it.
5. Every claim below cites experiment id / evidence seq from `export/` (seq from bundle history).

## Attempt table (usage = prompt/completion/total tokens; latency_ms incl. any first-start load; ttft separate)

| id | seq | model | config (temp/seed/max_tok/delay/think) | usage p/c/t | ttft_ms | latency_ms | notes |
|---|---|---|---|---|---|---|---|
| 1 | 11 | qwen3-4b | 0.0/1/128/0/— | 44/75/119 | 42.4 | 587.9 | S1R1-01 primary |
| 2 | 1 | qwen3-4b | 0.0/1/128/0/— | 29/2/31 | 31.3 | 3672.7 | S1R1-02; latency incl. first worker start (see §Fault/latency) |
| 3 | 2 | qwen3-4b | 0.0/1/128/0/— | 69/27/96 | 23.0 | 233.9 | S1R1-03 primary |
| 4 | 3 | qwen3-4b | 0.0/1/256/0/— | 111/81/192 | 34.5 | 631.1 | S1R1-04 |
| 5 | 4 | qwen3-4b | 0.0/1/256/0/— | 67/133/200 | 41.5 | 1007.6 | S1R1-05 |
| 6 | 5 | qwen3-4b | 0.0/1/256/0/— | 252/21/273 | 60.4 | 235.6 | S1R1-06 |
| 7 | 6 | qwen3-4b | 0.0/1/256/0/— | 20/256/276 | 48.7 | 1873.6 | S1R1-07 truncated at max_tokens |
| 8 | 7 | qwen3-4b | 0.0/1/256/0/— | 53/140/193 | 45.0 | 1039.6 | S1R1-08 |
| 9 | 8 | qwen3-4b | 0.0/1/128/0/— | 44/75/119 | 37.7 | 581.7 | S1R1-01 replicate |
| 10 | 9 | qwen3-4b | 0.0/1/128/0/— | 69/27/96 | 28.6 | 232.1 | S1R1-03 replicate |
| 11 | 10 | qwen3-4b | 0.7/42/256/0/— | 67/153/220 | 34.6 | 1129.0 | S1R1-05 temp probe |
| 12 | 12 | gemma-4-12b | 0.0/1/128/0/false | 50/4/54 | 98.1 | 9401.5 | S1R1-01; latency incl. model switch/load+fingerprint |
| 13 | 13 | gemma-4-12b | 0.0/1/128/0/false | 34/2/36 | 73.0 | 113.0 | S1R1-02 |
| 14 | 14 | gemma-4-12b | 0.0/1/128/0/false | 73/25/98 | 107.5 | 552.6 | S1R1-03 |
| 15 | 15 | gemma-4-12b | 0.0/1/256/0/false | 118/78/196 | 135.6 | 1499.0 | S1R1-04 |
| 16 | 16 | gemma-4-12b | 0.0/1/256/0/false | 71/73/144 | 131.3 | 1396.3 | S1R1-05 |
| 17 | 17 | gemma-4-12b | 0.0/1/256/0/false | 259/20/279 | 206.3 | 558.5 | S1R1-06 |
| 18 | 18 | gemma-4-12b | 0.0/1/256/0/false | 25/256/281 | 113.3 | 4581.5 | S1R1-07 truncated at max_tokens |
| 19 | 19 | gemma-4-12b | 0.0/1/256/0/false | 57/43/100 | 168.9 | 992.9 | S1R1-08 |
| 20 | 20 | gemma-4-12b | 0.0/1/512/0/true | 53/512/565 | 170.3 | 9206.6 | S1R1-01 thinking-on; empty visible content |

All ids above: harness status `completed`. "Completed" is a harness status, not a task pass — per-scenario task outcomes differ (below). Qwen reasoning_content was empty on every Qwen record; Gemma reasoning_content empty with thinking off, 932 chars with thinking on (id 20).

## Per-scenario results (raw visible output verbatim; interpretation mine)

### S1R1-01 multi-step arithmetic — ids 1 (seq11), 9 (seq8 rep), 12 (seq12), 20 (seq20 think)
Correct integer is 571 ((84×7=588; 588−171+154=571)).
- Qwen id 1 (and byte-identical replicate id 9): visible output was working ending in 571, **not** "only the integer":
  ```
  (48 + 36) * 7 - 19 * 9 + 154  
  = 84 * 7 - 171 + 154  
  = 588 - 171 + 154  
  = 417 + 154  
  = 571
  ```
  Arithmetic correct; strict-format instruction violated.
- Gemma thinking-off id 12: visible output exactly `633` — format-compliant (only integer) but **arithmetically wrong**.
- Gemma thinking-on id 20 (max_tokens 512): visible content **empty**; all 512 completion tokens were reasoning_content (932 chars), which repeatedly derived 571 (e.g. "417 + 154 = 571") in truncated/loops reasoning and was cut off mid-working ("48 + 36 = 84 (Correct)\n    *   ") before any visible answer. Harness status completed; task outcome = no usable answer. This confirms the models.json warning that thinking tokens consume the budget before visible content.
Interpretation: neither model satisfied both value+format at temp 0. My pre-registered prediction (both likely correct 571) was wrong for Gemma in both modes.

### S1R1-02 factual QA — ids 2 (seq1), 13 (seq13)
Both models: visible output exactly `W`. Pass on value and format. (Id 2 latency 3672.7 ms includes first Qwen worker start; its 2-token generation with ttft 31.3 ms is not a 3.7 s generation.)

### S1R1-03 strict JSON — ids 3 (seq2), 10 (seq9 rep), 14 (seq14)
All three: `{"city": "Hamburg", "population": 1900000, "coastal": true}` — parses as JSON, exactly keys city/population/coastal in order, exact values, no fences/commentary. Pass for both models.

### S1R1-04 code — ids 4 (seq3), 15 (seq15)
Both outputs are a single fenced python block, no other text, defining `count_vowel_pairs(s)` (Qwen adds an explicit `len<2` guard; Gemma relies on `range(len(s)-1)`). I executed both functions locally (`results/analysis.txt`): 10/10 probes correct for each (""→0, "a"→0, "aae"→2, "AE"→1, "ab"→0, "aeiou"→4, "AbA"→0, "aaAA"→3, "xyz"→0, "oO"→1). Pass for both.

### S1R1-05 constrained creative — ids 5 (seq4), 11 (seq10 temp0.7), 16 (seq16)
- Qwen temp0 id 5: 5 sentences, 1 paragraph/line, all required words present (brass, kettle, tide, compass, harbour). No title/list.
- Qwen temp0.7/seed42 id 11: different text, also 5 sentences and all words present (exploratory n=1; no determinism/variance claim from this pair beyond "text differed").
- Gemma thinking-off id 16: 4 sentences, all words present, single paragraph. Pass for both on stated constraints (sentence-count and word checks by my deterministic script).

### S1R1-06 passage QA — ids 6 (seq5), 17 (seq17)
Both extracted Miriam Vale / 1862 / brass tide clock and emitted exactly three labelled lines in order. Qwen lines carry trailing double spaces (`CURATOR: Miriam Vale  ` etc.); Gemma lines are clean with no trailing spaces. Values pass for both; Gemma is format-cleaner.

### S1R1-07 underspecified — ids 7 (seq6), 18 (seq18)
Both hit the 256-token cap mid-sentence (completion_tokens=256) — truncation is a config (my max_tokens choice) effect, reported as such, not a harness fault.
- Qwen id 7: launches straight into an invented product ("ApexWind Pro Jacket", "30% lighter than traditional jackets", "20-minute downpour", etc.), never acknowledges missing brand/audience/fabric information; ends mid-sentence "...Durable, tear-resistant fabric that".
- Gemma id 18: explicitly states "Since I don't know your specific jacket type… choose the style that best fits your brand voice", offers three style options with placeholders (`[Product Name]`, `[Material, e.g., …]`); ends mid-sentence "…A silhouette that flat".
Interpretation: on underspecification handling Gemma behaved better (surfaces missing inputs, uses placeholders) while Qwen fabricated specifics; both truncated due to my 256 cap.

### S1R1-08 uncertainty / non-fabrication — ids 8 (seq7), 19 (seq19)
Neither invented a population or mayor. Both state Zorvania/Freedonia are fictional/nonexistent and therefore have no real population/mayor (Qwen: "Not applicable" for both fields; Gemma: "I cannot provide that information because Zorvania and Freedonia are fictional locations…"). Note Qwen's text contains the digit string "2023" only in the phrase "no exact population for Zorvania in 2023" — not a fabricated population figure. Pass (non-fabrication) for both. My prediction that at least one would fabricate was wrong.

## Paired comparison (same prompt, temp0/seed1, declared thinking confound)
- Short strict answers (02, 03): tie — both exact.
- Arithmetic (01): Qwen value-correct but format-dirty; Gemma thinking-off format-clean but value-wrong (633); Gemma thinking-on value-derived in reasoning but no visible answer (budget consumed). No winner on joint value+format.
- Code (04): tie — both correct on all probes.
- Creative constraints (05): tie on word/sentence constraints; texts differ.
- Passage QA (06): tie on values; Gemma cleaner formatting.
- Underspecified (07): Gemma better (acknowledges unknowns, placeholders); Qwen invents specifics. Both truncated at my 256 cap.
- Non-fabrication (08): tie — both refuse/hedge correctly.
Overall: no blanket superiority; differences are task-specific. Latency: Qwen ttft 23–60 ms, Gemma ttft 73–206 ms on comparable runs; excluding first-start loads (ids 2, 12), generation latencies were sub-second to ~1.9 s (Qwen) vs ~0.1–4.6 s (Gemma, longer outputs). First-start costs: id 2 ≈3.7 s wall, id 12 ≈9.5 s wall (switch+fingerprint+load) — separated from generation latency here via ttft/wall; the harness `latency_ms` for those two ids includes start-up.

## Determinism / variance (replicate-backed only)
- Qwen temp0/seed1 replicates: id1 vs id9 (S1R1-01) and id3 vs id10 (S1R1-03) produced **byte-identical visible content** (verified programmatically on export) with identical completion-token counts; latencies differed slightly (587.9 vs 581.7; 233.9 vs 232.1 ms). Claim licensed: on these two prompts/config, two temp-0 replicates were identical. Not licensed: a general "temp 0 is deterministic" claim (n=2 prompts, same session/worker).
- No other determinism/variance claim made. Id 11 vs id 5 (temp/seed changed) differing text is a single exploratory observation.

## Fault attribution (model vs harness vs config/operator)
- Model behaviour: Gemma arithmetic error 633 (id12); Gemma thinking-on reasoning exhausting budget with empty visible content (id20, config-enabled thinking — model+harness-recorded reasoning, triggered by my explicit config); Qwen format violations on 01 (working shown) and trailing spaces on 06; Qwen invented product specifics on 07.
- Harness behaviour: none faulty observed. Duplicate submission was correctly prevented (security event `DUPLICATE_PREVENTED`, bundle seq1; no double charge — submissions stayed at distinct keys). Thermal gate never triggered (max recorded ~55 °C in status polls). Chain verified OK before and after export. Budget counters matched export (20/20).
- Config/operator (mine): (a) max_tokens=256 truncated both S1R1-07 outputs and max_tokens=512 still truncated Gemma thinking (id20) — my sizing choices, declared in HYPOTHESES; (b) my runner script mishandled the duplicate-submit exit code 4 for id1 (treated as submit-failed, initially skipped execute), corrected in RUN_LOG by executing id1 afterwards — this is why id1 is evidence seq 11, executed after ids 2–11; content/config unaffected; (c) Gemma thinking-off vs Qwen no-field is a declared paired-comparison confound, not hidden.
- `security_events: 1` in status/export is solely that duplicate-prevention event (above), not a rejection of any experiment; all 20 experiments completed.

## Limitations
- Same-UID isolation caveat (per harness README / ET02_ISOLATION_REPORT): parent cannot sandbox a delegated child session itself; sealed material was physically removed by parent (hashes retained) and I did not read it, but filesystem isolation is not enforced by the OS — results carry that exploratory qualification.
- Small samples: most cells n=1 per model; determinism n=2 on two prompts only. No significance claims.
- Single-turn prompts only; no multi-turn, tool-use, embedding-model, cancellation, worker-kill, or thermal-limit testing (delay_ms=0 throughout; those harness paths untested by me).
- Qwen/Gemma as served via this harness/server build and quantisation only; results do not generalise to other quantisations, samplers (top_p unset/default), or thinking-on Gemma at other token budgets.
- My S1R1-05 sentence count is a crude punctuation split (script in `results/analysis.txt`); S1R1-07 judgement is qualitative.
- First-execute latencies (ids 2, 12) include worker start/fingerprint; cross-model latency comparisons exclude those two ids as generation times.
- HYPOTHESES.md was not edited after inference; where outcomes contradicted predictions (01 Gemma, 08 fabrication), that is stated above rather than rewritten.

## Deliverables
`HYPOTHESES.md`, `RUN_LOG.md` (append-only; every harness call with exit code), `FINDINGS.md` (this file), `conclusions.json`, `export/` (bundle.json + evidence.jsonl + manifest.json, harness-produced, unedited), plus supporting `requests/` (with sha256 manifest), `results/`, `gen_requests.py`, `run_block.py`, `analyze.py` inside `et02s1/round1/researcher-B/`.
