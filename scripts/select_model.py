#!/usr/bin/env python3
"""Offline, advisory model selection from an explicitly approved local catalog."""
import argparse
import json
import math
from pathlib import Path


MAX_CATALOG_BYTES = 1_000_000
MIN_TIER = {"routine": 1, "standard": 2, "critical": 3}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate catalog JSON key")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("Non-finite catalog JSON constant")


def load_catalog(path):
    with path.open("rb") as stream:
        raw = stream.read(MAX_CATALOG_BYTES + 1)
    if len(raw) > MAX_CATALOG_BYTES:
        raise ValueError("Catalog exceeds size limit")
    return json.loads(raw, object_pairs_hook=unique_object, parse_constant=reject_constant)


def number(value, name, minimum=0, maximum=math.inf):
    if type(value) not in (int, float) or not math.isfinite(value) or not minimum <= value <= maximum:
        raise ValueError(f"Invalid {name}")
    return value


def select(catalog, task, risk, input_tokens, output_tokens, budget, quality=0.9, manual=None):
    """Recommend a candidate; never invoke a provider or authorize spend."""
    if not isinstance(risk, str) or risk not in MIN_TIER or not isinstance(task, str) or not task.strip():
        raise ValueError("Invalid task or risk")
    if manual is not None and (not isinstance(manual, str) or not manual.strip()):
        raise ValueError("Invalid manual model ID")
    for count in (input_tokens, output_tokens):
        if type(count) is not int or count <= 0:
            raise ValueError("Token estimates must be positive integers")
    number(budget, "budget")
    number(quality, "minimum success rate", 0.01, 1)
    if not isinstance(catalog, list):
        raise ValueError("Catalog must be a list")
    eligible, excluded, seen = [], [], set()
    for model in catalog:
        if not isinstance(model, dict):
            raise ValueError("Invalid catalog entry")
        name = model.get("id")
        if not isinstance(name, str) or not name or name in seen:
            raise ValueError("Model IDs must be unique nonempty strings")
        seen.add(name)
        if manual is not None and name != manual:
            continue
        reasons = []
        if model.get("available") is not True or model.get("approved") is not True:
            reasons.append("not available or approved for this workload")
        if model.get("tier") not in (1, 2, 3) or type(model.get("tier")) is not int or model["tier"] < MIN_TIER[risk]:
            reasons.append("insufficient capability tier")
        try:
            context = number(model.get("context_tokens"), "context limit", 1)
            output_limit = number(model.get("max_output_tokens"), "output limit", 1)
            if context < input_tokens + output_tokens or output_limit < output_tokens:
                reasons.append("insufficient token capacity")
            rate_in = number(model.get("input_usd_per_million"), "input price")
            rate_out = number(model.get("output_usd_per_million"), "output price")
            cost = (input_tokens / 1_000_000) * rate_in + (output_tokens / 1_000_000) * rate_out
            if not math.isfinite(cost) or cost > budget:
                reasons.append("estimated attempt exceeds remaining budget")
            rates = model.get("success_rates", {})
            if not isinstance(rates, dict):
                raise ValueError("Invalid success rates")
            success = number(rates.get(task), "measured task success rate", 0.01, 1)
            if success < quality:
                reasons.append("below minimum measured quality")
            per_success = cost / success
            if not math.isfinite(per_success):
                reasons.append("estimated cost per success is not finite")
        except (ValueError, OverflowError) as exc:
            reasons.append(str(exc))
        if reasons:
            excluded.append({"id": name, "reasons": reasons})
        else:
            eligible.append({"id": name, "estimated_attempt_usd": cost,
                             "measured_success_rate": success,
                             "estimated_usd_per_success": per_success})
    eligible.sort(key=lambda x: (x["estimated_usd_per_success"], -x["measured_success_rate"], x["id"]))
    return {"recommendation": eligible[0] if eligible else None,
            "eligible": eligible, "excluded": excluded,
            "mode": "manual" if manual is not None else "auto",
            "advisory_only": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog", type=Path)
    parser.add_argument("--task", required=True)
    parser.add_argument("--risk", choices=MIN_TIER, required=True)
    parser.add_argument("--input-tokens", type=int, required=True)
    parser.add_argument("--output-tokens", type=int, required=True)
    parser.add_argument("--budget", type=float, required=True, help="Remaining USD for one attempt")
    parser.add_argument("--quality", type=float, default=0.9)
    parser.add_argument("--model", help="Manual model ID; eligibility checks still apply")
    args = parser.parse_args()
    try:
        result = select(load_catalog(args.catalog), args.task,
                        args.risk, args.input_tokens, args.output_tokens, args.budget,
                        args.quality, args.model)
    except (OSError, ValueError, OverflowError, RecursionError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0 if result["recommendation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
