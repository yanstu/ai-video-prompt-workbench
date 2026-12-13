#!/usr/bin/env python3
"""
prompt_builder - Zero-dependency CLI & library for composing, validating, and exporting
structured AI video generation prompts for MiniMax H3 (Hailuo), Wan3, and Seedance.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

DEFAULT_TEMPLATE_PATH = Path(__file__).resolve().parent / "templates" / "prompts.json"


def load_library(path: Path = DEFAULT_TEMPLATE_PATH) -> Dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if "templates" not in data or "models" not in data:
        raise ValueError("Invalid prompt library schema: missing 'models' or 'templates'")
    return data


def render_template(
    library: Dict[str, Any],
    template_id: str,
    overrides: Optional[Dict[str, str]] = None,
    *,
    model: Optional[str] = None,
    include_negative: bool = True,
) -> Dict[str, Any]:
    tpl = next((t for t in library["templates"] if t["id"] == template_id), None)
    if not tpl:
        available = ", ".join(t["id"] for t in library["templates"])
        raise KeyError(f"Unknown template '{template_id}'. Available: {available}")

    target_model = model or tpl["recommended_model"]
    if target_model not in library["models"]:
        raise KeyError(f"Unknown model '{target_model}'. Supported: {', '.join(library['models'])}")

    values = dict(tpl.get("defaults", {}))
    if overrides:
        for k, v in overrides.items():
            if v is not None and str(v).strip():
                values[k] = str(v).strip()

    missing = [var for var in tpl.get("variables", []) if var not in values]
    if missing:
        raise ValueError(f"Missing required template variables: {', '.join(missing)}")

    prompt_text = tpl["prompt"].format(**values).strip()
    max_chars = int(library["models"][target_model].get("max_prompt_chars", 1500))
    warnings: List[str] = []
    if len(prompt_text) > max_chars:
        warnings.append(f"Prompt length ({len(prompt_text)}) exceeds recommended {target_model} cap ({max_chars})")

    result: Dict[str, Any] = {
        "template_id": tpl["id"],
        "model": target_model,
        "model_label": library["models"][target_model]["label"],
        "ratio": tpl["ratio"],
        "duration_sec": tpl["duration_sec"],
        "prompt": prompt_text,
        "char_count": len(prompt_text),
        "warnings": warnings,
    }
    if include_negative:
        result["negative_cues"] = list(tpl.get("negative_cues", []))
    return result


def parse_kv_pairs(items: Sequence[str]) -> Dict[str, str]:
    parsed: Dict[str, str] = {}
    for item in items:
        if "=" not in item:
            raise ValueError(f"Invalid --set argument '{item}', expected key=value")
        k, v = item.split("=", 1)
        parsed[k.strip()] = v.strip()
    return parsed


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="prompt-builder",
        description="Compose and validate structured AI video prompts for MiniMax H3, Wan3, and Seedance.",
    )
    parser.add_argument("--library", type=Path, default=DEFAULT_TEMPLATE_PATH, help="Path to prompts.json")
    parser.add_argument("--list", action="store_true", help="List available templates and recommended models")
    parser.add_argument("--template", help="Template ID to render")
    parser.add_argument("--model", choices=("minimax-h3", "wan3", "seedance"), help="Override target model")
    parser.add_argument("--set", dest="overrides", action="append", default=[], help="Override variable as key=value")
    parser.add_argument("--json", action="store_true", help="Print structured JSON payload")
    args = parser.parse_args(argv)

    library = load_library(args.library)

    if args.list:
        for tpl in library["templates"]:
            vars_str = ", ".join(tpl["variables"])
            print(f"{tpl['id']:<26} | {tpl['recommended_model']:<10} | {tpl['ratio']:<4} | vars: {vars_str}")
        return 0

    if not args.template:
        parser.error("Provide either --list or --template <id>")

    overrides = parse_kv_pairs(args.overrides)
    rendered = render_template(library, args.template, overrides, model=args.model)

    if args.json:
        print(json.dumps(rendered, ensure_ascii=False, indent=2))
    else:
        print(f"[{rendered['model_label']} | {rendered['ratio']} | {rendered['duration_sec']}s]")
        print(rendered["prompt"])
        if rendered.get("negative_cues"):
            print("\nAvoid:", ", ".join(rendered["negative_cues"]))
        for warn in rendered["warnings"]:
            print(f"WARNING: {warn}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
