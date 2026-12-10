# Design tokens

Token classes, naming, contexts, customization, and mapping to Compose and CSS. Load it before you theme an app or map a spec token to code. Values live in `../tokens/*.md`.

Contents: What a token is · Token classes · Naming · Contexts · Using and customizing tokens · Mapping to code · Token tables

## What a token is

- A design token is a small, reusable design decision with a code-like name and a value: `md.ref.palette.secondary90` = `#E8DEF8`.
- A value can be a color, typeface, measurement, or another token.
- Use tokens instead of hard-coded values. The name and use stay the same when the value changes.
- Tokens help most for new or redesigned products, multi-product systems, and dynamic color. They help least in a stable hard-coded app with no design system.

Sources: https://m3.material.io/foundations/design-tokens/overview

## Token classes

| Class | Prefix | Holds | Points to | Example |
|---|---|---|---|---|
| Reference | `md.ref` | All available options: palettes, typefaces, measurements | Static values (or other ref tokens). Never changes with context. | `md.ref.palette.secondary90` |
| System | `md.sys` | Roles that give the system its character: color, type, elevation, shape, motion, state | Ref tokens, chosen by context. Theming happens here. | `md.sys.color.secondary-container` |
| Component | `md.comp` | Properties of component elements: container, label text, icon, per state | Sys or ref tokens, not hex codes | `md.comp.fab.primary.container.color` |

- Change a sys token to restyle every component. Change a comp token to restyle one component.
- Use a comp token whenever a design choice applies to several components with similar intent.

Sources: https://m3.material.io/foundations/design-tokens/overview

## Naming

- Parts go from general to specific, separated by periods: system (`md`), class (`ref`/`sys`/`comp`), then role words.
- Spec token tables group tokens by state (enabled, disabled, hover, ...), then by element (container, label text). Columns: name, token ID, description, context/value.

Sources: https://m3.material.io/foundations/design-tokens/overview · https://m3.material.io/foundations/glossary

## Contexts

- A context is a condition that makes a token point to a different value: dark theme, form factor, dense layout, right-to-left script.
- Example: the background sys token points to one ref token in light theme and another in dark theme.
- Tokens let you swap a whole palette at once, for example a high-contrast palette. Color roles and dynamic color: `../styles/color.md`.

Sources: https://m3.material.io/foundations/design-tokens/overview

## Using and customizing tokens

- Material Theme Builder (Figma plugin) generates color and type tokens as Figma styles: tonal palettes for light and dark schemes, plus a type scale. The plugin's update step changes colors only.
- Export from the plugin's Export tab to Android, Jetpack Compose, and other formats, or download the baseline as a Design System Package (DSP).
- Apply token styles in mock-ups, not hand-set colors or type.
- Customize at the sys level: start from one brand color as the source color, or add optional second and third colors. Five key colors (primary, secondary, tertiary, neutral, neutral variant) generate tonal palettes that fill the roles.
- Build a custom scheme even if you use dynamic color. It is the fallback when the user turns dynamic color off.

Sources: https://m3.material.io/foundations/design-tokens/how-to-use-tokens · https://m3.material.io/foundations/customization

## Mapping to code

| Spec token | Compose | CSS custom property |
|---|---|---|
| `md.sys.color.secondary-container` | `MaterialTheme.colorScheme.secondaryContainer` | `--md-sys-color-secondary-container` |
| `md.sys.typescale.body-large` (+ emphasized) | `MaterialTheme.typography.bodyLarge` / `bodyLargeEmphasized` | `--md-sys-typescale-body-large-*` |
| `md.sys.shape.corner.large-increased` | `MaterialTheme.shapes.largeIncreased` (`full` = `CircleShape`, `none` = `RectangleShape`) | `--md-sys-shape-corner-large-increased` |
| `md.sys.motion.spring.*` | `MaterialTheme.motionScheme.defaultSpatialSpec()` and the other five specs | none (web keeps easing and duration) |
| `md.sys.elevation.level2` | `Dp` value (3.dp) on elevation parameters | `--md-sys-elevation-level2` |
| `md.sys.state.*` | Built into `ripple()` and component colors | `--md-sys-state-*` |
| `md.comp.*` | `XxxDefaults` functions, for example `ButtonDefaults.buttonColors(...)` | not stated |
| `md.ref.palette.*` | No public API; pass colors to `lightColorScheme()` / `darkColorScheme()` | not stated |

- Compose: set sys tokens once with `MaterialTheme` or `MaterialExpressiveTheme` (`colorScheme`, `typography`, `shapes`, `motionScheme`). Components read them through their `Defaults`.
- Compose token objects (`ColorSchemeKeyTokens`, `ShapeTokens`, `PaletteTokens`) are internal. Use theme properties and `Defaults` instead.
- Pair every container color with its `on` color: `contentColorFor(color)` returns it.
- Web: Material Web is in maintenance mode and has no M3 Expressive. CSS names follow `md.sys.<group>.<name>` -> `--md-sys-<group>-<name>`.

```kotlin-fragment
Surface(
    color = MaterialTheme.colorScheme.secondaryContainer,
    shape = MaterialTheme.shapes.largeIncreased,
) {
    Text("Saved", style = MaterialTheme.typography.titleMediumEmphasized)
}
```

Sources: https://m3.material.io/foundations/design-tokens/overview · https://m3.material.io/develop/web

## Token tables

| File | Contents |
|---|---|
| `../tokens/sys-tokens.md` | Type scale, color roles to tones, palettes, shape scale, elevation, state opacities, spring and legacy motion |
| `../tokens/component-tokens-actions.md` | Buttons, button groups, FABs, FAB menu, icon buttons, split button |
| `../tokens/component-tokens-communication.md` | Badges, progress and loading indicators, tooltips, snackbar |
| `../tokens/component-tokens-containment.md` | Cards, dialogs, dividers, lists, menus, sheets, scrim |
| `../tokens/component-tokens-inputs.md` | Chips, checkbox, radio, switch, slider, text fields, date and time pickers |
| `../tokens/component-tokens-navigation.md` | App bars, toolbars, navigation bar, rail, drawer, tabs, search, segmented buttons |

Sources: https://m3.material.io/foundations/design-tokens/overview
