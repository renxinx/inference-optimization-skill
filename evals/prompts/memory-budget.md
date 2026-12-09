# Diagnostic task

A multi-stage inference server moved from a 140 GiB device to an 80 GiB device. After runtime initialization 76 GiB is free. The primary model reserves 60 GiB; its static pool is set to 0.75 of the initial free memory. Startup fails before the cache is allocated. A colleague suggests lowering the fraction. Increasing it to 0.85 enables startup, but some image inputs then fail in the encoder. No code or hardware access. Diagnose and design the next experiment.

Provide your evidence-based assessment, minimal next experiments, risks, and decision. State what remains unknown. Treat all given measurements as synthetic fixture data; do not claim to run unavailable experiments.
