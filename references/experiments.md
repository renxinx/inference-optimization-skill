# Experimental methodology

## Minimal experiment record

Record baseline/candidate commits and configs, model/version/precision, input identifiers and length distributions, output limits, seed where meaningful, hardware topology and software versions, resource limits, background load, concurrency or offered rate, arrival process, cache state, warmup, repetitions, timing method, and success/failure definitions. Preserve per-run and per-request data where available. Mark generated/synthetic data as such.

- Use the same input mix and timing boundaries in each arm. In fixed offered-load tests, preserve arrival distribution; measure queue growth and errors. In closed-loop tests, preserve concurrency and report how completion changes subsequent arrivals. Do not compare the two as if equivalent.
- Distinguish cold start, warm steady state, drain and cache-hit/miss regimes. Exclude warmup by a predefined rule and report it separately if it matters to the user.
- Establish repeatability before investigating small changes. Repeat independent runs; alternate AB/BA or randomize order to reduce drift. Record exclusions and contamination criteria before seeing favorable results. Use matched run pairs or other appropriate designs; do not silently discard inconvenient data.
- Isolate one factor where practical. For interacting mechanisms, use explicit ablations or a small factorial design. Changing batch policy and cache capacity together does not identify the cause of a gain.
- Report central tendency, tails, sample counts and run-to-run variation. Do not pool per-run p99s and call their average the global p99. If statistical inference is needed, select a method appropriate to correlated samples, run-level repetitions and uncertainty; descriptive range is not a confidence interval.
- Measure useful throughput (successful valid work per elapsed time), quality, resource peaks, and user-visible latency alongside local performance. Include errors, timeouts, dropped outputs and cost shifts. Use paired quality samples, fixed decoding settings or suitable distributional checks, depending on the model.
- Use representative workload sweeps: input/output length, batch/concurrency, arrival bursts, cache hit rate, reference/input composition, topology, resource contention. Avoid declaring a universal optimum from a single cell.
- Verify the mechanism: profile the specific cost predicted to change, then re-profile end-to-end. The bottleneck can migrate. If the gain is smaller than noise or the mechanism remains uncertain, label it inconclusive.

## Resource-limited work

Without hardware, use source tracing, asymptotic or byte accounting, available logs and inexpensive local tests. Give exact next experiments adapted to the repository; distinguish estimates from measured results. Do not fabricate commands for unavailable interfaces. Before launching paid GPU work, provide a budget and obtain authorization when required.
