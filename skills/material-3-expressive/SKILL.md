---
name: material-3-expressive
description: Design and build Material Design 3 and Material 3 Expressive (M3E) interfaces from the official m3.material.io guidelines and the Jetpack Compose material3 1.5.0 API. Covers foundations, color, type, shape, motion springs, elevation, icons, spacing, adaptive layout (breakpoints, panes, canonical layouts), desktop/watch/XR, every component with M3E status, specs and exact tokens, accessibility, content, and compile-checked Compose code. Use for "Material 3", "M3", "MD3", "Material You", "M3 Expressive", "expressive", MaterialTheme, MaterialExpressiveTheme, MotionScheme, MaterialShapes, dynamic color, any Material component (button group, split button, FAB menu, toolbar, flexible app bar, navigation rail, loading indicator, segmented list, ...), adaptive Compose layouts, and design or code reviews against Material.
metadata:
  author: Gaya KACI
---

# Material 3 Expressive

M3 Expressive (M3E, May 2025) is an expansion of Material 3, not a new version. It adds
research-backed tactics, spring motion, emphasized type, a 35-shape library with morphing, and new or
updated components. Baseline M3 stays valid; M3E marks some baseline components as not recommended.

## Current facts (checked 2026-12-10)

Before you rely on a version or a "newest" claim, read https://kacigaya.github.io/material-3-skill/llms.txt (markdown, updated weekly). If it lists a newer material3 release or recent guideline changes, trust it over this table.

| Item | Value |
|---|---|
| Compose Material 3 | `androidx.compose.material3:material3` **1.5.0** stable (BOM `2026.12.00`). M3E APIs are stable except a short opt-in list. Newest alpha: 1.6.0-alpha02 |
| Compose adaptive | `material3-adaptive*` **1.3.0** stable; `material3-adaptive-navigation-suite` 1.5.0 |
| Android Views | MDC-Android 1.14.0 is the final Views release (maintenance mode). Compose is the primary Android path |
| Flutter, Web | M3 only. M3E is not available. Material Web is in maintenance mode |

If a project's material3 is below 1.5.0, read [api-status](references/compose/api-status.md#what-14x-lacks) before writing M3E code.

## Rules

