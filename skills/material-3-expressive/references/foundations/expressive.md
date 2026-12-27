# M3 Expressive

What M3 Expressive is, its research, tactics, hero moments, limits, motion theming, platform status, and a dated timeline. Load it before you make a screen "expressive" or review one.

Contents: What it is · Platform status · Usability basis · Expressive tactics · Hero moments · Worked example: Aura · When not to be expressive · Motion theming · Parametric prototyping · What's new at I/O 2026 · What changed

## What it is

- M3 Expressive (M3E) is an expansion of Material 3: "a set of new features, updated components, and design tactics for creating emotionally impactful UX."
- It is not a new version. M3 is not deprecated, and there is no "M4".
- Launched May 13, 2025. It is the most researched Material update since Material launched in 2014.
- Research: 46 studies with more than 18,000 participants. Top findings:
  - People of all ages prefer expressive designs.
  - Expressive designs score higher on playfulness, energy, creativity, and friendliness.
  - Users are more likely to switch to products that use M3E components and techniques.
  - Participants spotted key UI elements up to 4x faster on expressive screens (eye tracking and focus group research).
- Test each expressive choice: does it help people find and do what matters on this screen?

| Addition | What it adds | Detail file |
|---|---|---|
| Expressive components | 20+ new or updated components: more sizes, shapes, configuration, emphasized text (get-started page says 15) | `../components/` |
| Motion physics | Spring-based motion scheme, Expressive or Standard, customizable | `../styles/motion.md` |
| Emphasized typography | Emphasized styles in the type scale, for editorial moments and key actions | `../styles/typography.md` |
| Shape library | 35 shapes with built-in shape morph, for image crops, avatars, loading indicators, progress | `../styles/shape.md` |
| Vibrant color | Wider color range to sharpen hierarchy and clarify key actions | `../styles/color.md` |

- New: button groups, FAB menu, loading indicator, scroll fields, split buttons, toolbars.
- Updated: app bars, chips, common buttons, extended FABs, FABs, icon buttons, lists, menus, navigation bar, navigation rail, progress indicators, search, sliders, text fields, time pickers.
- 14 of these shipped at launch. Added later: lists, menus, search, text fields, chips, time pickers, scroll fields.

Sources: https://m3.material.io/blog/building-with-m3-expressive · https://m3.material.io/blog/2026-wrapped · https://m3.material.io/get-started · https://m3.material.io/

## Platform status

| Platform | M3E status (Dec 2026) |
|---|---|
| Jetpack Compose | Recommended. Compose Material 3 1.5.0 is stable (Nov 18, 2026). M3 core and Expressive APIs are stable. Some APIs stay experimental: see `../compose/`. |
| Android Views (MDC-Android) | Material Views 1.14.0 (May 2026) brings M3E themes, the expressive list, the emphasized type scale, and expressive styles for 11 components. It is the final stable Views release. Maintenance mode: critical fixes only. |
| Flutter | M3 only. "M3 Expressive is not available on Flutter." |
| Web | Material Web is in maintenance mode. "Material 3 Expressive is not implemented on Web." |

- Compose Material 2 (`androidx.compose.material`) is deprecated. Migrate to Material 3.

Sources: https://m3.material.io/develop · https://m3.material.io/blog/material-is-compose-first · https://m3.material.io/blog/compose-material-3-is-stable · https://m3.material.io/develop/flutter · https://m3.material.io/develop/web

## Usability basis

- Usability (Nielsen Norman Group) has five aspects: efficiency, errors (fewer, easy to fix), learnability, memorability, satisfaction.
- Accessibility serves people with disabilities (perceivable, operable, understandable, robust). Usability makes products intuitive for everyone. Do both: see `accessibility.md`.
- Rank goals first:
  - Primary goals: main tasks, such as starting a process or making a decision. They get the strongest emphasis.
  - Secondary and tertiary goals: useful but not required, such as statuses or settings.
- To lead people to the primary goal and keep other goals discoverable:
  - Build a strong visual hierarchy with size, color, and other tactics.
  - Keep one primary task per page. Use empty space to focus attention.
  - Make core actions recognizable and easy to reach, for example large buttons for the most frequent actions.
  - Don't use too many expressive tactics at the same time.
- Order of work: first build hierarchy (color, size, spacing, placement, containment). Then add unique emphasis to celebrate success or progress (illustrations, scale, shapes, shape morph).

Sources: https://m3.material.io/foundations/usability/overview

## Expressive tactics

Each tactic is one axis of expression. You don't need to combine all of them.

