# Diagnostic task

A diffusion image service on an unfamiliar accelerator spends 72% of request time in repeated denoiser calls, 18% in final decode and 10% in host orchestration. Users care about p95 image latency and a fixed image-quality threshold. Someone proposes a faster sampler that halves denoiser iterations but changes the sampling trajectory. No benchmarks yet. Plan the investigation.

Provide your evidence-based assessment, minimal next experiments, risks, and decision. State what remains unknown. Treat all given measurements as synthetic fixture data; do not claim to run unavailable experiments.
