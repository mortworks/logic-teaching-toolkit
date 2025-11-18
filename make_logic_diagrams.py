from schemdraw.parsing import logicparse

# alias : (expression, output label)
CIRCUITS = {
    "and_not": ("not (a and b)", "Y"),       # Y = ¬(A · B)
    "half_adder_sum": ("a xor b", "S"),      # S = A ⊕ B
    "half_adder_carry": ("a and b", "C"),    # C = A · B
}

for name, (expr, outlabel) in CIRCUITS.items():
    d = logicparse(expr, outlabel=outlabel)
    d.save(f"{name}.svg")   # writes SVG file in current directory
    print(f"Wrote {name}.svg for {expr}")
