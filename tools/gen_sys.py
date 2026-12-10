import re, sys, pathlib, subprocess
src = pathlib.Path(sys.argv[1])
txt = subprocess.run([sys.executable, "-I", str(pathlib.Path(__file__).parent / "tokens.py"), str(src)], capture_output=True, text=True, check=True).stdout
S = {}
for block in txt.strip().split("\n### "):
    name, _, body = block.lstrip("# ").partition("\n")
    S[name.strip()] = dict(kv.strip().split(" ", 1) for kv in body.split("; ") if " " in kv.strip())
P = S["Palette"]
def hexof(v): return P.get(v, v)
o = []
w = {"WeightRegular": "400", "WeightMedium": "500", "WeightBold": "700"}
o.append("## Type scale (`md.sys.typescale.*`, `MaterialTheme.typography.*`)\n")
o.append("Brand and Plain typefaces are both `FontFamily.SansSerif` (Roboto on Android) in Compose; on the web the spec uses Roboto / Roboto Flex. Emphasized styles keep size, line height and tracking of the baseline style unless the Emphasized column says otherwise.\n")
o.append("| Style | Face | Size/Line (sp) | Tracking (sp) | Weight | Emphasized weight |\n|---|---|---|---|---|---|")
T = S["TypeScale"]
for g in ["Display","Headline","Title","Body","Label"]:
    for s in ["Large","Medium","Small"]:
        k = g+s
        e = k+"Emphasized"
        diff = []
        for prop in ["Size","LineHeight","Tracking"]:
            if T[e+prop] != T[k+prop]: diff.append(f"{prop} {T[e+prop]}")
        o.append(f"| {g.lower()}{s} | {T[k+'Font']} | {T[k+'Size'].replace('sp','')}/{T[k+'LineHeight'].replace('sp','')} | {T[k+'Tracking'].replace('sp','')} | {w[T[k+'Weight']]} | {w[T[e+'Weight']]}{' ('+', '.join(diff)+')' if diff else ''} |")
o.append("\n## Color scheme: baseline roles to tones (`ColorLightTokens` / `ColorDarkTokens`)\n")
o.append("Tone values come from the baseline palette below (seed #6750A4). The same role-to-tone mapping is what dynamic and custom schemes use (standard contrast).\n")
o.append("| Role | Light tone | Light hex | Dark tone | Dark hex |\n|---|---|---|---|---|")
L, D = S["ColorLight"], S["ColorDark"]
for r in sorted(L):
    lv, dv = L[r], D.get(r, "")
    o.append(f"| {r[0].lower()+r[1:]} | {lv} | {hexof(lv)} | {dv} | {hexof(dv)} |")
o.append("\n## Baseline tonal palettes (`PaletteTokens`)\n")
pal = {}
for k, v in P.items():
    m = re.match(r"([A-Za-z]+?)(\d+)$", k)
    if m: pal.setdefault(m.group(1), []).append((int(m.group(2)), v))
for n, tones in pal.items():
    o.append(f"- **{n}**: " + ", ".join(f"{t} {v}" for t, v in sorted(tones)))
o.append("\n## Shape scale (`md.sys.shape.corner.*`, `MaterialTheme.shapes.*`)\n")
sh = S["Shape"]
o.append("; ".join(f"{k.replace('Corner','')} {v}" for k, v in sh.items() if not k.startswith("CornerValue")))
o.append("\n## Elevation (`md.sys.elevation.level*`)\n")
o.append("; ".join(f"{k} {v}" for k, v in S["Elevation"].items()))
o.append("\n## State layer opacity (`md.sys.state.*`)\n")
o.append("; ".join(f"{k} {v}" for k, v in S["State"].items()) + ". Disabled content uses 0.38 opacity, disabled containers 0.12 (component tokens `Disabled*Opacity`).")
o.append("\n## Motion: springs (`md.sys.motion.spring.*`, `MaterialTheme.motionScheme.*Spec()`)\n")
o.append("| Spec | Expressive damping / stiffness | Standard damping / stiffness |\n|---|---|---|")
E, St = S["ExpressiveMotion"], S["StandardMotion"]
for sp in ["Fast","Default","Slow"]:
    for kind in ["Spatial","Effects"]:
        b = f"Spring{sp}{kind}"
        o.append(f"| {sp.lower()}{kind}Spec | {E[b+'Damping']} / {E[b+'Stiffness']} | {St[b+'Damping']} / {St[b+'Stiffness']} |")
o.append("\n## Motion: legacy easing and duration (`md.sys.motion.easing.*`, `md.sys.motion.duration.*`)\n")
M = S["Motion"]
o.append("Durations (ms): " + "; ".join(f"{k.replace('Duration','')} {v}" for k, v in M.items() if k.startswith("Duration")))
o.append("\nEasing (cubic-bezier): " + "; ".join(f"{k.replace('Easing','').replace('CubicBezier','')} {v.replace('CubicBezierEasing','')}" for k, v in M.items() if k.startswith("Easing")))
print("\n".join(o))
