---
name: kit-compose
description: Build Android screens with kit (io.github.kacigaya:kit-theme, kit-ui, kit-update), a Material 3 Expressive UI library for Jetpack Compose. Covers install, brand color schemes, KitTheme, Space tokens, and its components for settings, about, licenses, navigation, loading and status screens, plus an in-app update check. Use when a project depends on kit, imports app.kit.*, or when the user asks to add kit.
metadata:
  author: Gaya KACI
---

# kit for Jetpack Compose

kit is a small UI library on top of Compose Material 3. It gives an app a theme, tokens and stateless components. For everything else, use `androidx.compose.material3` inside `KitTheme`.

For those components and for design rules, use the `material-3-expressive` skill ([source](https://github.com/kacigaya/material-3-skill)). For the current Material 3 versions and changes, read https://kacigaya.github.io/material-3-skill/llms.txt (updated weekly). kit 0.2.0 is built with material3 1.5.0, so do not move the app to a 1.6.0 alpha only because that page lists one.

## Current facts (checked 2026-12-25)

| Item | Value |
|---|---|
| Artifacts | `io.github.kacigaya:kit-theme`, `kit-ui` (includes theme), `kit-update` (includes ui, optional) |
| Version | 0.2.0 on Maven Central: [setup](references/setup.md#install). Newer versions: https://github.com/kacigaya/kit/releases |
| Packages | `app.kit.theme`, `app.kit.ui`, `app.kit.update` |
| Needs | `minSdk` 26, `compileSdk` 37.2, Compose BOM 2026.12.00 (material3 1.5.0) |
| License | GPL-3.0-or-later |

The API can change before 1.0.0. Use the same version for all kit modules: a mix can crash at runtime. If the project has a `kit/` checkout, trust its `*/api.txt` files and sources over this skill.

## Rules

1. **Tell the user about the license before you add kit.** An app that is distributed with kit must follow the GPL. Do not add kit to a closed-source app.
2. **Wrap the app in `KitTheme` once.** Do not nest another `MaterialTheme`. Generate the `KitBrand` with the script; do not write its color schemes by hand.
3. **Look in kit first.** Use a kit component when one fits ([list](references/components.md)). Do not copy or wrap one only to rename it.
4. **Pass every text and icon.** kit has no strings and no UI icons. Use `stringResource` and `painterResource`, with a content description where the parameter asks for one.
5. **Keep state in the app.** Components take a value and a callback. The app saves the theme mode and the dynamic color setting.
6. **Use tokens.** Spacing from `Space`, colors from `MaterialTheme.colorScheme`, text from `MaterialTheme.typography`, motion from `MaterialTheme.motionScheme`.
7. **Give segmented rows their position.** Rows in a `SettingsGroup` need `index` and the real `count`. Count `DynamicColorRow` only if `dynamicColorAvailable`, and `LanguageRow` only if `appLanguageAvailable`.
8. **Open links with `openLink`.** It drops unsafe schemes and returns false if no app can open the link.
9. **Add `kit-update` only on request**, and only to apps that publish APKs on GitHub releases. Never add it to a Google Play or F-Droid build.

## Where to look

| Task | File |
|---|---|
| Install, brand colors, theme, night mode, tokens | [setup.md](references/setup.md) |
| Pick a component, and code for each one | [components.md](references/components.md) |
| In-app update check | [update.md](references/update.md) |

## Workflow

1. Find how the project gets kit: `grep -rnE "app\.kit|io\.github\.kacigaya" --include="*.kts" --include="*.gradle" --include="*.toml" .`. If it does not, follow [setup](references/setup.md#install).
2. Read the app's existing `KitTheme` call and one screen. Follow their patterns.
3. Build the screen from the snippets in [components](references/components.md).
4. Compile the app. Then check light, dark, dynamic color, and 200% font scale.