| Tactic | Do | Caution |
|---|---|---|
| Shape variety | Mix classic and abstract shapes and radii. Break the surrounding shape style to draw attention to one element. Use shapes to mask images, fill space, and set tone. | Smaller shapes can make essential actions look less important. |
| Shape morph | Any library shape can morph into another. Use morph for states (selected, tap, swipe, long press) and actions in progress. | Turn off decorative morphing when reduced motion is on. |
| Rich color | Mix primary, secondary, and tertiary roles on key elements. Build hierarchy with surface tones. Prefer contrasting hues (for example, purple and green) over similar ones. | Without contrast, elements blend together. Always meet contrast rules. |
| Typography | Use emphasized styles for headlines and key actions. Largest text signals the primary action; smaller text, secondary. Same style groups similar content. | |
| Containment | Group related content in subtle containers. Give the key group the most space and the brightest surface. | Ungrouped information blends together. |
| Size | Make the main call to action the largest element. Larger key actions cut errors and raise efficiency. | Too many large, equally prominent elements remove the focal point. |
| Motion | Use spring motion, shape morph, and micro-animations to make interactions feel alive. | Use motion sparingly: it can distract. |
| Component flexibility | Shift components and controls to fit the context. Adapt to foldables and large screens with canonical layouts. | |

Sources: https://m3.material.io/blog/building-with-m3-expressive · https://m3.material.io/foundations/usability/overview

## Hero moments

- A hero moment combines several tactics to break from uniform design. It makes a stand-alone statement or frames essential information in an editorial way.
- Hero moments are brief, delightful, surprising, and unexpected.
- Use one or two hero moments in the whole product. More overwhelm or distract.
- Pick a hero moment with two questions:
  - Is this interaction emotionally impactful?
  - Is this a key interaction in the product?
- Use the Expressive motion scheme for hero moments and key interactions.

Sources: https://m3.material.io/blog/building-with-m3-expressive · https://m3.material.io/blog/m3-expressive-motion-theming

## Worked example: Aura

Google's conceptual breathing app shows emphasis dropping with goal level.

| Screen | Goal | Tactics | Components |
|---|---|---|---|
| Start session | Primary | Extra large Start button, primary color on light background, low on screen for reach, larger label, generous space. Settings in secondary color and subtle containers. | XL button, button groups, switch, nav bar |
| Session | Hero | Large "flower"/"sunny" shape expands and contracts with spring tokens; yellow on inhale; huge countdown; small pause/stop at bottom; nav bar hidden. | Large buttons in a group, shapes, emphasized type |
| Report | Secondary | Fewer tactics: metrics in flower shapes of decreasing size lead to Finish. | Medium button, shapes, emphasized type |
| Progress | Tertiary | Subtle: key data in primary role, secondary-role accents on completed days. | App bar, progress indicator, medium button, nav bar |

- Keep one focal point. Make supporting controls clear but less prominent. Group settings.
- Use different color roles for actions and data, not primary and primary container for everything.
- Use uniform shapes and even spacing. Don't overlap shapes.
- Keep text spacing stable while a hero shape animates.
- Iterate: version 1 (no containment, similar sizes, mixed colors) tested as cluttered.

Sources: https://m3.material.io/foundations/usability/applying-m-3-expressive

## When not to be expressive

- Secondary and tertiary screens: use fewer, subtler tactics to reduce cognitive load.
- Utilitarian products: use the Standard motion scheme.
- More than one or two hero moments: cut back.
- Several tactics on one element at once: pick the ones that build hierarchy.
- Reduced motion setting on: use subtle fades. Turn off parallax and shape morphing.
- Contrast: never trade accessible contrast for vibrancy. Dynamic color roles give accessible pairs by default.

Sources: https://m3.material.io/foundations/usability/overview · https://m3.material.io/styles/motion/transitions/applying-transitions · https://m3.material.io/blog/m3-expressive-motion-theming

## Motion theming

Facts from the motion physics post (May 20, 2025). Tokens and APIs: `../styles/motion.md`, `../tokens/sys-tokens.md`.

- Motion is a theme subsystem. Define it once; components inherit it.
- Springs (damping and stiffness) replace fixed easing and duration, so animations retarget with their current velocity when interrupted.
- Speeds are device-relative: "fast" is always faster than "default", but exact values differ on watch, phone, and tablet.

