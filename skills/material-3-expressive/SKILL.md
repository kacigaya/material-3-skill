---
name: material-3-expressive
description: Design and build Material 3 and Material 3 Expressive (M3E) UIs from m3.material.io and the Compose material3 1.5.0 API. Covers color, type, shape, motion springs, adaptive layout, desktop, Wear OS and XR, every component with specs and tokens, accessibility, and compile-checked Compose code. Use for Material 3, M3, MD3, Material You, M3 Expressive, MaterialExpressiveTheme, MotionScheme, MaterialShapes, dynamic color, any Material component (button group, split button, FAB menu, toolbar, flexible app bar, navigation rail, loading indicator, segmented list, ...), and design or code reviews against Material.
metadata:
  author: Gaya KACI
---

# Material 3 Expressive

M3 Expressive (M3E, May 2025) extends Material 3; it is not a new version. It adds spring motion, emphasized type, a 35-shape library with morphing, and new or updated components. Baseline M3 stays valid, but M3E marks some baseline components as not recommended.

## Current facts (checked 2026-12-10)

Before you rely on a version, read https://kacigaya.github.io/material-3-skill/llms.txt (updated weekly). If it lists a newer release or guideline change, trust it over this table.

| Item | Value |
|---|---|
| Compose Material 3 | `material3` **1.5.0** stable (BOM `2026.12.00`); M3E stable except a short opt-in list. Newest alpha: 1.6.0-alpha03 (2026-12-16) |
| Compose adaptive | `material3-adaptive*` **1.3.0**; `material3-adaptive-navigation-suite` 1.5.0 |
| Android Views | MDC-Android 1.14.0 is the final, maintenance-mode Views release. Use Compose |
| Flutter, Web | M3 only, no M3E. Material Web is in maintenance mode |

