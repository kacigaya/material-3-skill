# Color

How the M3 color system works, every color role with pairing rules, scheme choice (static, dynamic), contrast levels and advanced customization. Load it when you pick, map, remap or generate colors. Hex values and tones: `../tokens/sys-tokens.md`.

Contents: How the system works · Color roles · Pairing rules · Add-on roles · Surfaces · Choosing a scheme · Static schemes · Dynamic color · Scheme variants · Contrast levels · Advanced customizations · Resources

## How the system works

Pipeline (same for every scheme):

1. **Source color.** One of: user wallpaper (user-generated), in-app image (content-based), or hand-picked by a designer. Images are analyzed by quantization and one color is selected. The baseline scheme uses a hand-picked source.
2. **Algorithm.** Material Color Utilities (MCU) runs one of: user-generated algorithm, content-based algorithm (tones adjusted to match the source image), or custom colors (output closely matches the input, for brand or semantic colors).
3. **Five key colors.** Primary, Secondary, Tertiary, Neutral, Neutral variant (hue and chroma derived from the source).
4. **Tonal palettes.** One per key color, tones 0-100 in steps of 10 plus 95, 98, 99 (some palettes have more, e.g. Neutral 4, 6, 12, 17, 22, 24, 87, 92, 94, 96). Lower tone = darker. Tone 0 is black, 100 is white.
5. **Roles.** Tones are assigned to roles for light and dark theme. Example: primary = Primary40, onPrimary = Primary100 (light). Accent roles come from their palette; surface roles from Neutral.
6. **UI.** Components already map to roles, so a new source recolors the whole UI. Dark theme comes from the same role set.

HCT color space:

| Dimension | Range | Meaning |
|---|---|---|
| Hue | 0-360 (circular) | red, orange, ... violet |
| Chroma | 0 to ~120 in practice | 0 = grey; max chroma differs per hue and tone |
| Tone | 0-100 | perceived lightness; drives contrast |

- Tone distance sets contrast: tones 50 vs 98 give 3:1; 30 vs 98 give 7:1.
- Don't treat HSL lightness as HCT tone; they differ for the same perceived brightness.

Sources: https://m3.material.io/styles/color/system/overview · https://m3.material.io/styles/color/system/how-the-system-works

## Color roles

Naming terms:
- **Surface**: backgrounds and large low-emphasis areas.
- **Primary / Secondary / Tertiary**: accent roles for foreground emphasis.
- **Container**: fill for foreground elements (buttons). Never use for text or icons.
- **On-X**: text and icons on top of X.
- **Variant**: lower-emphasis alternative of its pair.

The spec counts 26 standard roles in six groups (primary, secondary, tertiary, error, surface, outline), plus optional add-on roles. Compose: `MaterialTheme.colorScheme.<role>` (lowerCamel names below).

| Role | Use | Content on it | Baseline tone light / dark |
|---|---|---|---|
| primary | Most prominent: high-emphasis buttons, active states, high-emphasis text/icons on surface | onPrimary | P40 / P80 |
| primaryContainer | Standout fill for key components (FAB) | onPrimaryContainer | P90 / P30 |
| secondary | Less prominent fills, text, icons on surface | onSecondary | S40 / S80 |
| secondaryContainer | Recessive fills: tonal buttons, nav bar active indicator | onSecondaryContainer | S90 / S30 |
| tertiary | Contrasting accents that balance primary and secondary | onTertiary | T40 / T80 |
| tertiaryContainer | Complementary fill (e.g. input fields, badges) | onTertiaryContainer | T90 / T30 |
| error | Urgent fills, icons, text (wrong password) | onError | E40 / E80 |
| errorContainer | Attention-grabbing fill | onErrorContainer | E90 / E30 |
| surface | Default background | onSurface, onSurfaceVariant | N98 / N6 |
| surfaceContainerLowest..Highest | Container fills, 5 emphasis levels (see Surfaces) | onSurface, onSurfaceVariant | N100..N90 / N4..N22 |
| onSurface | Default text and icons on any surface or surface container | - | N10 / N90 |
| onSurfaceVariant | Lower-emphasis text and icons on any surface | - | NV30 / NV80 |
| inverseSurface | Elements that contrast with surface (snackbar, plain tooltip) | inverseOnSurface | N20 / N90 |
| inversePrimary | Actionable elements (text button) on inverseSurface | - | P80 / P40 |
| outline | Important boundaries: text field outline, target edges needing 3:1 | - | NV50 / NV60 |
| outlineVariant | Decorative: dividers, card borders | - | NV80 / NV30 |
| scrim | Dims content behind modals, at 32% opacity | - | N0 / N0 |
| background / onBackground | Compose roles; baseline values equal surface / onSurface | - | N98 / N6 |

