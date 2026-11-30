"""Check responsive rules so multi-column project blocks do not lose dividers before stacking."""
import re
from pathlib import Path

css = (Path(__file__).resolve().parents[2] / "style.css").read_text(encoding="utf-8")


def media_block(max_px: int) -> str:
    m = re.search(rf"@media\s*\(\s*max-width:\s*{max_px}px\s*\)\s*\{{", css)
    assert m, f"Missing @media (max-width: {max_px}px) block"
    depth, i = 1, m.end()
    while i < len(css) and depth > 0:
        if css[i] == "{":
            depth += 1
        elif css[i] == "}":
            depth -= 1
        i += 1
    return css[m.end() : i - 1]


m740 = media_block(740)
if re.search(r"\.project-pair\s+article[^{]*\{[^}]*border:\s*0", m740):
    assert re.search(
        r"\.project-pair\s*\{[^}]*grid-template-columns:\s*1fr", m740
    ), ".project-pair removes column border at 740px without stacking to 1fr"

print("Responsive breakpoint invariants hold.")