Below material3 1.5.0, read [api-status](references/compose/api-status.md#what-14x-lacks) before writing M3E code.

## Rules

1. **Hierarchy first.** One primary action per screen, built with color, size, spacing, placement and containment. Then add one or two expressive moments; one or two hero moments per product.
2. **Use the M3E component.** Not for new work: segmented buttons, navigation drawer, bottom app bar, small FAB, assist/suggestion chips, baseline list, baseline time pickers ([replacements](references/components/index.md#replaced-or-not-recommended-in-m3e)).
3. **Stay in the system.** Scheme color roles with `on*` pairs, type scale, shape scale, 8dp spacing scale. No raw hex, sp or corner values.
4. **Motion is springs.** Spatial specs (position, size, shape) may bounce; effects specs (color, opacity) never overshoot. Expressive scheme by default, Standard for utilitarian products. Legacy easing/duration: only web fallbacks and screen transitions.
5. **Shape carries state.** Where the spec morphs, selection and press change shape as well as color. Abstract `MaterialShapes` go on images, avatars, indicators and decoration, never on text containers.
6. **Adapt to the window.** Support compact, medium and expanded. Navigation bar (compact), rail (medium+), expanded rail instead of a drawer. Canonical layouts: list-detail, supporting pane, feed.
7. **Accessibility.** 48dp targets (44dp pointer), contrast 4.5:1 small text and 3:1 large text and meaningful non-text UI, labels on icon-only controls, state never by color or motion alone, support 200% text and reduced motion.
8. **Compose.** Root `MaterialExpressiveTheme` with light, dark and dynamic schemes; animate with `MaterialTheme.motionScheme.*Spec()`; `@OptIn` only for [still-opt-in APIs](references/compose/api-status.md#still-opt-in); no deprecated overloads.
9. **Never invent values.** Take them from the spec files or [token tables](references/tokens/sys-tokens.md). If a value is missing, say so.

## Where to look

Load only the file the task needs; each starts with a `Contents:` line listing its H2s. Paths are under `references/`.

| Task | File |
|---|---|
| Pick a component, M3E status, spec and token links | [components/index.md](references/components/index.md) |
| Buttons, icon/toggle buttons, button groups, split button, FABs, FAB menu | [components/actions.md](references/components/actions.md) |
| App bars, toolbars, navigation bar/rail/drawer, tabs, search | [components/navigation.md](references/components/navigation.md) |
| Cards, carousel, dialogs, sheets, divider, lists, menus | [components/containment.md](references/components/containment.md) |
| Badges, snackbar, tooltips, loading and progress indicators | [components/communication.md](references/components/communication.md) |
| Chips, checkbox, radio, switch, sliders, text fields, pickers, scroll fields | [components/inputs.md](references/components/inputs.md) |
| Expressive tactics, hero moments, research, timeline | [foundations/expressive.md](references/foundations/expressive.md) |
| Contrast, targets, focus, screen readers, reduced motion | [foundations/accessibility.md](references/foundations/accessibility.md) |
| States, state layers, focus indicators, gestures, selection | [foundations/interaction.md](references/foundations/interaction.md) |
| UX writing, alt text, truncation | [foundations/content-writing.md](references/foundations/content-writing.md) |
| Token classes, naming, Compose/CSS mapping | [foundations/design-tokens.md](references/foundations/design-tokens.md) |
| Color roles, schemes, dynamic color, contrast levels | [styles/color.md](references/styles/color.md) |
| Type scale, emphasized styles, fonts | [styles/typography.md](references/styles/typography.md) |
| Corner scale, 35 shapes, shape morph | [styles/shape.md](references/styles/shape.md) |
| Springs, web curve conversion, transitions | [styles/motion.md](references/styles/motion.md) |
| Elevation levels | [styles/elevation.md](references/styles/elevation.md) |
| Material Symbols, spacing tokens | [styles/icons-spacing.md](references/styles/icons-spacing.md) |
| Breakpoints, panes, canonical layouts, density, foldables, RTL | [layout/adaptive-layout.md](references/layout/adaptive-layout.md) |
| Desktop, Wear OS, XR | [layout/form-factors.md](references/layout/form-factors.md) |
| Exact system values: type, color tones, palettes, shapes, elevation, springs, easing | [tokens/sys-tokens.md](references/tokens/sys-tokens.md) |
| Exact component tokens | `tokens/component-tokens-{actions,navigation,containment,communication,inputs}.md` |
| Compose: Gradle, theme, schemes, type, shapes | [compose/setup-theme.md](references/compose/setup-theme.md) |
| Compose: code for every component | [compose/components.md](references/compose/components.md) |
| Compose: custom motion, `MaterialShapes`, morph, predictive back | [compose/motion-shapes.md](references/compose/motion-shapes.md) |
| Compose: window size classes, navigation suite, pane scaffolds, insets | [compose/adaptive.md](references/compose/adaptive.md) |
| Compose: stable, opt-in, deprecated, 1.4 gaps, 1.6 alpha | [compose/api-status.md](references/compose/api-status.md) |
| Compose: M2 to M3, M3 to M3E, ripgrep audit | [compose/migration-audit.md](references/compose/migration-audit.md) |
| Views, Flutter, Web, Compose Multiplatform | [platforms.md](references/platforms.md) |
| Design checklist | [checklists/design-review.md](references/checklists/design-review.md) |
| Official links | [sources.md](references/sources.md) |

## Workflows

- **Design:** name the primary task and action, pick components, choose the layout per breakpoint, apply the rules, add one expressive moment, specify states, springs and labels, then run the [design checklist](references/checklists/design-review.md).
- **Compose:** check the resolved material3 (`./gradlew :app:dependencies`), set up the theme, start each component from [compose/components](references/compose/components.md) with sizes from its spec file. Verify light, dark, dynamic color, 200% font scale, TalkBack and compact/medium/expanded widths.
- **Review or migrate:** run the [Compose audit](references/compose/migration-audit.md#audit-procedure) and the design checklist. Report must-fix items first, with file:line and the fix.
- **Other platforms:** read [platforms](references/platforms.md). On the web, use `--md-sys-*` tokens and the [spring-to-curve table](references/styles/motion.md#web-springs-to-curves); do not claim M3E component parity.