- Use primary for the single most important action per area, secondary for supporting selection states and dismissive actions, tertiary for small elements that need special emphasis without urgency (badge, notification).
- Error roles stay static in dynamic schemes. They still switch between light and dark.
- Apply tertiary at your discretion.
- **shadow**: no shadow role exists in the color role pages or in Compose `ColorScheme` 1.5.0. Shadows come from elevation (`shadowElevation`), see `elevation.md`.
- M3E light schemes: `expressiveLightColorScheme()` (Compose 1.5.0, default of `MaterialExpressiveTheme`) sets onPrimaryContainer, onSecondaryContainer, onTertiaryContainer, onErrorContainer to tone 30 instead of 10. This matches the Aug 2024 spec update "more colorful text and icons" on containers.

Sources: https://m3.material.io/styles/color/roles · https://m3.material.io/styles/color/system/overview

## Pairing rules

- Apply roles only in their intended pairs and layering order. Wrong pairs break when the contrast level or the dynamic source changes.
- Only `on-` roles are guaranteed to meet contrast with their parent role. Other pairs may miss 4.5:1 (small text) or 3:1 (large text).
- Do: primary + onPrimary, secondaryContainer + onSecondaryContainer. Don't: primary text on primaryContainer, onSurface on secondaryContainer.
- Outline vs outlineVariant:
  - Use outline for text field borders and any boundary that defines a target or hierarchy (3:1 against surface).
  - Use outlineVariant for dividers and for multi-element containers such as cards.
  - Don't use outline for dividers or cards. Don't use outlineVariant to define target boundaries or hierarchy.
  - Exception: outlineVariant may border chips and buttons if their icon and text meet 4.5:1.
- Text defaults: onSurface; onSurfaceVariant for lower emphasis. Links on surface: primary (tertiary for less prominent), always underlined.
- Always map to roles, never to raw hex or palette tones. Raw values break light/dark, contrast levels and dynamic color.

Sources: https://m3.material.io/styles/color/roles · https://m3.material.io/styles/color/advanced/apply-colors · https://m3.material.io/styles/typography/applying-type

## Add-on roles

Most products don't need these. If you aren't sure, don't use them.

| Role | Use | Content |
|---|---|---|
| primaryFixed, secondaryFixed, tertiaryFixed | Fill with the same tone (90) in light and dark. Replaces the matching container role where fixed color is wanted (e.g. FAB). | onXFixed (tone 10), onXFixedVariant (tone 30, lower emphasis) |
| primaryFixedDim, secondaryFixedDim, tertiaryFixedDim | Deeper fixed fill (tone 80), e.g. icon button container | same as above |
| surfaceDim | Dimmest surface in both themes (e.g. nav rail background) | onSurface |
| surfaceBright | Brightest surface in both themes (e.g. chat window) | onSurface |

- Fixed roles don't adapt to theme, so contrast can fail. Don't use them where contrast matters. Use the normal accent roles there.
- surface flips light/dark; surfaceDim and surfaceBright keep their relative brightness in both themes.

Sources: https://m3.material.io/styles/color/roles

## Surfaces

