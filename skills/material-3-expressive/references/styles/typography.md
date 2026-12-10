# Typography

M3 type scale roles, baseline vs emphasized styles, fonts and variable axes, language height, typesetting, editorial treatments and text accessibility. Load it when you choose or customize text styles. Sizes, weights, tracking: `../tokens/sys-tokens.md` (Type scale).

Contents: Type scale · Roles · Emphasized styles · Fonts · Customizing the type scale · Language height · Typesetting and readability · Editorial treatments · Accessibility

## Type scale

- One scale, 30 styles: 15 baseline + 15 emphasized (M3E, May 2025). Five roles (display, headline, title, body, label) x three sizes (large, medium, small).
- Each style has one composite token plus per-property tokens (font, line height, size, tracking, weight). Token: `md.sys.typescale.display-large`; emphasized: `md.sys.typescale.emphasized.display-large`.
- Compose: `MaterialTheme.typography.displayLarge`, `...displayLargeEmphasized` (all 15 emphasized styles are stable properties of `Typography` in 1.5.0).
- No product uses all styles. Pick the ones you need.
- Brand typeface (display, headline, titleLarge) and plain typeface (titleMedium and smaller, body, label) both default to Roboto.

| Role | Sizes L / M / S (sp) | Baseline weight | Emphasized weight |
|---|---|---|---|
| Display | 57 / 45 / 36 | 400 | 500 |
| Headline | 32 / 28 / 24 | 400 | 500 |
| Title | 22 / 16 / 14 | 400 (L), 500 (M, S) | 500 (L), 700 (M, S) |
| Body | 16 / 14 / 12 | 400 | 500 |
| Label | 14 / 12 / 11 | 500 | 700 |

