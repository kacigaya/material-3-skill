import argparse
import datetime
import html
import json
import pathlib
import re
import sys
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (compatible; material-watch)"}
MAVEN = "https://dl.google.com/android/maven2"
ARTIFACTS = {
    "material3": "androidx/compose/material3/material3",
    "material3-adaptive": "androidx/compose/material3/adaptive/adaptive",
    "material3-adaptive-navigation-suite": "androidx/compose/material3/material3-adaptive-navigation-suite",
}
RELEASE_NOTES = "https://developer.android.com/jetpack/androidx/releases/compose-material3"
SITEMAP = "https://m3.material.io/sitemap.xml"
SITE = "https://kacigaya.github.io/material-3-skill/"
REPO = "https://github.com/kacigaya/material-3-skill"
SECTIONS = ("components", "foundations", "styles", "develop", "get-started")
SECTION_ICONS = {"components": "widgets", "styles": "palette", "foundations": "foundation", "develop": "data_object"}
VISIBLE_ITEMS = 4
VISIBLE_PAGES = 8
COOKIE = ("M43.16 6.21Q50 0 56.84 6.21Q63.68 12.41 72.91 12.06Q82.14 11.7 83.39 20.85Q84.64 30 91.94 35.66"
          "Q99.24 41.32 94.32 49.13Q89.39 56.95 91.35 65.97Q93.3 75 84.51 77.82Q75.71 80.64 71.41 88.81"
          "Q67.1 96.98 58.55 93.49Q50 90 41.45 93.49Q32.9 96.98 28.59 88.81Q24.29 80.64 15.49 77.82"
          "Q6.7 75 8.65 65.97Q10.61 56.95 5.68 49.13Q0.76 41.32 8.06 35.66Q15.36 30 16.61 20.85"
          "Q17.86 11.7 27.09 12.06Q36.32 12.41 43.16 6.21Z")


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def is_stable(v):
    return re.fullmatch(r"\d+(\.\d+)*", v) is not None


def version_key(v):
    m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)(?:-(alpha|beta|rc)(\d+))?", v)
    if not m:
        return (0, 0, 0, 0, 0)
    stage = {"alpha": 1, "beta": 2, "rc": 3, None: 4}[m.group(4)]
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)), stage, int(m.group(5) or 0))


def maven_versions(metadata_xml):
    versions = sorted(set(re.findall(r"<version>([^<]+)</version>", metadata_xml)), key=version_key)
    stable = [v for v in versions if is_stable(v)]
    return (stable[-1] if stable else None), (versions[-1] if versions else None)


