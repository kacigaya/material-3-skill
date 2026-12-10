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
SECTIONS = ("components", "foundations", "styles", "develop", "get-started")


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


def escape_text(line):
    parts = line.split("`")
    for i in range(0, len(parts), 2):
        parts[i] = parts[i].replace("<", "&lt;").replace(">", "&gt;")
    return "`".join(parts)


def jekyll_page(md):
    body = re.sub(r"\{%-?\s*endraw", "{ % endraw", md)
    return "{% raw %}\n" + body + "\n{% endraw %}\n"


def to_markdown(fragment):
    s = re.sub(r"<(script|style)\b.*?</\1>", "", fragment, flags=re.S)
    s = re.sub(r"<h4[^>]*>(.*?)</h4>", r"\n#### \1\n", s, flags=re.S)
    s = re.sub(r"<p>\s*<strong>(.*?)</strong>\s*</p>", r"\n#### \1\n", s, flags=re.S)
    s = re.sub(r"<li[^>]*>", "\n- ", s)
    s = re.sub(r"<code[^>]*>(.*?)</code>", r"`\1`", s, flags=re.S)
    s = re.sub(r"</p>|<br\s*/?>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    lines = [escape_text(re.sub(r"[ \t]+", " ", l).strip()) for l in s.splitlines()]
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


def release_entries(page):
    heads = list(re.finditer(r'<h3 id="(\d[\w.-]*)"[^>]*>.*?</h3>', page, re.S))
    entries = []
    for i, h in enumerate(heads):
        body = page[h.end(): heads[i + 1].start() if i + 1 < len(heads) else len(page)]
        date = re.search(r"([A-Z][a-z]+ \d{1,2}, \d{4})", body[:600])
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
    return sorted(groups.items(), key=lambda kv: max(d for d, _ in kv[1]), reverse=True)


def pinned_material3(root):
    m = re.search(r'getOrElse\("([^"]+)"\)', (root / "tests" / "compose" / "build.gradle.kts").read_text())
    return m.group(1) if m else None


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


def build_page(root, today, days, ci=None):
    md = ["# Material 3 Expressive watch", "",
          f"What changed most recently in Material Design 3 and Compose Material 3. Updated {today.isoformat()} after each CI run on `main`.", ""]
    pinned = pinned_material3(root)
    newest_m3 = None
    md += ["## Versions", "", "| Artifact | Latest stable | Newest | Skill |", "|---|---|---|---|"]
    for name, path in ARTIFACTS.items():
        try:
            stable, newest = maven_versions(get(f"{MAVEN}/{path}/maven-metadata.xml"))
        except Exception as e:
            print(f"warning: {name}: {e}", file=sys.stderr)
            md.append(f"| `{name}` | unavailable | unavailable | |")
            continue
        skill = ""
        if name == "material3":
            newest_m3 = newest
            skill = pinned or "?"
            if pinned and stable and version_key(stable) > version_key(pinned):
                skill += " (behind latest stable)"
        md.append(f"| `{name}` | {stable} | {newest} | {skill} |")
    md.append("")

    if ci is not None:
        md += ["## Skill checks", ""] + ci_lines(ci, pinned, newest_m3) + [""]

    md += ["## Newest Compose Material 3 release", ""]
    try:
        entries = release_entries(get(RELEASE_NOTES))
        if entries:
            v, d, body = entries[0]
            notes = to_markdown(body)
            if d and notes.startswith(d):
                notes = notes[len(d):].lstrip()
            md += [f"### {v} ({d})", "", notes, "", "Earlier releases:", ""]
            md += [f"- [{v}]({RELEASE_NOTES}#{v}) {d}" for v, d, _ in entries[1:7]]
    except Exception as e:
        print(f"warning: release notes: {e}", file=sys.stderr)
        md.append("Release notes unavailable this run.")
    md += ["", f"Source: {RELEASE_NOTES}", ""]

    md += [f"## Guideline pages updated in the last {days} days", ""]
    try:
        entries = sitemap_entries(get(SITEMAP))
        groups = recent_pages(entries, today, days)
        if not groups:
            md.append("No page changes in this period.")
        for section, pages in groups:
            pages.sort(reverse=True)
            links = ", ".join(f"[{u.rsplit('/', 1)[-1]}]({u})" for _, u in pages)
            md.append(f"- **{section}** ({pages[0][0]}): {links}")
        posts = sorted(((m[:10], post_url(u)) for u, m in entries if is_post(u)), reverse=True)[:6]
        if posts:
            md += ["", "Latest blog posts:", ""]
            md += [f"- {d} [{u.rsplit('/', 1)[-1].replace('-', ' ')}]({u})" for d, u in posts]
    except Exception as e:
        print(f"warning: sitemap: {e}", file=sys.stderr)
        md.append("Sitemap unavailable this run.")
    md += ["", f"Source: {SITEMAP}", ""]
    md += ["---", "", "Made by [Gaya KACI](https://github.com/kacigaya). [Source on GitHub](https://github.com/kacigaya/material-3-skill).", ""]
    return "\n".join(md)


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("latest-material3")
    page = sub.add_parser("page")
    page.add_argument("--out", required=True)
    page.add_argument("--days", type=int, default=30)
    page.add_argument("--ci", help="JSON from `gh run view --json url,updatedAt,jobs`")
    page.add_argument("--jekyll", action="store_true", help="wrap the page so Jekyll does not run Liquid in it")
    a = p.parse_args()
    if a.cmd == "latest-material3":
        print(maven_versions(get(f"{MAVEN}/{ARTIFACTS['material3']}/maven-metadata.xml"))[1])
        return
    root = pathlib.Path(__file__).resolve().parent.parent
    out = pathlib.Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    ci = json.loads(pathlib.Path(a.ci).read_text() or "{}") if a.ci else None
    md = build_page(root, datetime.date.today(), a.days, ci)
    out.write_text(jekyll_page(md) if a.jekyll else md)


if __name__ == "__main__":
    main()
