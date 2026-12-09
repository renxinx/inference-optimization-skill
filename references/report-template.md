# Optimization report template

Use a proportionate version for the task.

- Objective and mode: target workload, primary metric, constraints, authorization, scope.
- Execution map: critical path, resource ledger, relevant code/config pointers.
- Baseline: commit, environment, inputs/load, timing boundaries, repeatability, artifact paths. Label estimates separately.
- Observation: measured or directly inspected evidence; unknowns.
- Hypotheses: ranked competing causes, predictions, discriminating tests, contrary evidence.
- Candidate: mechanism, expected direction/bound, changed files/flags, risk, fallback.
- Experiment: control variables, pair/order, repeats, guardrails, quality and lifecycle tests.
- Results: baseline and candidate values, delta, variation, success/failure counts, profiling evidence, tests run and not run.
- Decision: accept / reject / inconclusive; scope of applicability, evidence gaps, rollback/retention, next bottleneck or experiment.

For review mode, identify unsupported claims and request only the evidence required to resolve them. For analysis mode, keep hypotheses and suggested experiments separate from verified conclusions.