def to_markdown(fragment):
    s = re.sub(r"<(script|style)\b.*?</\1>", "", fragment, flags=re.S)
    s = re.sub(r"<h4[^>]*>(.*?)</h4>", r"\n#### \1\n", s, flags=re.S)
    s = re.sub(r"<p>\s*<strong>(.*?)</strong>\s*</p>", r"\n#### \1\n", s, flags=re.S)
    s = re.sub(r"<li[^>]*>", "\n- ", s)
    s = re.sub(r"<code[^>]*>(.*?)</code>", r"`\1`", s, flags=re.S)
    s = re.sub(r"</p>|<br\s*/?>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in s.splitlines()]
    out, prev_blank = [], True
    for l in lines:
        if not l:
            if not prev_blank and not (out and out[-1].startswith("- ")):
                out.append("")
            prev_blank = True
            continue
        if l.startswith("#") and out and out[-1] != "":
            out.append("")
        if out and not l.startswith(("- ", "#")) and out[-1].startswith("- "):
            out[-1] += " " + l
        else:
            out.append(l)
        prev_blank = False
    return "\n".join(out).strip()


def split_sections(md):
    sections, current = [], None
    for line in md.splitlines():
        if line.startswith("#### "):
            current = (line[5:].strip(), [])
            sections.append(current)
        elif current is not None and line.strip():
            current[1].append(line[2:] if line.startswith("- ") else line)
    return [s for s in sections if s[1]]


def release_entries(page):
    heads = list(re.finditer(r'<h3 id="(\d[\w.-]*)"[^>]*>.*?</h3>', page, re.S))
    entries = []
    for i, h in enumerate(heads):
        body = page[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(page)]
        head = re.sub(r"<[^>]+>", " ", body[:1500])
        if not re.search(r"androidx\.compose\.material3:material3(-\*)?:", head):
            continue
        date = re.search(r"([A-Z][a-z]+\.? \d{1,2},? \d{4})", head)
        entries.append((h.group(1), date.group(1) if date else "", body))
    return entries


def sitemap_entries(xml):
    return re.findall(r"<loc>(https://m3\.material\.io[^<]*)</loc>\s*<lastmod>([^<]+)</lastmod>", xml)


def is_post(url):
    top = url.replace("https://m3.material.io/", "").strip("/").split("/")[0]
    return top not in SECTIONS + ("blog", "")


def post_url(url):
    return "https://m3.material.io/blog/" + url.replace("https://m3.material.io/", "").strip("/")


def section_of(url):
    parts = url.replace("https://m3.material.io/", "").strip("/").split("/")
    if parts[0] in ("components", "foundations", "styles") and len(parts) > 1:
        return f"{parts[0]}/{parts[1]}"
    return parts[0] or "home"


def recent_pages(entries, today, days):
    cutoff = (today - datetime.timedelta(days=days)).isoformat()
    groups = {}
    for url, mod in entries:
        if mod[:10] >= cutoff and "/blog" not in url and not is_post(url):
            groups.setdefault(section_of(url), []).append((mod[:10], url))
    for pages in groups.values():
        pages.sort(reverse=True)
    return sorted(groups.items(), key=lambda kv: kv[1][0][0], reverse=True)


def pinned_material3(root):
    m = re.search(r'getOrElse\("([^"]+)"\)', (root / "tests" / "compose" / "build.gradle.kts").read_text())
    return m.group(1) if m else None


def collect(root, today, days, ci):
    data = {"today": today, "days": days, "pinned": pinned_material3(root), "ci": ci,
            "versions": [], "newest_m3": None, "release": None, "earlier": [], "pages": None, "posts": None}
    for name, path in ARTIFACTS.items():
        try:
            stable, newest = maven_versions(get(f"{MAVEN}/{path}/maven-metadata.xml"))
        except Exception as e:
            print(f"warning: {name}: {e}", file=sys.stderr)
            stable = newest = None
        data["versions"].append({"name": name, "stable": stable, "newest": newest})
        if name == "material3":
            data["newest_m3"] = newest
    try:
        entries = release_entries(get(RELEASE_NOTES))
        if entries:
            v, d, body = entries[0]
            data["release"] = {"version": v, "date": d, "url": f"{RELEASE_NOTES}#{v}",
                               "sections": split_sections(to_markdown(body))}
            data["earlier"] = [(v, d, f"{RELEASE_NOTES}#{v}") for v, d, _ in entries[1:7]]
    except Exception as e:
        print(f"warning: release notes: {e}", file=sys.stderr)
    try:
        entries = sitemap_entries(get(SITEMAP))
        data["pages"] = recent_pages(entries, today, days)
        data["posts"] = sorted(((m[:10], post_url(u)) for u, m in entries if is_post(u)), reverse=True)[:6]
    except Exception as e:
        print(f"warning: sitemap: {e}", file=sys.stderr)
    return data


def replace_once(pattern, repl, text):
    text, n = re.subn(pattern, repl, text, count=1, flags=re.M | re.S)
    if n != 1:
        raise SystemExit(f"pattern not found: {pattern}")
    return text


def update_newest(skill_md, newest):
    return replace_once(r"(Newest: )\d[\w.-]*", rf"\g<1>{newest}", skill_md)


def update_adaptive(adaptive_md, newest):
    text, n = re.subn(r"(`androidx\.compose\.material3\.adaptive:[^|]*\|[^|]*\| )\S+", rf"\g<1>{newest}", adaptive_md)
    if not n:
        raise SystemExit("no material3.adaptive rows found")
    return text


def add_release_notes(status_md, entries, pinned):
    blocks = []
    for version, date, body in reversed(entries):
        if version_key(version) <= version_key(pinned) or f"\n{version} (" in status_md:
            continue
        items = [re.sub(r"\s*\(I[0-9a-f]{4,}[^)]*\)", "", i) for _, items in split_sections(to_markdown(body)) for i in items]
        if items:
            blocks.append(f"{version} ({date}):\n" + "\n".join(f"- {i}" for i in items) + "\n\n")
    if not blocks:
        return status_md
    return replace_once(r"(^## [^\n]*-alpha changes\n.*?)(?=^Sources:)", lambda m: m.group(1) + "".join(blocks), status_md)


def update_skill(root):
    refs = root / "skills" / "material-3-expressive"
    newest = {name: maven_versions(get(f"{MAVEN}/{path}/maven-metadata.xml"))[1] for name, path in ARTIFACTS.items()}
    entries = release_entries(get(RELEASE_NOTES))
    if not entries or not all(newest.values()):
        raise SystemExit("release notes or Maven versions could not be parsed")
    for path, change in (
        ("SKILL.md", lambda t: update_newest(t, newest["material3"])),
        ("references/compose/adaptive.md", lambda t: update_adaptive(t, newest["material3-adaptive"])),
        ("references/compose/api-status.md", lambda t: add_release_notes(t, entries, pinned_material3(root))),
    ):
        md = refs / path
        md.write_text(change(md.read_text()))


def behind(data):
    m3 = next(v for v in data["versions"] if v["name"] == "material3")
    return bool(data["pinned"] and m3["stable"] and version_key(m3["stable"]) > version_key(data["pinned"]))


def ci_lines(ci, pinned, newest):
    if not ci.get("url"):
        return ["No completed CI run on `main` yet."]
    jobs = {j.get("name"): j.get("conclusion") or "unknown" for j in ci.get("jobs", [])}
    return [
        f"Latest CI run on `main`: [{ci.get('updatedAt', '')[:10]}]({ci['url']})",
        "",
        f"- Tests (frontmatter, links, sources, tools): **{jobs.get('test', 'not run')}**",
        f"- Snippets on pinned material3 `{pinned}`: **{jobs.get('compose (pinned)', 'not run')}**",
        f"- Snippets on newest material3 `{newest}`: **{jobs.get('compose (newest)', 'not run')}**",
    ]


def title_of(slug):
    words = slug.replace("-", " ").strip()
    return words[:1].upper() + words[1:]


def render_markdown(data):
    md = ["# Material 3 Expressive watch", "",
          "> What changed most recently in Material Design 3 and Compose Material 3. It backs the "
          f"material-3-expressive agent skill. Updated {data['today'].isoformat()} after each CI run on `main`.", "",
          f"HTML version: {SITE} · Skill source: {REPO}", "",
          "## Versions", "", "| Artifact | Latest stable | Newest | Skill |", "|---|---|---|---|"]
    for v in data["versions"]:
        skill = ""
        if v["name"] == "material3":
            skill = (data["pinned"] or "?") + (" (behind latest stable)" if behind(data) else "")
        md.append(f"| `{v['name']}` | {v['stable'] or 'unavailable'} | {v['newest'] or 'unavailable'} | {skill} |")
    md.append("")
    if data["ci"] is not None:
        md += ["## Skill checks", ""] + ci_lines(data["ci"], data["pinned"], data["newest_m3"]) + [""]
    r = data["release"]
    if r:
        md += [f"## Newest Compose Material 3 release: {r['version']} ({r['date']})", ""]
        for heading, items in r["sections"]:
            md += [f"### {heading}", ""] + [f"- {i}" for i in items] + [""]
        if data["earlier"]:
            md += ["### Earlier releases", ""] + [f"- [{v}]({u}) {d}".rstrip() for v, d, u in data["earlier"]] + [""]
    else:
        md += ["## Newest Compose Material 3 release", "", "Release notes unavailable this run.", ""]
    md += [f"Source: {RELEASE_NOTES}", "", f"## Guideline pages updated in the last {data['days']} days", ""]
    if data["pages"] is None:
        md.append("Sitemap unavailable this run.")
    elif not data["pages"]:
        md.append("No page changes in this period.")
    for section, pages in data["pages"] or []:
        links = ", ".join(f"[{u.rsplit('/', 1)[-1]}]({u})" for _, u in pages)
        md.append(f"- **{section}** ({pages[0][0]}): {links}")
    if data["posts"]:
        md += ["", "## Latest blog posts", ""]
        md += [f"- {d} [{title_of(u.rsplit('/', 1)[-1])}]({u})" for d, u in data["posts"]]
    md += ["", f"Source: {SITEMAP}", ""]
    return "\n".join(md)


def e(text):
    return html.escape(str(text), quote=True)


def inline(text):
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", e(text))


def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="#i-{name}"/></svg>'


def short_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d:%b} {d.day}"


