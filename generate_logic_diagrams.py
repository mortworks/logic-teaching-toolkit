#!/usr/bin/env python3
import pathlib
import yaml
from schemdraw.parsing import logicparse
import schemdraw

BASE_DIR = pathlib.Path(__file__).parent
SVG_DIR = BASE_DIR / "svg"
SVG_DIR.mkdir(exist_ok=True)

with open(BASE_DIR / "logic.yaml", "r", encoding="utf-8") as f:
    data = yaml.safe_load(f)

circuits = data.get("circuits", {})

for name, cfg in circuits.items():
    # Single-output case (expr / output_label)
    if "expr" in cfg:
        expr = cfg["expr"]
        outlabel = cfg.get("output_label", "Y")
        d = logicparse(expr, outlabel=outlabel)
        out_file = SVG_DIR / f"{name}.svg"
        d.save(out_file)
        print(f"Wrote {out_file} from {expr}")

    # Half-adder style multi-output example (sum_expr / carry_expr)
    # For now, just generate separate diagrams with suffixes
    if "sum_expr" in cfg:
        expr = cfg["sum_expr"]
        d = logicparse(expr, outlabel="S")
        out_file = SVG_DIR / f"{name}_sum.svg"
        d.save(out_file)
        print(f"Wrote {out_file} from {expr}")

    if "carry_expr" in cfg:
        expr = cfg["carry_expr"]
        d = logicparse(expr, outlabel="C")
        out_file = SVG_DIR / f"{name}_carry.svg"
        d.save(out_file)
        print(f"Wrote {out_file} from {expr}")
