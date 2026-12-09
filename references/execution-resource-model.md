# Execution and resource modeling

Build the smallest model of execution that explains the symptoms. Start at the user's observable boundary, then trace the relevant stage in code and runtime. Record assumptions and provenance, including where estimates differ from measured data.

## Map stages and dependencies

| Stage | Unit/frequency | Inputs/outputs & shapes | Placement | State lifetime | Dependencies | Measured cost |
|---|---|---|---|---|---|---|
| Example stage | per request / iteration / batch | shape, dtype, bytes | host/device/network | shared/per request/temporary | predecessor/feedback/barrier | time, bytes, count |

Identify recurring loops, nested loops, causal dependencies, independent branches, queues, fan-in and fan-out. A fixed inner loop can have different allocation and scheduling needs from a growing outer loop. Different stages can have entirely different resource limits. Check for data-dependent output length, padding, sparse work, and dynamic shapes. For interactive/streaming requests, map when partial inputs arrive, outputs become useful, and finalization occurs.

## Cost models (bounds, not predictions)

- Arithmetic intensity = operations / bytes transferred at the relevant memory level. With consistent precision, operation conventions, and units, a roofline upper bound is min(peak operations/s, intensity × achievable bandwidth). A lower bound on kernel time is max(operations / peak compute rate, bytes / peak bandwidth); overhead, dependencies and inefficiency add time. Cache residency, occupancy, tensor shapes and achieved rates matter.
- Memory ledger per device/rank: weights + persistent state/cache + peak concurrent activations + runtime/graph/allocator reserves + communication buffers + external allocations. Distinguish allocated, reserved, and physically available memory; include peak overlap rather than blindly summing independent maxima. Estimate variable bytes per request/token/frame and worst-case admission capacity. Verify actual allocator and scheduler semantics.
- For a conventional Transformer with uniform layers, approximate unsharded KV bytes = 2 × layers × KV heads × head dimension × stored tokens × bytes/element. Account for tensor parallel layout, replicated heads, block rounding, sharing, compression, and nonstandard attention before applying this estimate. Other models may not use KV at all.
- Host budget = core-time per successful unit × useful throughput, plus background/control work. Distinguish CPU-ms from elapsed wall-ms and average cores from available physical cores. Frequency, affinity, quotas, topology, cache and simultaneous multithreading affect actual capacity.
- Transfer estimate = startup latency + bytes / achieved bandwidth, summed only for serialized transfers. Include message count, collective topology, packing, synchronization and serialization. Overlap is bounded by dependencies and resource contention.
- For stationary stable queues, Little's law L = λW relates average in-flight work, throughput, and time in system; use matching population/boundaries. It does not predict tail latency or prove saturation. In fixed-concurrency closed-loop tests, completion changes subsequent arrival timing.
- Critical path: longest causally dependent chain of work and waits under the actual schedule. Inspect traces; overlapping work may still compete for shared resources. Moving work outside a user-visible boundary may improve perceived latency without reducing total compute or cost.
- Amdahl bound: if a fraction f of serial elapsed time is improved s-fold, ideal speedup is 1/((1-f)+f/s). Re-evaluate if scheduling or workload changes. Do not apply to overlapping stages without a valid critical-path fraction.

## Questions to guide decisions

Is the expensive operation on the objective's critical path? Is the system limited by capacity, rate, dependency, or coordination? How much of the work is avoidable or reusable? How does cost scale with input length, output length, batch size, and number of workers? Which resource becomes limiting if the current bottleneck is removed?
