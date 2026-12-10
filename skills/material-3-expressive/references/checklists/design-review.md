# Design review checklist

Pass/fail checks for a screen, flow or mockup against M3 and M3 Expressive. Load it before you hand off a design or when asked to review one. Each check links to the rule that defines it. Report as `PASS`, `FAIL <fix>`, or `N/A`.

Contents: Hierarchy and expression · Color · Typography · Shape · Motion · Layout and adaptive · Components · States and interaction · Accessibility · Content

## Hierarchy and expression

- [ ] One primary action per screen, and it is the most prominent element (size, color, shape or position). [expressive](../foundations/expressive.md#usability-basis)
- [ ] Hierarchy is built first with color, size, spacing, placement and containment; expressive emphasis (shape morph, abstract shapes, emphasized type) comes after. [expressive](../foundations/expressive.md#usability-basis)
- [ ] Hero moments: one or two per product, at a critical moment, not on every screen. [expressive](../foundations/expressive.md#hero-moments)
- [ ] Few expressive tactics at the same time; each one helps people find or do what matters. [expressive](../foundations/expressive.md#expressive-tactics)
- [ ] Utilitarian or dense contexts use the Standard motion scheme and restrained tactics. [expressive](../foundations/expressive.md#when-not-to-be-expressive)

## Color

- [ ] Every color is a scheme role; no one-off hex values. [color](../styles/color.md#color-roles)
- [ ] Content on a fill uses the matching `on*` role (`onPrimaryContainer` on `primaryContainer`, etc.). [color](../styles/color.md#pairing-rules)
- [ ] Surface hierarchy uses `surfaceContainerLowest`…`Highest`, not tint or shadow. [color](../styles/color.md#surfaces)
- [ ] `outline` for important boundaries, `outlineVariant` for dividers and decoration. [color](../styles/color.md#color-roles)
- [ ] Error uses `error` roles only. Fixed roles are used only where color must stay the same in light and dark. [color](../styles/color.md#add-on-roles)
- [ ] Checked in light, dark, dynamic color and at medium and high contrast. [color](../styles/color.md#contrast-levels)

## Typography

- [ ] Every text style is a type scale role; roles match purpose (display / headline / title / body / label). [typography](../styles/typography.md#roles)
- [ ] Emphasized styles mark selection, key numbers and editorial moments; body copy stays baseline. [typography](../styles/typography.md#emphasized-styles)
- [ ] Line length 40-60 characters at every breakpoint. [adaptive layout](../layout/adaptive-layout.md#breakpoints)
- [ ] Layout survives 200% text size without truncating essential text. [accessibility](../foundations/accessibility.md#text-resizing)

## Shape

- [ ] Corners come from the shape scale; component shapes match their spec. [shape](../styles/shape.md#component-mapping)
- [ ] Abstract shapes (MaterialShapes) only on images, avatars, icons, indicators and decoration, never on text containers. [shape](../styles/shape.md#material-shape-library)
- [ ] Nested corners: inner radius = outer radius − padding. [shape](../styles/shape.md#customizing-corners)
- [ ] Selection or press changes shape as well as color where the component spec morphs. [actions](../components/actions.md#buttons)

## Motion

- [ ] Component motion uses springs from the motion scheme: spatial for position/size/shape, effects for color/opacity. [motion](../styles/motion.md#motion-physics-system)
- [ ] Transitions follow a named pattern (container transform, forward/backward, lateral, top-level, enter/exit). [motion](../styles/motion.md#transition-patterns)
- [ ] Reduced motion: fades replace large slides and scales; parallax and shape morph are off. [accessibility](../foundations/accessibility.md#motion-sensitivity)

## Layout and adaptive

- [ ] Designed for compact, medium and expanded at least; large and extra-large if desktop is a target. [adaptive layout](../layout/adaptive-layout.md#breakpoints)
- [ ] Margins 16dp (compact) / 24dp (medium+); 24dp spacer between panes. [adaptive layout](../layout/adaptive-layout.md#breakpoints)
- [ ] Navigation matches the window: bar (compact), rail (medium+), expanded rail instead of a drawer. [navigation](../components/navigation.md#choosing-navigation)
- [ ] Canonical layout chosen where it fits (list-detail, supporting pane, feed), with behavior per breakpoint. [adaptive layout](../layout/adaptive-layout.md#canonical-layouts)
- [ ] No interactive content across a hinge or fold; posture handled. [adaptive layout](../layout/adaptive-layout.md#foldables-and-postures)
- [ ] RTL mirrored correctly (directional icons, navigation, progress) and media controls not mirrored. [adaptive layout](../layout/adaptive-layout.md#bidirectionality-rtl)

## Components

- [ ] No legacy component in new work (segmented buttons, drawer, bottom app bar, small FAB, assist/suggestion chips, baseline list). [index](../components/index.md#replaced-or-not-recommended-in-m3e)
- [ ] Button emphasis matches action importance: filled > tonal > elevated/outlined > text. [actions](../components/actions.md#all-buttons-chooser)
- [ ] Each component uses a variant and size that exist in its spec. [index](../components/index.md#catalog)
- [ ] Loading vs progress chosen correctly. [communication](../components/communication.md#choosing-loading-vs-progress)

## States and interaction

- [ ] Every interactive element shows enabled, hover, focus, pressed, disabled (and selected/dragged where relevant). [interaction](../foundations/interaction.md#states)
- [ ] State layers use the system opacities (hover 0.08, focus 0.10, pressed 0.10, dragged 0.16; disabled content 0.38). [interaction](../foundations/interaction.md#state-layers)
- [ ] Visible focus indicator for keyboard focus. [interaction](../foundations/interaction.md#focus-indicators)

## Accessibility

- [ ] Contrast: 4.5:1 small text, 3:1 large text, icons and meaningful non-text UI. [accessibility](../foundations/accessibility.md#color-contrast)
- [ ] Touch targets ≥ 48 × 48dp (pointer ≥ 44 × 44dp), ≥ 8dp apart. [accessibility](../foundations/accessibility.md#target-sizes)
- [ ] State is never shown by color alone. [accessibility](../foundations/accessibility.md#color-contrast)
- [ ] Icon-only controls have labels; toggles announce state; reading and focus order follow the visual order. [accessibility](../foundations/accessibility.md#labels-and-screen-readers)

## Content

- [ ] Labels are short, sentence case, verb-first for actions. [content](../foundations/content-writing.md#word-choice)
- [ ] Images that carry meaning have alt text; decorative images are marked decorative. [content](../foundations/content-writing.md#alt-text)
- [ ] Truncation never hides essential information. [content](../foundations/content-writing.md#text-resizing-and-truncation)