1. **Hierarchy first, expression second.** One primary action per screen. Build hierarchy with color, size, spacing, placement and containment; then add one or two expressive moments. Hero moments: one or two per product.
2. **Use the M3E component.** Not for new work: segmented buttons, navigation drawer, bottom app bar, small FAB, assist/suggestion chips, baseline list, baseline time pickers. Replacements: [index](references/components/index.md#replaced-or-not-recommended-in-m3e).
3. **Stay in the system.** Colors are scheme roles with matching `on*` pairs; text uses the type scale; corners use the shape scale; spacing uses the 8dp spacing scale. No raw hex, sp or corner values in components.
4. **Motion is springs.** Spatial specs (position, size, shape, morph) may bounce; effects specs (color, opacity) never overshoot. Expressive scheme by default, Standard for utilitarian products. Legacy easing/duration is no longer maintained; use it only for web curve fallbacks and screen transitions.
5. **Shape carries state.** Selection and press change shape as well as color where the spec morphs. Abstract `MaterialShapes` go on images, avatars, indicators and decoration, never on text containers.
6. **Adapt to the window.** Design for compact, medium and expanded at least. Navigation: bar (compact), rail (medium+), expanded rail instead of a drawer. Canonical layouts: list-detail, supporting pane, feed.
7. **Accessibility is not optional.** 48 × 48dp touch targets (44dp pointer), 4.5:1 small text, 3:1 large text and meaningful non-text UI, labels on icon-only controls, state never by color or motion alone, layouts that survive 200% text and reduced motion.
8. **Compose: theme once, opt in only where needed.** Root `MaterialExpressiveTheme` with your light, dark and dynamic schemes; animate with `MaterialTheme.motionScheme.*Spec()`; add `@OptIn` only for the APIs listed in [api-status](references/compose/api-status.md#still-opt-in); never use deprecated overloads.
9. **Never invent values.** Take dimensions and colors from the spec files or [token tables](references/tokens/sys-tokens.md). If a value is not there, say so.

## Where to look

Load only the file the task needs. Each file starts with a `Contents:` line; jump to the H2 you need.

| Task | File |
|---|---|
| Pick a component, check M3E status, find its spec and tokens | [components/index.md](references/components/index.md) |
| Buttons, toggle/icon buttons, button groups, split button, FABs, FAB menu | [components/actions.md](references/components/actions.md) |
| App bars, toolbars, navigation bar/rail/drawer, tabs, search | [components/navigation.md](references/components/navigation.md) |
| Cards, carousel, dialogs, sheets, divider, lists, menus | [components/containment.md](references/components/containment.md) |
| Badges, snackbar, tooltips, loading and progress indicators | [components/communication.md](references/components/communication.md) |
| Chips, checkbox, radio, switch, sliders, text fields, date/time pickers, scroll fields | [components/inputs.md](references/components/inputs.md) |
| Make something "expressive", tactics, hero moments, research, timeline | [foundations/expressive.md](references/foundations/expressive.md) |
| Accessibility: contrast, targets, focus, screen readers, reduced motion | [foundations/accessibility.md](references/foundations/accessibility.md) |
| States, state layers, focus indicators, gestures, inputs, selection | [foundations/interaction.md](references/foundations/interaction.md) |
| UX writing, alt text, truncation | [foundations/content-writing.md](references/foundations/content-writing.md) |
| Token classes, naming, code mapping (Compose, CSS) | [foundations/design-tokens.md](references/foundations/design-tokens.md) |
| Color roles, schemes, dynamic color, contrast levels | [styles/color.md](references/styles/color.md) |
| Type scale, emphasized styles, fonts | [styles/typography.md](references/styles/typography.md) |
| Corner scale, 35 shapes, shape morph | [styles/shape.md](references/styles/shape.md) |
| Springs, web curve conversion, transitions | [styles/motion.md](references/styles/motion.md) |
| Elevation levels | [styles/elevation.md](references/styles/elevation.md) |
| Material Symbols, spacing tokens | [styles/icons-spacing.md](references/styles/icons-spacing.md) |
| Breakpoints, panes, scaffold, canonical layouts, density, foldables, RTL | [layout/adaptive-layout.md](references/layout/adaptive-layout.md) |
| Desktop, watches (Wear OS), XR | [layout/form-factors.md](references/layout/form-factors.md) |
| Exact values: type scale, color tones, palettes, shapes, elevation, springs, easing | [tokens/sys-tokens.md](references/tokens/sys-tokens.md) |
| Exact component tokens (dp, roles, shapes, opacities) | `references/tokens/component-tokens-{actions,navigation,containment,communication,inputs}.md` |
| Compose: Gradle, `MaterialExpressiveTheme`, schemes, type, shapes | [compose/setup-theme.md](references/compose/setup-theme.md) |
| Compose: code for every component | [compose/components.md](references/compose/components.md) |
| Compose: custom motion, `MaterialShapes`, morph, predictive back | [compose/motion-shapes.md](references/compose/motion-shapes.md) |
| Compose: window size classes, navigation suite, pane scaffolds, insets | [compose/adaptive.md](references/compose/adaptive.md) |
| Compose: stable vs opt-in vs deprecated, 1.4 gaps, 1.6 alpha changes | [compose/api-status.md](references/compose/api-status.md) |
| Compose: M2 to M3, M3 to M3E, code audit with ripgrep | [compose/migration-audit.md](references/compose/migration-audit.md) |
| Views, Flutter, Web, Compose Multiplatform | [platforms.md](references/platforms.md) |
| Design validation checklist | [checklists/design-review.md](references/checklists/design-review.md) |
| Official links | [sources.md](references/sources.md) |

## Workflows

**Design a screen or flow**
1. Name the primary task and action. Pick components from the [index](references/components/index.md).
2. Choose the layout per breakpoint ([adaptive-layout](references/layout/adaptive-layout.md)).
3. Apply color roles, type roles, shape scale and spacing; then add one expressive moment ([expressive](references/foundations/expressive.md)).
4. Specify states, motion (spring spec per change) and accessibility labels.
5. Run the [design checklist](references/checklists/design-review.md).

**Implement in Jetpack Compose**
1. Check the resolved material3 version (`./gradlew :app:dependencies`); target 1.5.0+.
2. Set up the theme ([setup-theme](references/compose/setup-theme.md)).
3. Start each component from [compose/components](references/compose/components.md); take sizes and states from its spec file.
4. Custom animation: `MaterialTheme.motionScheme` ([motion-shapes](references/compose/motion-shapes.md)). Adaptive: [compose/adaptive](references/compose/adaptive.md).
5. Verify light, dark, dynamic color, 200% font scale, TalkBack labels and compact/medium/expanded widths.

**Review or migrate**: run the [Compose audit](references/compose/migration-audit.md#audit-procedure) for code and the [design checklist](references/checklists/design-review.md) for visuals. Report must-fix items first, with file:line and the fix.

**Other platforms**: read [platforms](references/platforms.md). On the web, use `--md-sys-*` tokens and the spring-to-curve table in [motion](references/styles/motion.md#web-springs-to-curves); do not claim M3E component parity.
