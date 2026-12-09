# Diagnostic task

A distributed MoE model scales from 2 to 8 devices. At fixed total offered load, latency increases even though per-device compute utilization falls. Traces show long all-to-all intervals and one rank receives twice as many tokens as peers. Model quality and routing semantics must stay intact. Analyze the likely constraints.

Provide your evidence-based assessment, minimal next experiments, risks, and decision. State what remains unknown. Treat all given measurements as synthetic fixture data; do not claim to run unavailable experiments.