| Role | Emphasis | Default users (Compose 1.5.0 tokens) |
|---|---|---|
| surface | background | top app bar (unscrolled), standard nav drawer, outlined card, tabs |
| surfaceContainerLowest | lowest | - |
| surfaceContainerLow | low | elevated card, elevated button, modal nav drawer, bottom sheet, standard menu |
| surfaceContainer | default | navigation bar, bottom app bar, docked/floating toolbar, M3E filled text field, menu, rich tooltip, scrolled app bar |
| surfaceContainerHigh | high | dialog, search bar/view, date and time pickers |
| surfaceContainerHighest | highest | filled card, filled text field (baseline) |

- Most common layout: surface for the body, surfaceContainer for the navigation region.
- Keep region mappings the same across breakpoints. Add other container levels on larger windows only if applied consistently.
- Use different roles for overlapping containers so separation stays visible.

Tone-based surfaces replaced tinted elevation (Feb 2023):

| Old | New |
|---|---|
| surface at +1 | surfaceContainerLow |
| surface at +2 | surfaceContainer |
| surface at +3 | surfaceContainerHigh |
| surface at +4, +5 | deprecated; use surfaceContainerHighest (or surfaceContainerHigh, surfaceDim) |
| surfaceVariant | surfaceContainerHighest |

- **surfaceTint**: deprecated in the spec ("use elevation level tokens"). Compose still has `ColorScheme.surfaceTint` (default = primary) and applies it only when a `Surface` with `color = surface` gets `tonalElevation`. Don't rely on it for new designs.
- **surfaceVariant**: still in Compose `ColorScheme`. Prefer surfaceContainerHighest for fills; onSurfaceVariant stays a normal role.
- Light surface is tone 98 (was 99); neutral chroma is 6 (was 4).

Sources: https://m3.material.io/styles/color/roles · https://m3.material.io/blog/tone-based-surface-color-m3 · https://m3.material.io/styles/elevation/tokens

## Choosing a scheme

| | Static (baseline or custom brand) | Dynamic (user-generated or content-based) |
|---|---|---|
| You get | accessible colors, same colors everywhere, no M2 breakage, easy later switch to dynamic | accessible personalized colors, user-controlled contrast, fidelity and other customizations |
| You don't get | personalization, wallpaper/content colors, user-controlled contrast | identical colors on every device |
| Use when | not ready for dynamic; migrating from M2; enterprise users; iOS product | personalization matters; colors should follow wallpaper or content; contrast settings wanted; unsure (static colors can be added later) |

- Design with the baseline scheme first so the right roles map to the right components. Then check mocks across many source colors in Material Theme Builder.

Sources: https://m3.material.io/styles/color/choosing-a-scheme

## Static schemes

- **Baseline**: default static scheme, hand-picked source #6750A4, light and dark. Values: `../tokens/sys-tokens.md`. Compose: `lightColorScheme()` / `darkColorScheme()`.
- **Custom brand**: your team picks colors and maintains the scheme (more effort). In Theme Builder enter the brand hex as Primary; optionally set Secondary, Tertiary, Error, Neutral, Neutral variant sources. Export for Jetpack Compose, Android Views, Flutter, Web or JSON.
- Input relationships to keep: primary and tertiary are the most prominent; tertiary shifts hue from primary; secondary, neutral variant, neutral share primary hue with decreasing chroma in that order.

Sources: https://m3.material.io/styles/color/static/baseline · https://m3.material.io/styles/color/static/custom-brand · https://m3.material.io/styles/color/advanced/adjust-existing-colors

## Dynamic color

| Source | Comes from | Choose if |
|---|---|---|
| User-generated | Android user's wallpaper; app and system UI follow it | users benefit from a personalized, well-tested look; you want the latest Material features |
| Content-based | in-app image: album art, logo, video preview | content is front and center (media players); team can do some advanced customization |
| Multiple sources | both | requirements match both rows |

- Design with roles, not hex values; final colors are generated on each device.
- Content-based color: apply to contained areas next to the source image (a set of components or one screen). Keep the source visible.
- Limit a screen to two schemes from different source types (e.g. wallpaper scheme + one album-art scheme).
- Don't replace semantic colors (red error, green success) with content colors.
- Compose: `dynamicLightColorScheme(context)` / `dynamicDarkColorScheme(context)`, API 31+ (`@RequiresApi(31)`). Fall back to a static scheme below API 31. Since 1.2.0 these read the system-defined color roles.