def seg_items(rows):
    return "".join(
        f'<li><a class="seg-item" href="{e(href)}"><span class="lead">{icon(ico)}</span>'
        f'<span class="text"><span class="headline">{e(head)}</span><span class="support">{e(sup)}</span></span>'
        f'<span class="trail">{e(trail)}</span></a></li>'
        for ico, head, sup, trail, href in rows)


def seg_list(rows, visible=None):
    rows = list(rows)
    shown, rest = (rows, []) if visible is None else (rows[:visible], rows[visible:])
    out = f'<ul class="seg">{seg_items(shown)}</ul>'
    if rest:
        out += (f'<details><summary class="btn tonal">{icon("expand_more")}<span class="more">Show {len(rest)} more</span>'
                f'<span class="less">Show fewer</span></summary><ul class="seg more-list">{seg_items(rest)}</ul></details>')
    return out


def status_card(title, detail, conclusion):
    kind = {"success": ("check", "Passed", ""), "failure": ("close", "Failed", " fail")}.get(conclusion)
    ico, word, cls = kind or ("help", title_of(conclusion or "not run"), " unknown")
    return (f'<div class="status{cls}"><span class="badge">{icon(ico)}</span><div>'
            f'<p class="title">{e(title)}</p><p class="result">{e(word)} · {e(detail)}</p></div></div>')


