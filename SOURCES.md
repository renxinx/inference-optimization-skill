# Methodology provenance

The following articles inspired the workflow; the skill's instructions are an independent synthesis. These sources document particular systems and workloads, not universal performance guarantees. The synthetic evaluation fixtures are independently written. This is not an official SGLang skill.

| Source | Transferable design lesson |
|---|---|
| [Omni model inference](https://github.com/zhaochenyang20/Awesome-ML-SYS-Tutorial/blob/main/transformers/omni/readme-en.md) | Derive allocation and scheduling from execution dependencies and state lifetimes. |
| [SGLang memory budgeting](https://github.com/zhaochenyang20/Awesome-ML-SYS-Tutorial/blob/main/sglang/kvcache-code-walk-through/mem-fraction-static-en.md) | Separate memory failure mechanisms before tuning knobs. |
| [Multi-stage framework architecture](https://github.com/zhaochenyang20/Awesome-ML-SYS-Tutorial/blob/main/sglang/sglang-omni/why-sglang-omni-en.md) | Make scheduling, communication and resource boundaries reflect workload dependencies. |
| [TTS optimization](https://github.com/zhaochenyang20/Awesome-ML-SYS-Tutorial/blob/main/sglang/sglang-omni/tts-optimization.md) | Profile stage costs, remove repeated work, and test numerical and scheduling effects of optimizations. |
| [TTS framework refactor](https://github.com/zhaochenyang20/Awesome-ML-SYS-Tutorial/blob/main/sglang/sglang-omni/tts-refactor.md) | Abstract stable lifecycle contracts, not unproven common performance assumptions. |
| [CPU resource contention](https://github.com/zhaochenyang20/Awesome-ML-SYS-Tutorial/blob/main/sglang/sglang-omni/cpu-first-class-citizen.md) | Perturb resources independently and distinguish queueing from execution slowdown. |
| [Batching trade-offs](https://github.com/zhaochenyang20/Awesome-ML-SYS-Tutorial/blob/main/sglang/sglang-omni/batch-en.md) | Measure realized batches, closed-loop effects, variability, and global outcomes. |
| [Voxt dictation](https://github.com/zhaochenyang20/Awesome-ML-SYS-Tutorial/blob/main/sglang/sglang-omni/voxt-dictation.md) | Improve the critical path and scaling law by reusing and moving work earlier, while testing quality. |
