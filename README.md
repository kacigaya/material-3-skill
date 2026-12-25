<div align="center">

<picture><source media="(prefers-color-scheme: dark) and (max-width: 640px)" srcset="assets/readme/dark/banner-m.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/banner.svg"><source media="(max-width: 640px)" srcset="assets/readme/light/banner-m.svg"><img src="assets/readme/light/banner.svg" alt="Material 3 Expressive: Agent skill for Material 3 and M3 Expressive interfaces" width="100%"></picture>

<a href="#install"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/btn-install.svg"><img src="assets/readme/light/btn-install.svg" alt="Install the skill"></picture></a>
<a href="CONTRIBUTING.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/btn-contributing.svg"><img src="assets/readme/light/btn-contributing.svg" alt="Contributing"></picture></a>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/badge-skill.svg"><img src="assets/readme/light/badge-skill.svg" alt="Agent Skill"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/badge-compose.svg"><img src="assets/readme/light/badge-compose.svg" alt="Compose Material 3 1.5.0"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/badge-m3e.svg"><img src="assets/readme/light/badge-m3e.svg" alt="Material 3 Expressive"></picture>

</div>

<h2 id="features"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/h-features.svg"><img src="assets/readme/light/h-features.svg" alt="Features"></picture></h2>

<picture><source media="(prefers-color-scheme: dark) and (max-width: 640px)" srcset="assets/readme/dark/features-m.svg"><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/features.svg"><source media="(max-width: 640px)" srcset="assets/readme/light/features-m.svg"><img src="assets/readme/light/features.svg" alt="Features: styles and tokens, every component, code that compiles, adaptive layouts, accessible by default, and kept current" width="100%"></picture>

<details>
<summary><b>Everything the skill covers</b></summary>

- **M3 Expressive**: what it is, its research, the tactics, hero moments, when not to use it, and a dated timeline of changes.
- **Foundations**: accessibility, interaction states and state layers, content writing, and design tokens.
- **Styles**: color roles and schemes, the type scale with emphasized styles, shapes and morphing, motion springs, elevation, icons, and spacing.
- **Layout**: breakpoints, panes, the layout scaffold, canonical layouts, density, foldables, right-to-left, desktop, watches, and XR.
- **Components**: 39 entries with their M3 Expressive status, specs, measurements, colors, states, guidelines, and accessibility.
- **Tokens**: exact values for 104 component token sets and for every system token, generated from material3 1.5.0.
- **Compose**: theme setup, code for every component, motion and shapes, adaptive layouts, API status, and migration.
- **Review**: a design checklist and a ripgrep audit for Compose code.

</details>

<h2 id="install"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/h-install.svg"><img src="assets/readme/light/h-install.svg" alt="Install"></picture></h2>

```bash
npx skills add kacigaya/material-3-skill --skill material-3-expressive   # Material 3 guidelines and Compose code
npx skills add kacigaya/material-3-skill --skill kit-compose             # the kit UI library
```

