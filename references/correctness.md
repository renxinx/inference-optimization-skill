# Correctness and lifecycle gates

Select relevant gates before running the experiment. A faster incorrect or incomplete result is not a successful optimization.

| Change | Invariants to test |
|---|---|
| Caching | Keys include all output-affecting inputs/config/model/version; invalidation, eviction, collisions and memory limits; concurrent misses, failures and retry; exact vs approximate reuse explicitly justified. |
| Batching | Single vs batched semantics; padding/masks; request ordering/identity; small/large batches, variable lengths, mixed input groups; numerical drift amplified by argmax, quantization or downstream discrete decisions. |
| Asynchronous/overlap | Happens-before relation, event completion, buffer ownership, no overwrite while consumed, cancellation, late results, backpressure and final drain. |
| Static/captured execution | Stable addresses/shapes, state reset and masking of inactive slots, dynamic fallback, RNG behavior and graph memory overhead. |
| Precision/model/algorithm | Output quality metrics appropriate to modality, representative and edge cases, deterministic equivalence only when required, calibrated tolerances or distributional equivalence. |
| Incremental/speculative | Validity of reused prefixes, exact or approximate verification contract, mismatch/recovery, boundary context, final result integrity, abandoned speculative work. |
| Distributed/resource isolation | Correct placement, rank synchronization, failure/retry, load balance, no deadlocks, bounded queues, recovery, resource reclamation and tenant isolation. |
| Shared abstraction | Same state and lifecycle semantics across backends; model-specific hooks; new architecture onboarding, regression benchmarks and behavior tests. |

Run existing unit/integration tests plus focused tests for changed invariants. Check cancellation before/during/after work, failure cleanup, empty/long inputs, mixed concurrency, and repeat requests where applicable. For serving changes, distinguish healthy completions from partial outputs, and ensure memory returns to the intended baseline. Quality thresholds must reflect the user's acceptance criteria; when absent, propose them, do not assume silent tolerance.

Record which tests actually ran, which passed, which are missing, and whether deployment or rollback is warranted. A microbenchmark or helper pass cannot substitute for semantic and end-to-end checks.