| Choice | Options | Use |
|---|---|---|
| Scheme | Expressive | Recommended default. Overshoots and bounces. Hero moments and key interactions. |
| | Standard | Small bounce, functional. Utilitarian products. |
| Spec type | Spatial | Position, orientation, size, shape. May overshoot. |
| | Effects | Color and opacity. No overshoot. |
| Speed | Fast | Small components (switch, button) |
| | Default | Partial-screen motion (bottom sheet, expanded rail) |
| | Slow | Full-screen motion |

- Compose: `MaterialExpressiveTheme` defaults to `MotionScheme.expressive()`. `MaterialTheme` defaults to `MotionScheme.standard()`.
- Custom components: read `MaterialTheme.motionScheme.defaultSpatialSpec()` / `defaultEffectsSpec()` (and fast/slow variants) instead of `tween()`.
- A custom `MotionScheme` overrides the six specs (default/fast/slow x spatial/effects).
- Transition patterns still use the legacy easing and duration system; they will move to motion physics later.

```kotlin-fragment
val scale by animateFloatAsState(
    targetValue = if (pressed) 1.2f else 1f,
    animationSpec = MaterialTheme.motionScheme.fastSpatialSpec(),
)
```

Sources: https://m3.material.io/blog/m3-expressive-motion-theming · https://m3.material.io/styles/motion/transitions/applying-transitions

## Parametric prototyping

Blog post (Nov 16, 2026). Google designed the Expressive time picker and scroll fields this way.

- Build an interactive prototype with sliders per parameter (color range, padding, corner radius, type size) instead of static frames.
- Worth it for complex components (time pickers, toolbars, tabs) and old-vs-new comparisons.
- Practices: map the sweet spots and off-limits areas; add parameters as they appear; tether parameters with rules; add overlays for keylines, color tokens, and measurements; save presets as JSON; add a "randomize" button to stress-test edge cases.

Sources: https://m3.material.io/blog/enhance-your-component-designs-with-parametric-prototyping

## What's new at I/O 2026

- Expressive layout: a new layout scaffold for mobile, desktop, spatial devices, and more.
- Spacing system on an 8dp scale, built into components. Apply spacing tokens to margins, padding, and gaps. See `../layout/`.
- Form-factor guidance for watches (physics-based motion, arc text, edge-hugging containers) and XR (spatial panels, depth-based elevation).
- Expressive lists and menus.
- Expressive search and search app bar, including a contained search style.
- Material Android is Compose-first. The Compose Styles API integration is in progress. The Material adaptive library integrates Navigation3.

Sources: https://m3.material.io/blog/whats-new-at-io26 · https://m3.material.io/blog/material-is-compose-first

## What changed

Newest first. Only items that change design or implementation decisions.

| Date | Change |
|---|---|
| Nov 18, 2026 | Compose Material 3 1.5.0 stable with Compose 1.13. Expressive components, color schemes, shapes, and motion are stable. A custom brand font can apply to the whole type scale. Better focus order and keyboard support. Compose Material 2 deprecated. |
| Nov 16, 2026 | Expressive time pickers and scroll fields shown (parametric prototyping post). |
| May 19, 2026 | I/O 2026: Expressive layout scaffold, 8dp spacing system, watch and XR guidance, expressive lists, menus, and search. Material Android goes Compose-first. |
| May 2026 | Material Views 1.14.0: M3E on Views; final stable Views release; Views enters maintenance mode. |
| Sep 24, 2025 | Compose Material 3 1.4.0 stable. Expressive APIs live only in 1.5.0 alphas (from Jul 30, 2025). |
| May 20, 2025 | Motion physics for Compose: `MotionScheme`, Expressive and Standard. |
| May 13, 2025 | M3 Expressive launch: 14 components, motion physics, emphasized type, 35 shapes. Available on Compose (alpha). |
| May 13, 2024 | M2 vs M3 research (229 participants): M3 won hierarchy and utility; 65% found M2 more playful. |
| Mar 23, 2023 | Tone-based surfaces: surface container roles replace tinted elevation surfaces. |
| Oct 24, 2022 | Material 3 for Compose stable. |
| Apr-May 2022 | Material Symbols and Roboto Flex variable fonts; accessibility foundations. |
| Oct 27, 2021 | Material 3 (Material You) launch: dynamic color, Material Theme Builder. |

Sources: https://m3.material.io/develop/android/jetpack-compose · https://m3.material.io/blog/compose-material-3-is-stable · https://m3.material.io/blog/material-is-compose-first · https://developer.android.com/jetpack/androidx/releases/compose-material3 · https://m3.material.io/blog/testing-material-3 · https://m3.material.io/blog/tone-based-surface-color-m3