The [skills CLI](https://github.com/vercel-labs/skills) needs Node.js 22.20 or later. Add `-g` to install a skill for all projects. Only the folders in `skills/` are installed. The skills are plain markdown. They have no dependencies.

`kit-compose` teaches agents to build screens with [kit](https://github.com/kacigaya/kit), a Material 3 Expressive UI library for Jetpack Compose. It covers the setup, the brand colors and every component. For other Material 3 components it points to `material-3-expressive` and to [llms.txt](https://kacigaya.github.io/material-3-skill/llms.txt). kit itself is `GPL-3.0-or-later`.

<details>
<summary><b>Install by hand</b></summary>

Clone the repo and link the skill folder into each agent's skills folder. For the kit skill, use `kit-compose` in place of `material-3-expressive`:

```bash
git clone https://github.com/kacigaya/material-3-skill.git ~/src/material-3-skill
mkdir -p ~/.agents/skills ~/.claude/skills ~/.codex/skills
ln -s ~/src/material-3-skill/skills/material-3-expressive ~/.agents/skills/material-3-expressive
ln -s ~/src/material-3-skill/skills/material-3-expressive ~/.claude/skills/material-3-expressive
ln -s ~/src/material-3-skill/skills/material-3-expressive ~/.codex/skills/material-3-expressive
```

</details>

<h2 id="usage"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/h-usage.svg"><img src="assets/readme/light/h-usage.svg" alt="Usage"></picture></h2>

Ask your agent:

- "Make this screen Material 3 Expressive."
- "Build a settings screen in Compose with M3 Expressive components."
- "Review this layout against Material 3."
- "Which component replaces the navigation drawer, and does it need an opt-in?"
- "Add kit to this app and build the settings and about screens."

The agent reads `SKILL.md`, then opens only the reference file that the task needs.

<h2 id="how"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/h-how.svg"><img src="assets/readme/light/h-how.svg" alt="How it works"></picture></h2>

1. **Crawl.** Parallel subagents rendered every page in the m3.material.io sitemap, plus the pages found by following links (about 290 pages), and about 80 Compose pages on developer.android.com.
2. **Extract.** Token values, API names, opt-ins, and deprecations come from the `material3-android-1.5.0` sources on Google Maven, because the site shows most token values only in images or collapsed menus.
3. **Write.** Each reference section ends with the official pages it is based on. When sources disagree, the skill gives both values.
4. **Verify.** The tests check links, anchors, and sources. CI compiles every Kotlin snippet against the pinned material3 version and against the newest release.

CI runs on every push and every Thursday. After each CI run on `main`, the [what's new page](https://kacigaya.github.io/material-3-skill/) and its markdown copy for LLMs, [llms.txt](https://kacigaya.github.io/material-3-skill/llms.txt), are rebuilt with its results and with data from Google Maven, the Compose release notes, and the m3.material.io sitemap. The skill tells agents to check it before they rely on a version.

<h2 id="develop"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/h-develop.svg"><img src="assets/readme/light/h-develop.svg" alt="Develop"></picture></h2>

Requirements: Python 3. To compile the snippets, also JDK 21 and the Android SDK with platform `android-36`. Set `sdk.dir` in `tests/compose/local.properties`.

```sh
python3 -m unittest discover -s tests -v
python3 -I tools/extract_snippets.py skills/material-3-expressive/references tests/compose/snippets
(cd tests/compose && ./gradlew compileDebugKotlin)
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the rules and for updating to a new material3 release.

<details>
<summary><b>Project structure and CI</b></summary>

```text
skills/material-3-expressive/   installed by the skills CLI
  SKILL.md                      rules, current facts, and the routing table
  references/foundations/       expressive, accessibility, interaction, content, tokens
  references/styles/            color, typography, shape, motion, elevation, icons and spacing
  references/layout/            adaptive layout and form factors
  references/components/        index and specs for every component
  references/tokens/            generated token tables (do not edit)
  references/compose/           theme, components, motion and shapes, adaptive, API status, migration
  references/checklists/        design review checklist
  references/platforms.md       Views, Flutter, Web
  references/sources.md         official links
skills/kit-compose/             kit library: setup, components, update check
tools/                          snippet extractor, token generators, what's new page and llms.txt
tests/                          unittest checks; compose/ compiles the Kotlin snippets
```

- CI: [ci.yml](.github/workflows/ci.yml) runs the tests, then compiles the snippets against the pinned material3 and the newest one. It runs on each push, each pull request, and every Thursday. A failure on the newest material3 adds a warning and keeps the run green.
- Website: [pages.yml](.github/workflows/pages.yml) runs after each CI run on `main`. It builds the what's new page and `llms.txt` with `python3 -I tools/whats_new.py page --out-dir site` and deploys them to GitHub Pages.
- Tokens: `tools/regenerate_tokens.sh <version>` rebuilds `references/tokens/` from the material3 sources of that version.

</details>

<h2 id="limits"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/h-limits.svg"><img src="assets/readme/light/h-limits.svg" alt="Limits"></picture></h2>

- The guidelines change often. The values are checked as of the date in `SKILL.md`; the what's new page shows what changed since.
- Flutter and the web have no M3 Expressive components, so the skill gives only token-level guidance there.
- The visual examples on m3.material.io are images. The skill keeps their rules as text, not the images.

<h2 id="credits"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/readme/dark/h-credits.svg"><img src="assets/readme/light/h-credits.svg" alt="Credits"></picture></h2>

The guidelines come from [m3.material.io](https://m3.material.io) by Google. The Compose documentation comes from [developer.android.com](https://developer.android.com), under its content licence. The token values are generated from the [AndroidX](https://github.com/androidx/androidx) Compose Material 3 sources, under the Apache License 2.0. The icons are Material Symbols, under the Apache License 2.0. The README images use the [Google Sans Flex](https://github.com/google/fonts/tree/main/ofl/googlesansflex) typeface, under the SIL Open Font License 1.1.

This skill is licensed under the **MIT License** ([LICENSE](LICENSE)). It is not affiliated with Google.
