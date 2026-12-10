# Contributing

## Setup

You need Python 3 for the tests and tools. There are no Python dependencies to install. To compile the Kotlin snippets you also need JDK 21 and an Android SDK with platform 36. To rebuild the README images you need [uv](https://docs.astral.sh/uv/).

The skill is in `skills/material-3-expressive/`. Only this folder is installed by the skills CLI. Tests, tools, and CI stay outside it.

## Run the tests

```sh
python3 -m unittest discover -s tests -v
```

The tests check the `SKILL.md` frontmatter, every relative link and anchor, a `Sources:` line in every reference section, the snippet extractor, and `tools/whats_new.py`.

Compile every Kotlin snippet against the pinned material3 version:

```sh
echo "sdk.dir=$ANDROID_HOME" > tests/compose/local.properties
python3 -I tools/extract_snippets.py skills/material-3-expressive/references tests/compose/snippets
(cd tests/compose && ./gradlew compileDebugKotlin)
```

Add `-Pmaterial3=<version>` to compile against another release, for example the newest alpha.

## Preview the what's new page

```sh
python3 -I tools/whats_new.py page --out site/index.md
```

`ci.yml` runs on every push, every pull request, and every Thursday. When a CI run on `main` finishes, `pages.yml` rebuilds this page with that run's results and publishes it to GitHub Pages. If snippets fail on the newest material3, CI stays green but marks that job failed and adds a warning.

## Rebuild the README images

The README images in `assets/readme/` are SVGs with the text drawn as outlines, so they look the same on every machine. After a change to their texts, colors, or the logo, run:

```sh
uv run tools/readme-art.py
```

The first run downloads Google Sans Flex to `build/readme-art/` and checks its SHA-256. Open the images in light and dark before you commit.

## Update for a new material3 release

1. Regenerate the token tables: `tools/regenerate_tokens.sh <version>`. Do not edit `references/tokens/` by hand.
2. Bump the default version in `tests/compose/build.gradle.kts`.
3. Update the versions in `SKILL.md` (Current facts), `references/compose/api-status.md`, and the Compose badge in `tools/readme-art.py`, then rebuild the README images.
4. Run the tests and compile the snippets.

## Rules

- Tools and tests use the Python standard library only. Run them with `python3 -I`. The one exception is `tools/readme-art.py`, which `uv` runs with HarfBuzz.
- Every value comes from m3.material.io, developer.android.com, or the material3 sources on Google Maven. If sources disagree, give both: "(page says X)".
- Each H2 section in `references/` ends with `Sources:` and official URLs only.
- A compilable Kotlin block has `<!-- snippet: unique-name -->` on the line before its fence. Imports outside the extractor's wildcard list go inside the block. Code that does not compile uses a `kotlin-fragment` fence.
- No comments inside code blocks.
- Keep `SKILL.md` short: rules, current facts, and the routing table. Details go in `references/`.
