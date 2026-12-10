# Elevation

Elevation levels, tonal vs shadow depiction, scrims, component resting levels and the surface tint deprecation. Load it when you layer surfaces or add shadows. Surface roles: `color.md#surfaces`.

Contents: Levels · Depicting elevation · Component levels · Applying elevation

## Levels

Elevation is the z-axis distance between surfaces, in dp. Tokens carry no shadow or color; each platform renders them.

| Level | dp | Use |
|---|---|---|
| 0 | 0 | resting |
| 1 | 1 | resting |
| 2 | 3 | resting |
| 3 | 6 | resting (highest resting level) |
| 4 | 8 | interaction only (hover, dragged) |
| 5 | 12 | interaction only |

- Token: `md.sys.elevation.level0`..`level5`.
- **Surface tint color is deprecated.** Use elevation level tokens and surface container roles instead. Compose still applies `surfaceTint` when a `Surface` with `color = colorScheme.surface` gets `tonalElevation`; other colors ignore it.
- Differences from M2: shadows only where needed (not on every level), new color mappings that work with dynamic color, levels instead of raw dp.

Sources: https://m3.material.io/styles/elevation/overview · https://m3.material.io/styles/elevation/applying-elevation · https://m3.material.io/styles/elevation/tokens

## Depicting elevation

A surface must show edges, overlap and distance. Three methods:

| Method | When |
|---|---|
| Tonal difference (default in M3) | Separate regions with different surface roles (nav bar vs body, app bar vs list). Overlapping containers need different roles. |
| Shadow | Protect elements on busy or patterned backgrounds; encourage interaction (lift on focus, selection, swipe). Small sharp = close; large soft = far. |
| Scrim | Behind modals and expanded navigation to focus attention. `scrim` role at 32% opacity. |

- Use few levels. Fewer levels direct attention better.
- Interactive edges must meet accessible contrast against the surface beneath.
- Don't use surface colors with insufficient contrast between layers.

Sources: https://m3.material.io/styles/elevation/applying-elevation

## Component levels

Resting levels from the spec tokens page:

| Level | Components |
|---|---|
| 3 (6dp) | date pickers, modal dialogs, extended FAB, FAB, FAB menu close button, search, time pickers |
| 2 (3dp) | app bar (scrolled), menu, navigation bar, rich tooltip, toolbar |
| 1 (1dp) | banner, modal bottom sheet, elevated button, elevated card, elevated chips, modal navigation drawer, modal side sheet |
| 0 (0dp) | app bar (not scrolled), filled/tonal/outlined buttons, button groups, filled and outlined cards, carousel, chips, full-screen dialog, FAB and extended FAB in a nav rail, FAB menu list items, icon buttons, list, navigation rail, segmented button, docked side sheet, slider, split button, tabs |

- Compose 1.5.0 tokens also give snackbar Level3 and dialog Level3; see `../tokens/component-tokens-*.md`.
- Most hover/focus changes raise elevation by one level (FAB 3 -> 4 on hover). All Material buttons rise one level on hover. Dragged items use level 4 (8dp).

Sources: https://m3.material.io/styles/elevation/tokens · https://m3.material.io/styles/elevation/overview

## Applying elevation

- Keep default component elevation. Change elevation only in response to system events or user interaction, consistently across similar elements.
- Prefer tonal separation with surface container roles. Add a shadow only for protection or interaction cues.
- Never use levels 4-5 as resting levels.
- Compose: `Surface(tonalElevation = ..., shadowElevation = ...)`; component `elevation` parameters (e.g. `CardDefaults.elevatedCardElevation()`) already follow the tokens.

Sources: https://m3.material.io/styles/elevation/overview · https://m3.material.io/styles/elevation/applying-elevation