def render_html(data, template, logo):
    parts = []
    r = data["release"]
    if r:
        counts = " · ".join(f"{h}: {len(items)}" for h, items in r["sections"])
        parts.append(
            '<section class="hero" aria-labelledby="newest">'
            f'<svg class="shape" viewBox="0 0 100 100" aria-hidden="true"><path d="{COOKIE}"/></svg>'
            '<p class="overline" id="newest">Newest Compose Material 3 release</p>'
            f'<p class="version">{e(r["version"])}</p>'
            f'<p class="date">Released {e(r["date"])}{" · " + e(counts) if counts else ""}</p>'
            f'<div class="actions"><a class="btn filled" href="#notes">{icon("article")}Read the release notes</a>'
            f'<a class="btn tonal" href="{e(r["url"])}">{icon("open_in_new")}Official notes</a></div></section>')

    parts.append("<h2>Skill checks</h2>")
    ci = data["ci"] or {}
    if ci.get("url"):
        jobs = {j.get("name"): j.get("conclusion") or "" for j in ci.get("jobs", [])}
        parts.append(f'<p class="section-note">Latest CI run on <code>main</code>, {e(ci.get("updatedAt", "")[:10])}. '
                     f'<a href="{e(ci["url"])}">View the run</a></p><div class="grid three">'
                     + status_card("Tests", "links, sources, tools", jobs.get("test"))
                     + status_card(f"Pinned material3 {data['pinned']}", "Kotlin snippets", jobs.get("compose (pinned)"))
                     + status_card(f"Newest material3 {data['newest_m3']}", "Kotlin snippets", jobs.get("compose (newest)"))
                     + "</div>")
    else:
        parts.append('<p class="note-card">No completed CI run on <code>main</code> yet.</p>')

    cards = []
    for v in data["versions"]:
        chip = ""
        if v["name"] == "material3" and data["pinned"]:
            chip = f'<span class="chip">{icon("push_pin")}Skill uses {e(data["pinned"])}{" · behind" if behind(data) else ""}</span>'
        cards.append(f'<div class="card"><p class="artifact">{e(v["name"])}</p><dl class="pair">'
                     f'<div><dt>Latest stable</dt><dd class="emph">{e(v["stable"] or "unavailable")}</dd></div>'
                     f'<div><dt>Newest</dt><dd>{e(v["newest"] or "unavailable")}</dd></div></dl>{chip}</div>')
    parts.append('<h2>Versions</h2><div class="grid three">' + "".join(cards) + "</div>")

    notes = []
    if r:
        for heading, items in r["sections"]:
            shown = "".join(f"<li>{inline(i)}</li>" for i in items[:VISIBLE_ITEMS])
            notes.append(f"<h3>{e(heading)}</h3><ul>{shown}</ul>")
            rest = items[VISIBLE_ITEMS:]
            if rest:
                notes.append(f'<details><summary class="btn tonal">{icon("expand_more")}'
                             f'<span class="more">Show {len(rest)} more</span><span class="less">Show fewer</span></summary>'
                             f'<ul>{"".join(f"<li>{inline(i)}</li>" for i in rest)}</ul></details>')
        if data["earlier"]:
            notes.append('<h3 class="earlier">Earlier releases</h3><ul>'
                         + "".join(f'<li><a href="{e(u)}">{e(v)}</a>{" · " + e(d) if d else ""}</li>' for v, d, u in data["earlier"])
                         + "</ul>")
        left = (f'<section id="notes" aria-labelledby="notes-title"><h2 id="notes-title">Release notes: {e(r["version"])}</h2>'
                f'<div class="card notes">{"".join(notes)}</div></section>')
    else:
        left = '<section id="notes"><h2>Release notes</h2><p class="note-card">Release notes unavailable this run.</p></section>'

    right = [f'<section aria-labelledby="pages-title"><h2 id="pages-title">Guideline updates</h2>'
             f'<p class="section-note">m3.material.io pages changed in the last {data["days"]} days</p>']
    if data["pages"] is None:
        right.append('<p class="note-card">Sitemap unavailable this run.</p>')
    elif not data["pages"]:
        right.append('<p class="note-card">No page changes in this period.</p>')
    else:
        rows = []
        for section, pages in data["pages"]:
            names = list(dict.fromkeys(title_of(u.rsplit("/", 1)[-1]).lower() for _, u in pages))
            href = next((u for _, u in pages if u.endswith("/overview")), pages[0][1])
            rows.append((SECTION_ICONS.get(section.split("/")[0], "description"), title_of(section.rsplit("/", 1)[-1]),
                         title_of(", ".join(names[:4]) + (f" and {len(names) - 4} more" if len(names) > 4 else "")),
                         short_date(pages[0][0]), href))
        right.append(seg_list(rows, VISIBLE_PAGES))
    if data["posts"]:
        right.append("<h2>Blog</h2>" + seg_list(
            ("newsmode", title_of(u.rsplit("/", 1)[-1]), "m3.material.io blog", short_date(d), u) for d, u in data["posts"]))
    right.append("</section>")
    parts.append(f'<div class="two-col">{left}{"".join(right)}</div>')

    page = template
    for marker, value in (("<!--LOGO-->", logo), ("<!--MAIN-->", "\n".join(parts)),
                          ("<!--UPDATED-->", e(data["today"].isoformat()))):
        if page.count(marker) != 1:
            raise SystemExit(f"template marker {marker} must appear once")
        page = page.replace(marker, value)
    return page


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("latest-material3")
    sub.add_parser("update-skill", help="write the newest versions and release notes into the skill")
    page = sub.add_parser("page", help="write index.html and llms.txt")
    page.add_argument("--out-dir", required=True)
    page.add_argument("--days", type=int, default=30)
    page.add_argument("--ci", help="JSON from `gh run view --json url,updatedAt,jobs`")
    a = p.parse_args()
    if a.cmd == "latest-material3":
        print(maven_versions(get(f"{MAVEN}/{ARTIFACTS['material3']}/maven-metadata.xml"))[1])
        return
    root = pathlib.Path(__file__).resolve().parent.parent
    if a.cmd == "update-skill":
        update_skill(root)
        return
    ci = json.loads(pathlib.Path(a.ci).read_text() or "{}") if a.ci else None
    data = collect(root, datetime.date.today(), a.days, ci)
    out = pathlib.Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    template = (root / "tools" / "whats_new.html").read_text()
    logo = re.sub(r"<svg ", '<svg aria-hidden="true" ', (root / "assets" / "icon.svg").read_text().strip(), count=1)
    (out / "index.html").write_text(render_html(data, template, logo))
    (out / "llms.txt").write_text(render_markdown(data))


if __name__ == "__main__":
    main()
