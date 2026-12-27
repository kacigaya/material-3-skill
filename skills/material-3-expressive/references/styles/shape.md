# Shape

Corner radius scale, component shape mapping, the 35 Material shapes, shape morph and shape principles. Load it when you set corners, pick an abstract shape or plan a morph. Compose code: `../compose/`.

Contents: Corner radius scale · Component mapping · Customizing corners · Material shape library · Shape morph · Principles

## Corner radius scale

Ten styles named for roundness (M2 used three levels based on component size).

| Style | dp | Token | Compose `MaterialTheme.shapes.*` | Status |
|---|---|---|---|---|
| None | 0 | `md.sys.shape.corner.none` | `RectangleShape` | |
| Extra small | 4 | `.extra-small` | `extraSmall` | |
| Small | 8 | `.small` | `small` | |
| Medium | 12 | `.medium` | `medium` | |
| Large | 16 | `.large` | `large` | |
| Large increased | 20 | `.large-increased` | `largeIncreased` | M3E new |
| Extra large | 28 | `.extra-large` | `extraLarge` | |
| Extra large increased | 32 | `.extra-large-increased` | `extraLargeIncreased` | M3E new |
| Extra extra large | 48 | `.extra-extra-large` | `extraExtraLarge` | M3E new |
| Full | fully rounded | `.full` | `CircleShape` | M3E updated: now "full", was 50% of component size |

- Partial-corner tokens: extra-small-top, large-top, large-start, large-end, extra-large-top (values: `../tokens/sys-tokens.md`).
- Symmetric shapes use one value for all corners. Asymmetric shapes (corner-value tokens per corner) use the same scale.
- Inner corners: grouped items (menus, split buttons, connected button groups) use smaller inner corners. Inner-corner component tokens always map to individual corner tokens.

Sources: https://m3.material.io/styles/shape/corner-radius-scale · https://m3.material.io/styles/shape/overview-principles

## Component mapping

Defaults from Compose 1.5.0 component tokens (`../tokens/component-tokens-*.md`).

| Style | Components |
|---|---|
| None | top app bars, bottom app bar, docked toolbar, navigation bar, navigation rail, tabs, full-screen search view, list item container (non-expressive) |
| Extra small (4) | menu, outlined text field (baseline), plain tooltip, snackbar, segmented menu items, expressive list item container |
| Extra small top | filled text field (baseline) |
| Small (8) | baseline chips, time-picker period selector |
| Medium (12) | cards (filled, elevated, outlined), M3E text fields (page says 16dp), unselected M3E filter and input chips, small FAB, rich tooltip, square XS/S buttons |
| Large (16) | FAB, small extended FAB, expanded list, square M button |
| Large increased (20) | medium FAB and medium extended FAB |
| Large end | modal navigation drawer |
| Extra large (28) | dialogs, date and time pickers, large FAB, large extended FAB, docked search view, square L/XL buttons |
| Extra large top | bottom sheet |
| Full | selected M3E filter and input chips, buttons (round default), icon buttons, split buttons, floating toolbar, search bar, badges, sliders, switches, nav indicators, loading indicator |

- Buttons and icon buttons have round (Full) and square shapes per size. Pressed buttons morph to a smaller corner (XS/S: Small, M: Medium, L/XL: Large). See `../components/`.

Sources: https://m3.material.io/styles/shape/corner-radius-scale

## Customizing corners

- Use the scale consistently. Customize for hero moments or custom components.
- **Style change**: resize a style (e.g. medium). Every component mapped to it changes unless overridden.
- **Component change**: remap one component to another style (e.g. buttons from full to small or medium).
- **Cut corners**: the style family can switch from rounded to cut. Add padding in dense components; cut corners clip more content than rounded.
- Don't apply large or full corners to information-dense components such as cards.
- Do make shapes rounder for variety, or switch between square and fully rounded for surprise.
- **Optical roundness** for nested shapes: inner radius = outer radius - padding (48dp - 14dp = 34dp). Don't reuse the outer radius on the inner object.

Sources: https://m3.material.io/styles/shape/corner-radius-scale

## Material shape library

M3E new: 35 abstract shapes with built-in morphing (Figma Design Kit and Jetpack Compose; Android Views also listed as available).

Compose names (`MaterialShapes.*`, `RoundedPolygon`, `@ExperimentalMaterial3ExpressiveApi`; convert with `toShape()`):

| Group | Names |
|---|---|
| Basic | Circle, Square, Slanted, Arch, Fan, Arrow, SemiCircle, Oval, Pill, Triangle, Diamond, ClamShell, Pentagon, Gem |
| Sun and cookie | Sunny, VerySunny, Cookie4Sided, Cookie6Sided, Cookie7Sided, Cookie9Sided, Cookie12Sided |
| Organic | Ghostish, Clover4Leaf, Clover8Leaf, Flower, Puffy, PuffyDiamond, Bun, Heart |
| Burst | Burst, SoftBurst, Boom, SoftBoom |
| Pixel | PixelCircle, PixelTriangle |

Any other name does not exist in `MaterialShapes`.

- Use library shapes mostly for visual elements: image crops, avatar masks, decorative graphics, non-interactive art.
- Avoid unconventional shapes on text-heavy containers.
- Use them sparingly, for emphasis and delight. Shapes with no clear reason add clutter.

Sources: https://m3.material.io/styles/shape/overview-principles · https://m3.material.io/styles/shape/corner-radius-scale

## Shape morph

- All library shapes can morph into each other.
- Material uses morph in the standard button group (interaction) and the loading indicator (progress).
- Use morph to communicate: interaction states (button selected), actions in progress (typing, loading), environment changes (sound, temperature, time of day). Consider tap, swipe, scroll, release, long press.
- Morph uses the expressive motion scheme by default; switch to standard if needed. Drive it with a spatial spring (`motion.md`).
- Platform: Android via the Compose shapes API. Web: not available.
- Reduced motion on: disable decorative shape morphing.

Sources: https://m3.material.io/styles/shape/shape-morph · https://m3.material.io/styles/shape/overview-principles · https://m3.material.io/styles/motion/transitions/applying-transitions

## Principles

- **Shape and type in harmony**: M3 shapes echo typography roundness; use them together.
- **Embrace tension**: contrast square and round shapes to signal state, draw attention or add memorability.
- **Versatile, not semantic**: don't assign one meaning to one shape. A wavy line is not a strict progress symbol and may appear elsewhere (button containers).
- **Use abstract shapes sparingly**: never trade clarity for decoration.
- **Aesthetic moments**: decorative uses are the most flexible.
- **2.5D**: apply different motion and shape per layer to suggest depth.
- Rectangular shapes are fully rounded in all corners by default; adjust single corners for asymmetry.

Sources: https://m3.material.io/styles/shape/overview-principles
