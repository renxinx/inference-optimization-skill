# Inference Optimization Skill

A portable agent skill for diagnosing and improving inference performance. It guides coding agents through workload modeling, bottleneck investigation, controlled experiments, targeted changes, and end-to-end validation. It is not tied to a model family, runtime, accelerator, or deployment topology.

Version 0.1.0 · Experimental · No GPU required to install or use analysis mode.

## Install

Copy the **entire `inference-optimization` directory**, including references and scripts, into the skills directory for your agent. From the parent directory of this project:

```sh
# Codex: personal skill
mkdir -p ~/.agents/skills
cp -R inference-optimization ~/.agents/skills/

# Claude Code: personal skill (alternative)
mkdir -p ~/.claude/skills
cp -R inference-optimization ~/.claude/skills/
```

If a folder of that name already exists, review/back up the old version before replacing it. Repository-scoped installs can use `.agents/skills/` or `.claude/skills/` respectively. Open a fresh agent session if the skill is not discovered. The portable format follows the [Agent Skills specification](https://agentskills.io/specification). See [Codex skill documentation](https://developers.openai.com/codex/skills) and [Claude Code skill documentation](https://code.claude.com/docs/en/skills) for client-specific discovery and invocation.

## Use

Open your target inference repository in a coding agent. Invoke `$inference-optimization` in Codex or `/inference-optimization` in Claude Code, followed by your task. Natural-language requests can also activate the skill when the client discovers it.

Example requests:

- **Analysis:** Investigate why this model might have high first-output latency. Read the code, map dependencies, estimate costs, and design experiments. Do not change code or rent hardware.
- **Investigation:** Diagnose the throughput plateau at concurrency 16. Use the existing benchmark and available profiler; do not modify the serving implementation yet.
- **Optimization:** Reduce p99 latency at fixed offered load while preserving the existing quality and error-rate gates. Establish a baseline, implement and validate a minimal change on the authorized test machine.
- **Review:** Review this optimization PR. Challenge its causal explanation and benchmark controls; identify correctness risks and the minimum extra tests needed.

The skill will select a suitable mode, make assumptions explicit, and distinguish measured results from hypotheses. If no hardware is available, it can still reason about source code, existing logs, and experimental design. It does not grant tool access or allocate hardware.

## Included utilities

Python 3.9+; no third-party dependencies. From the skill directory:

```sh
python3 scripts/compare_benchmarks.py examples/paired-runs.json
python3 -m unittest discover -s tests -v
```

The example input is **synthetic**, not an inference benchmark. The script checks declared comparability, summarizes paired effects, and applies explicit guardrails. A pass is a descriptive screen, not a statistically proven optimization. See [input format](references/benchmark-helper.md). Preserve raw data and validate real system behavior separately.

## Project layout

```text
inference-optimization/
├── SKILL.md               # Agent workflow and non-negotiable rules
├── references/            # Read selectively during investigations
├── scripts/               # Paired benchmark comparison
├── examples/              # Synthetic example input
├── tests/                 # Utility unit tests
├── evals/                 # Diagnostic cases and grading protocol
└── SOURCES.md             # Methodology provenance
```

## Evaluate the skill

Use the [evaluation protocol](evals/README.md) to compare the same agent with and without the skill. The prompts are synthetic diagnostic scenarios, not reproduced historical results. Do not expose grading criteria to the agent during the run. Test on independent unseen repositories and real measurements before claiming generalization. No agent comparison or GPU benchmark has been run for this release.

## Design philosophy

Understand the workload, locate the limiting mechanism, design a discriminating experiment, and validate the actual objective. Prefer causal evidence over a fashionable technique. Retain negative findings as part of the engineering record.

The inspiration is a set of SGLang Omni engineering articles, but the skill uses transferable principles, not hard-coded answers from those posts. See [source mapping](SOURCES.md). No original article text or code is bundled. Choose a distribution license before public release.
