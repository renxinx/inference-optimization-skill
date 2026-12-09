# Diagnostic playbook

Choose a branch based on evidence; symptoms are not diagnoses. Use existing instrumentation first. Examples of tools are optional and platform dependent: host process and cgroup metrics, Linux perf/PSI, framework profilers, accelerator profilers (Nsight, rocprof, Instruments, device vendor equivalents), application traces and allocator statistics. Discover installed versions and capabilities; do not assume privileged access.

| Suspected mechanism | Signals to inspect | Discriminating test / caveat |
|---|---|---|
| Compute limit | Long active kernels, achieved arithmetic throughput, shape/occupancy | Compare measured rates with relevant peak; vary work or compute clock in an authorized isolated environment. Clocks can affect other resources. |
| Bandwidth / locality | Memory transaction rate, cache misses, bytes per useful unit | Compare achieved traffic to sustainable bandwidth; vary precision or reuse/batch shape while accounting for kernel changes. |
| Capacity / OOM | Failure stack, requested bytes, live/reserved memory by stage/rank | Reproduce at startup vs runtime, vary admission/context or memory partition; inspect fragmentation, competing allocations and temporary peaks. |
| Launch/synchronization | Short kernels separated by host gaps, blocking copies or scalar reads | Trace host/device timeline, count launches and fences; compare captured/compiled path only if compatible. |
| Host bottleneck | CPU-ms/unit, runnable delay, quotas, topology, preprocessing/scheduling time | Vary CPU allowance, affinity, or competing load independently; distinguish queueing from increased work per unit. Low PSI alone cannot prove SMT contention. |
| Inter-device/network | Bytes and messages, collectives, transfer overlap, rank skew | Compare placement/topology under otherwise matched conditions; measure serialization, stalls and slowest rank. |
| Scheduling / admission | Actual batch sizes, queue delay, admission/retraction, padding, request mix | Sweep offered load/concurrency, batching window, token budgets or routing one at a time; distinguish scheduler batch, compatible groups and actual device batch. |
| Cache / redundant work | Hit/miss and eviction rates, recomputation, key cardinality, memory use | Compare cold and warm conditions separately; keep capacity constant when testing policy; verify equivalent cached outputs. |
| Scaling / interference | Per-stage timing and queues, co-located workload, throughput plateau | Compare isolated and mixed workloads, one worker vs many, matched global/per-worker load; record costs from communication or shared-resource contention. |
| Algorithm / dependency | Work grows with sequence/output size, long serial chains, redundant stages | Sweep lengths and compare slopes; determine whether incremental work, better algorithm or speculation can alter the dependency structure. |
| Quality / failures disguised as speed | Output length drift, timeouts, rejected samples, retries, truncation | Compare success counts and output distributions; validate representative and adversarial samples. |

## Regression investigation

Reproduce known-good/current using matched model, input, load, cache state, hardware topology and software stack. Compare configuration and dependency changes as well as code. Use a controlled bisect when practical; investigate environment drift if identical revisions differ. Avoid expensive bisects until the benchmark is repeatable.

## Example hypothesis structure

Observation: accelerator timeline has idle gaps and throughput falls when host load rises.
Hypotheses: dispatch overhead, host queueing, execution slowdown on shared cores, or insufficient arrivals.
Discriminating evidence: stage traces, CPU-ms/unit, runnable pressure, workload arrival rate, controlled affinity/quota comparison. A rise in CPU-ms with little runnable pressure suggests slower execution rather than waiting; confirm via placement/counters. If none is available, leave the cause unverified.

A measured difference can falsify one hypothesis without proving all alternatives. Log negative results; update rather than defend the original theory.
