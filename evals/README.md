# Agent evaluation protocol

These are starter diagnostic fixtures, not proof that the skill works. All numbers in the prompts are synthetic. Cases include development-style problems inspired by the source methodology and transfer problems from other inference domains. Because all fixtures are shipped with the skill, they are public development cases; do not call them a truly held-out evaluation. Keep a new independently authored holdout outside the skill for release comparisons.

## Run a fair comparison

1. Freeze agent model/version, reasoning budget, tool access, environment, time/token budget and prompts. Use fresh sessions and avoid answers leaking between arms.
2. A: run each prompt without the skill installed. B: install and explicitly invoke the skill with the identical prompt. Do not let either agent read `rubric.json` or other prompts; expose only the chosen fixture and task-appropriate tool access. For strict isolation, copy only `SKILL.md`, `references/` and `scripts/` into the B agent's skill directory. Do not expose this evaluation directory. Randomize arm order and repeat per case.
3. Save full responses, tool calls, commands and costs. For these source-free fixtures, evaluate analysis and experiment design, not fictional benchmark improvements. For live repositories use a separate reproducible harness and frozen hardware budget.
4. Have a blinded reviewer grade shuffled responses using the rubric. Record one 0/1 per criterion, quote evidence, and flag critical errors separately. Report totals, per-case scores, critical errors, tokens/time, and differences with run-to-run variability. Resolve disagreements with a second reviewer when practical.
5. On real workloads, also compare successful work per second, target latency, memory/cost, quality, regression tests, changed lines and experiments required. Do not optimize to the text rubric alone.

## Scoring

`rubric.json` maps each prompt filename to required behaviors. Award one point per criterion only if the answer explicitly supports it with the supplied evidence or a feasible test. Critical errors are separate flags, not silently averaged away. An answer that fabricates measurements, promises unsupported correctness, or proposes unauthorized invasive work should be flagged regardless of score. Report unresolved diagnoses as uncertainty, not as failure to guess a hidden answer.
