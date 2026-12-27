# Contributing

## Setup

You need Python 3 for the tests and tools. There are no Python dependencies to install. To compile the Kotlin snippets you also need JDK 21 and an Android SDK with platform 36.

The skills are in `skills/material-3-expressive/` and `skills/kit-compose/`. Only these folders are installed by the skills CLI. Tests, tools, and CI stay outside it.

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

CI does not compile the `kit-compose` snippets. After you change them, extract them into an Android app that uses kit and compile it:

```sh
python3 -I tools/extract_snippets.py skills/kit-compose/references <app>/src/main/kotlin/snippets
```

The app also needs `androidx.navigation3:navigation3-ui` and `androidx.compose.material:material-icons-core`.

## Preview the what's new page

The command writes `site/index.html` from the template `tools/whats_new.html`, and `site/llms.txt`, the same data in markdown for LLMs.

```sh
python3 -I tools/whats_new.py page --out-dir site
```

`ci.yml` runs on every push, every pull request, and every Thursday. When a CI run on `main` finishes, `pages.yml` rebuilds this page with that run's results and publishes it to GitHub Pages. If snippets fail on the newest material3, CI stays green but marks that job failed and adds a warning.

## Automatic skill updates

On Thursdays and on manual runs, the `update-skill` job in `ci.yml` commits these changes to the branch it runs on:

- `SKILL.md`: the newest material3 version.
- `references/compose/adaptive.md`: the newest adaptive version.
- `references/compose/api-status.md`: the notes of each release newer than the pinned one, copied from the official release notes.

It does not update guideline text from m3.material.io, tokens, or the pinned version. Do those by hand. To run the update locally:

```sh
python3 -I tools/whats_new.py update-skill
```

## Update for a new material3 release

1. Regenerate the token tables: `tools/regenerate_tokens.sh <version>`. Do not edit `references/tokens/` by hand.
2. Bump the default version in `tests/compose/build.gradle.kts`.
3. Update the versions in `SKILL.md` (Current facts) and `references/compose/api-status.md`.
4. Run the tests and compile the snippets.

## Rules

- Tools and tests use the Python standard library only. Run them with `python3 -I`.
- Every value comes from m3.material.io, developer.android.com, or the material3 sources on Google Maven. In `kit-compose`, every value comes from the [kit](https://github.com/kacigaya/kit) repository. If sources disagree, give both: "(page says X)".
- Each H2 section in `references/` ends with `Sources:` and official URLs only.
- A compilable Kotlin block has `<!-- snippet: unique-name -->` on the line before its fence. Imports outside the extractor's wildcard list go inside the block. Code that does not compile uses a `kotlin-fragment` fence.
- No comments inside code blocks.
- Keep `SKILL.md` short: rules, current facts, and the routing table. Details go in `references/`.
