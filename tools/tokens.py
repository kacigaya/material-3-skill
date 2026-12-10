import re, sys, pathlib
src = pathlib.Path(sys.argv[1])
lvl = {}
def lc(s): return s[0].lower() + s[1:]
def simp(v):
    v = re.sub(r"\s+", " ", v).strip().rstrip(",")
    v = re.sub(r"androidx\.compose\.[a-z.]+\.", "", v)
    v = re.sub(r"Color\(red = (\d+), green = (\d+), blue = (\d+)\)", lambda m: "#%02X%02X%02X" % tuple(map(int, m.groups())), v)
    v = re.sub(r"(\d+)\.0\.(dp|sp)", r"\1\2", v)
    v = re.sub(r"(\d+(?:\.\d+)?)\.(dp|sp)", r"\1\2", v)
    v = re.sub(r"(\d+)\.0f?\b", r"\1", v)
    v = re.sub(r"(\d\.\d+)f\b", r"\1", v)
    v = re.sub(r"ColorSchemeKeyTokens\.(\w+)", lambda m: lc(m.group(1)), v)
    v = re.sub(r"ShapeKeyTokens\.(\w+)", r"shape.\1", v)
    v = re.sub(r"TypographyKeyTokens\.(\w+)", lambda m: "type." + lc(m.group(1)), v)
    v = re.sub(r"ElevationTokens\.(Level\d)", lambda m: f"{m.group(1)}({lvl.get(m.group(1),'')})", v)
    v = re.sub(r"MotionSchemeKeyTokens\.(\w+)", r"motion.\1", v)
    v = re.sub(r"(Palette|Typeface|TypeScale|Motion|Color(Light|Dark))Tokens\.", "", v)
    v = v.replace("RoundedCornerShape", "Rounded")
    return v
def parse(text):
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"//.*", "", text)
    out, i = [], 0
    for m in re.finditer(r"(?:const |inline )?val (\w+)\s*(?::\s*[\w.<>?]+)?\s*(?:(?:inline )?get\(\)\s*)?=\s*", text):
        start = m.end(); depth = 0; j = start
        while j < len(text):
            c = text[j]
            if c in "([{": depth += 1
            elif c in ")]}":
                if depth == 0: break
                depth -= 1
            elif c == "\n" and depth == 0 and text[start:j].strip(): break
            j += 1
        out.append((m.group(1), simp(text[start:j])))
    return out
for n, v in parse((src / "ElevationTokens.kt").read_text()): lvl[n] = v
for f in sorted(src.glob("*Tokens.kt")):
    name = f.stem[:-6]
    rows = parse(f.read_text())
    if not rows: continue
    print(f"\n### {name}")
    print("; ".join(f"{n} {v}" for n, v in rows))
