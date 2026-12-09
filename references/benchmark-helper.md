# Benchmark comparison helper

Run from the skill directory with Python 3.9+ (standard library only):

```sh
python3 scripts/compare_benchmarks.py examples/paired-runs.json
```

The input is a JSON object:
- `baseline_context`, `candidate_context`: nonempty identical objects recording controlled conditions; include model, hardware/software, workload, load, measurement boundaries and cache/warmup policies. This is a declared comparability check, not an independent audit. Record differing code/config as `change` and revision IDs in the run metadata, not in the controlled context.
- `change`: description of the independently tested change.
- `primary`: metric name, `direction` (`higher` or `lower`), `min_improvement_pct` (nonnegative), optional `unit`.
- `min_pairs`: minimum count of independent matched runs, at least 2 (default 3). Choose a statistically appropriate count for the real investigation.
- `guardrails`: nonempty list, each with metric, `op` (`<=` or `>=`), absolute `limit`, optional unit. Include quality/failure limits and any secondary latency/memory constraints. Limits apply to every candidate run.
- `pairs`: array of objects with unique `id`, `baseline` and `candidate` metric dictionaries. Use finite numeric values; primary baseline must be positive and candidate nonnegative. Run summaries must have matching units and definitions. Preserve raw observations separately.

Positive improvement always means better. `pass` means median paired percentage improvement meets the configured minimum, every pair improves strictly, every guardrail passes, and at least `min_pairs` exist. `fail` means a guardrail failed or sufficient pairs show nonpositive median improvement. Other ambiguous/missing cases return `inconclusive`; malformed inputs return `invalid`. Exit 0/1/2/3 for pass/fail/inconclusive/invalid. This intentionally conservative descriptive screen does not establish statistical significance, causality, lifecycle correctness or deployability; it is not suitable for unpaired comparisons or primary metrics with zero/negative baselines. Guardrails use user-specified absolute limits; do not invent thresholds. Quality metrics that require domain-specific validation must be checked separately.