Sources: https://m3.material.io/styles/color/dynamic/choosing-a-source · https://m3.material.io/styles/color/dynamic/user-generated-source · https://m3.material.io/styles/color/dynamic/content-based-source · https://m3.material.io/styles/color/advanced/apply-colors · https://developer.android.com/jetpack/androidx/releases/compose-material3

## Scheme variants

- The guideline pages describe only: the user-generated algorithm, the content-based algorithm (tones follow the image), custom colors, color fidelity, and "define your own scheme variant" (own hue and chroma per key color, generated by MCU).
- No source in this skill documents the named MCU variants or their hue/chroma rules. Don't state variant behavior from memory. Check material-color-utilities directly.

Sources: https://m3.material.io/styles/color/system/how-the-system-works · https://m3.material.io/styles/color/advanced/adjust-existing-colors

## Contrast levels

| Level | Target | Notes |
|---|---|---|
| Standard (default) | 3:1 minimum for role pairs | mixes high and low contrast to keep hierarchy |
| Medium | 3:1 minimum for those who need more contrast | for users with discomfort from high contrast (halation) |
| High | 7:1 | emphasizes essentials, e.g. card content but not the card container |

- Applies to light and dark. Tokenized since May 2025.
- Custom components get contrast levels for free only if they use paired roles (e.g. primaryContainer + onPrimaryContainer).
- Text minimums: 4.5:1 small text, 3:1 large text.

Sources: https://m3.material.io/styles/color/system/how-the-system-works · https://m3.material.io/styles/color/system/overview

## Advanced customizations

**Apply colors**
- Combine schemes: start from baseline or user-generated, then map content-based roles to contained spaces (media controls, a card per image, full-screen media or purchase flow).
- Remap components or color custom components with the closest role (background -> surface, content -> onSurface). Test remaps in light/dark and with red, yellow, green, blue sources.

**Define new colors**
- **Static colors** (formerly "custom colors"): input one color, get four roles: X, onX, XContainer, onXContainer, used like accent roles (e.g. Success). Don't define a red; error exists. Keep brand or signage colors fully static (no harmonization).
- **Custom roles**: last resort. Specify palette + tone for light and dark (e.g. primary50 "primary graphic"), pairings and tone deltas, and contrast. Generate values per theme and contrast level with MCU.

**Adjust existing colors**
- Own baseline: input primary, secondary, tertiary, neutral, neutral variant.
- Own dynamic scheme: supply hue and chroma rules per key color (e.g. more vibrant than default).
- **Color fidelity**: shifts tones so roles match the input color (e.g. a dark purple stays dark). On by default in Theme Builder for custom baseline and static colors ("match color"). Keep pairing roles after enabling it.
- **Harmonization**: shifts a static color's hue toward the scheme primary, limited so red stays red (warmer/cooler only). Use MCU `blend`, or the per-color toggle in Theme Builder. Check results across many primaries. Don't harmonize brand colors.

Sources: https://m3.material.io/styles/color/advanced/overview · https://m3.material.io/styles/color/advanced/apply-colors · https://m3.material.io/styles/color/advanced/define-new-colors · https://m3.material.io/styles/color/advanced/adjust-existing-colors · https://m3.material.io/blog/dynamic-color-harmony

## Resources

- **Material Theme Builder** (Figma plugin and web tool): emulates dynamic extraction, builds custom schemes, checks contrast, generates tokens and state layers, previews dynamic color ("Dynamic" mode, add an image or shuffle), swaps Design Kit components to a scheme, exports code.
- **Material Color Utilities (MCU)**: the libraries behind dynamic color, fidelity, harmonization (`blend`) and custom roles.

Sources: https://m3.material.io/styles/color/resources · https://m3.material.io/blog/material-theme-builder