Values are Compose 1.5.0 tokens; line height and tracking are in the token table. Compose 1.5.0 tracking for displayLarge, titleMedium and bodyMedium is off-spec (spec: -0.25, 0.15, 0.25); see [sys-tokens](../tokens/sys-tokens.md#type-scale-mdsystypescale-materialthemetypography).

Sources: https://m3.material.io/styles/typography/overview · https://m3.material.io/styles/typography/type-scale-tokens

## Roles

| Role | Use for | Rules |
|---|---|---|
| Display | Largest text: short, important text or numerals; best on large screens | Expressive fonts (handwritten, script) are fine. Set the matching optical size if the font has one. |
| Headline | Short high-emphasis text on smaller screens; primary passages or regions (dialog headline) | Expressive fonts are fine if line height and letter spacing keep it readable. |
| Title | Medium-emphasis, relatively short text; secondary passages or regions (app bar title, category header) | Use caution with expressive fonts. |
| Body | Long passages | Use fonts made for body text. Avoid expressive or decorative fonts. |
| Label | Utilitarian small text: text inside components, captions, timecodes, nav labels | Must read quickly at small sizes. |

Component defaults (Compose 1.5.0 tokens):

| Component | Style |
|---|---|
| Button XS, S / M / L / XL label | labelLarge / titleMedium / headlineSmall / headlineLarge (`ButtonDefaults.textStyleFor(height)`) |
| Small top app bar title / subtitle | titleLarge / labelMedium |
| Medium flexible app bar title | headlineMedium |
| Large flexible app bar title | displaySmall |
| Dialog headline / supporting text | headlineSmall / bodyMedium |
| List item label / supporting / overline | bodyLarge / bodyMedium / labelSmall |
| Navigation bar and rail label | labelMedium |
| Tab label | titleSmall |
| Text field input and label / supporting | bodyLarge / bodySmall |
| Snackbar text / action | bodyMedium / labelLarge |
| Plain tooltip | bodySmall |
| Large badge | labelSmall |

Sources: https://m3.material.io/styles/typography/applying-type

## Emphasized styles

M3E new. Higher weight and minor adjustments versus baseline. Use baseline and emphasized together.

- Use for selection, actions, headlines and other editorial moments.
- Good in components: badges, buttons for primary actions, extended FAB, selected list items, selected menu items, unread messages.
- Material components don't use emphasized styles by default. Swap the baseline token for the emphasized token of the same style.
- **Weight**: apply emphasized to text that already uses weight (medium, bold) for hierarchy.
- **Context**: apply emphasized selectively to show state (selected, unread, key interaction). Weight and context can combine.
- Platform: Compose and MDC-Android have the expressive type scale; Web expressive type is unavailable.

Sources: https://m3.material.io/styles/typography/type-scale-tokens · https://m3.material.io/styles/typography/overview

## Fonts

| Font | Type | Notes |
|---|---|---|
| Roboto | static | Default for Android and all M3 components; 3,300+ glyphs. |
| Roboto Flex | variable | Roboto styles plus more weights and widths per optical size; 900+ glyphs (Latin, Greek, Cyrillic). Not yet part of the M3 type scale; use standalone or as a custom typeface. |
| Roboto Serif | variable | Comfortable reading; usable in UI. |
| Roboto Mono | variable | Monospaced; code and aligned numbers. |
| Noto Sans | collection | 150+ scripts; Roboto-compatible fallback. |

Variable axes:

| Font | Axes |
|---|---|
| Roboto Flex | Slant, Width (25-150), Weight, Grade, Optical size. Parametric: XOPQ thick stroke, YOPQ thin stroke, XTRA counter width, YTUC uppercase height, YTLC lowercase height, YTAS ascender height, YTDE descender depth, YTFI figure height |
| Roboto Mono | Weight, Italic |
| Noto Sans | Width, Weight, Italic |

- Fallback order with Roboto Flex: Roboto Flex -> Roboto -> Noto Sans collection. Confirm fallback with engineering.
- Google Sans Flex: the overview names it (six variable axes) and the shape page says M3 shapes share its roundness. No source gives its axes or makes it a default. Don't assume it ships with M3.
- Compose: brand and plain typefaces are both `FontFamily.SansSerif`. Set one family for all styles with `Typography(fontFamily = ...)` (added in 1.5.0), or `copy()` single styles.

Sources: https://m3.material.io/styles/typography/fonts · https://m3.material.io/styles/typography/overview · https://m3.material.io/blog/roboto-flex · https://developer.android.com/jetpack/androidx/releases/compose-material3

## Customizing the type scale

1. If you change the typeface, change the brand and plain typeface tokens.
2. Refine line height and letter spacing. Avoid changing sizes; components render and reflow from them.
3. Repeat for baseline and emphasized. Keep emphasized consistent (e.g. all wider than baseline).
- Heavier fonts may need wider tracking. Fonts with long ascenders/descenders need different line heights.
- Customizing the scale can stop you from receiving Material typography token updates.
- Different typefaces may be used for baseline and emphasized.
- New sizes: the default scale uses Major Second (1.125) with 14 as base. Avoid small size differences. Remove styles you don't need or change a size to another step of the scale.

Units:

| | Android | Web |
|---|---|---|
| Font size | sp | rem = sp / 16 (e.g. 12sp = 0.75rem, 24sp = 1.5rem) |
| Letter spacing | em = tracking / font size (0.2 / 16sp = 0.0125em) | rem, same formula |

Sources: https://m3.material.io/styles/typography/type-scale-tokens

## Language height

Updated Aug 2026: the type scale adapts line height to the script's height category.

| Category | Scripts | Line height |
|---|---|---|
| Small (base) | Latin (except Vietnamese), Cyrillic, Greek, Hebrew | base |
| Medium | Amharic, Arabic, Armenian, Bangla, Chinese, Gujarati, Hindi, Japanese, Kannada, Khmer, Korean, Lao, Malayalam, Odia, Punjabi, Sinhala, Tamil, Thai, Vietnamese, most others | ~7% taller |
| Large | Burmese, Telugu | ~30% taller |
| Extra large | Nastaliq | ~100% taller |

- Default to medium and switch by detected language.
- Components with vertical padding adapt automatically. Fixed-height components are built for small and may not adapt.
- Ignoring language height causes overlapping text and broken UI.
- Compose material3 1.5.0 has no language-height API. Adjust `lineHeight` yourself and avoid fixed heights for text containers.

Sources: https://m3.material.io/styles/typography/type-scale-tokens · https://m3.material.io/styles/typography/overview

## Typesetting and readability

- **Web, iOS**: line height = bounding box height; text is centered (CSS half-leading). Specify padding from fixed reference points.
- **Android, platform-agnostic specs**: measure to the text baseline. Line height = baseline to baseline.
- Line height: about 1.2x size for title, headline, display; about 1.5x for body and label.
- Use tabular (monospaced) figures in tables and changing values (clocks) to avoid layout shift.
- Icons next to text: same size and optical weight; shift the symbol baseline down about 11.5% of text size. See `icons-spacing.md`.
- Keep spacing unchanged when text scales to 200%.

Sources: https://m3.material.io/styles/typography/applying-type · https://m3.material.io/styles/spacing/applying-spacing

## Editorial treatments

Standalone showcase moments driven by type: custom large or blocky sizes. In M3E combine with motion, shape and color for hero moments.

- Use to celebrate content, express the user's voice, or highlight bespoke functionality (e.g. width and weight respond to light brightness).
- Create tokens per treatment and reuse them. Don't mix several clashing treatments in one layout.
- Match the emotional tone to the task. Don't mimic personalization theming.
- Don't use editorial treatments in labels or for plain information.
- Axes:
  - **Weight**: avoid very light weights for body text on low-resolution screens; avoid excessive weight at small sizes.
  - **Grade**: changes thickness without changing width or line breaks. Use negative grade in dark theme to offset text that looks heavier.
  - **Width**: narrow fits more characters (labels). Avoid wide styles in tight spaces (top app bar).
  - **Optical size**: match it to the type size. Don't use large optical sizes for small text.

Sources: https://m3.material.io/styles/typography/editorial-treatments

## Accessibility

- Contrast: 4.5:1 for small text, 3:1 for large text.
- Default text color onSurface; onSurfaceVariant is a strong alternative.
- Links: primary (tertiary for less prominent) and always underlined.
- Support text scaling to 200% without losing spacing; respect language height.

Sources: https://m3.material.io/styles/typography/applying-type · https://m3.material.io/styles/spacing/applying-spacing
