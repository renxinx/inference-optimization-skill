#!/usr/bin/env python3
"""Descriptive paired benchmark screen. No runtime or hardware assumptions."""
import argparse
import json
import math
import statistics
import sys
from pathlib import Path


def number(x, name):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x):
        raise ValueError(f"{name}: expected a finite number")
    return x


def text(x, name):
    if not isinstance(x, str) or not x.strip():
        raise ValueError(f"{name}: expected nonempty text")
    return x


def obj(x, name):
    if not isinstance(x, dict) or not x:
        raise ValueError(f"{name}: expected nonempty object")
    return x


def summary(values):
    return {"median": statistics.median(values), "min": min(values), "max": max(values)}


def compare(data):
    obj(data, "input")
    text(data["change"], "change")
    bc = obj(data["baseline_context"], "baseline_context")
    cc = obj(data["candidate_context"], "candidate_context")
    if bc != cc:
        return {"status": "inconclusive", "reason": "controlled contexts differ; isolate changes before comparing"}
    p = obj(data["primary"], "primary")
    metric = text(p["metric"], "primary.metric")
    direction = p["direction"]
    if direction not in ("higher", "lower"):
        raise ValueError("primary.direction must be higher or lower")
    threshold = number(p["min_improvement_pct"], "min_improvement_pct")
    if threshold < 0:
        raise ValueError("min_improvement_pct must be nonnegative")
    min_pairs = data.get("min_pairs", 3)
    if type(min_pairs) is not int or min_pairs < 2:
        raise ValueError("min_pairs must be an integer >= 2")
    guards = data["guardrails"]
    if not isinstance(guards, list) or not guards:
        raise ValueError("at least one explicit guardrail is required")
    for i, g in enumerate(guards):
        obj(g, f"guardrails[{i}]")
        text(g["metric"], "guardrail.metric")
        if g["op"] not in ("<=", ">="):
            raise ValueError("guardrail.op must be <= or >=")
        number(g["limit"], "guardrail.limit")
    pairs = data["pairs"]
    if not isinstance(pairs, list):
        raise ValueError("pairs must be an array")
    seen, missing, violations = set(), [], []
    base, cand, effects = [], [], []
    details = []
    for pair in pairs:
        obj(pair, "pair")
        ident = text(pair["id"], "pair.id")
        if ident in seen:
            raise ValueError(f"duplicate pair id: {ident}")
        seen.add(ident)
        b, c = obj(pair["baseline"], "pair.baseline"), obj(pair["candidate"], "pair.candidate")
        for side, vals in (("baseline", b), ("candidate", c)):
            for m in {metric} | {g["metric"] for g in guards}:
                if m not in vals:
                    missing.append(f"{ident}.{side}.{m}")
                else:
                    number(vals[m], f"{ident}.{side}.{m}")
        for g in guards:
            m, op, limit = g["metric"], g["op"], g["limit"]
            if m in c:
                v = c[m]
                if (op == "<=" and v > limit) or (op == ">=" and v < limit):
                    violations.append({"pair": ident, "metric": m, "value": v, "op": op, "limit": limit})
        if metric not in b or metric not in c:
            continue
        if b[metric] <= 0 or c[metric] < 0:
            raise ValueError(f"{ident}: primary baseline must be positive and candidate nonnegative")
        delta = (c[metric] - b[metric]) / b[metric] * 100
        if direction == "lower":
            delta = -delta
        number(delta, f"{ident}.improvement_pct")
        base.append(b[metric]); cand.append(c[metric]); effects.append(delta)
        details.append({"id": ident, "baseline": b[metric], "candidate": c[metric], "improvement_pct": delta})
    result = {"status": "inconclusive", "primary": metric, "unit": p.get("unit", "unspecified"),
              "pair_count": len(effects), "min_pairs": min_pairs, "threshold_pct": threshold,
              "missing_metrics": missing, "guardrail_violations": violations, "pairs": details,
              "note": "Descriptive screen only; verify causal mechanism, quality, lifecycle and uncertainty separately."}
    if effects:
        result.update(baseline=summary(base), candidate=summary(cand), improvement_pct=summary(effects))
    if violations:
        result.update(status="fail", reason="candidate violates at least one absolute guardrail")
    elif missing or len(effects) < min_pairs:
        result.update(reason="missing metrics or insufficient matched runs")
    elif statistics.median(effects) <= 0:
        result.update(status="fail", reason="median paired effect is not an improvement")
    elif min(effects) > 0 and statistics.median(effects) >= threshold:
        result.update(status="pass", reason="descriptive primary and guardrail criteria met")
    else:
        result.update(reason="improvement is inconsistent or below the configured threshold")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        report = compare(data)
    except (OSError, ValueError, TypeError, KeyError, OverflowError) as exc:
        report = {"status": "invalid", "reason": str(exc)}
    print(json.dumps(report, indent=2, allow_nan=False))
    return {"pass": 0, "fail": 1, "inconclusive": 2, "invalid": 3}[report["status"]]


if __name__ == "__main__":
    sys.exit(main())
