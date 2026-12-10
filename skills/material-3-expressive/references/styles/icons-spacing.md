# Icons and spacing

Material Symbols (styles, variable axes, sizes, pairing with text, designing custom icons) and the spacing system (8dp scale, spacing tokens, padding, gaps, margins). Load it when you place icons or set padding, gaps and margins.

Contents: Material Symbols · Applying icons · Designing icons · Spacing system · Spacing tokens · Applying spacing

## Material Symbols

- Material Symbols are the default icon set: a variable icon font with three styles. Catalog: fonts.google.com/icons (resize, recolor, copy). Figma: Material Symbols plugin.
- Legacy Material Icons still exist but lack the variable axes.

| Style | Look | Pair with |
|---|---|---|
| Outlined | stroke and fill, light and clean; good in dense UIs | thin or light typography |
| Rounded | rounded corners | heavier type, curved logos, circular elements |
| Sharp | straight 0dp corners; crisp at small sizes | rectangular brand details |

| Axis | Range | Rules |
|---|---|---|
| Weight | 100 (thin) - 700 (bold); 400 regular | Min 200 at 24dp. Avoid excessive weight at 24dp. Don't mix weights. |
| Fill | 0 - 1 | Use 0 -> 1 to show state (unselected -> selected nav icon). Some symbols stay filled (full-body people, proprietary icons). |
| Grade | e.g. -25, 0, positive | Finer than weight, barely changes size. Default 0 for dark icon on light; -25 for light icon on dark (visual bleed). Positive grade for active emphasis. Match text grade. |
| Optical size | 20 - 48dp | Keeps stroke weight constant as size changes. 20dp for dense desktop layouts; 40-48dp to highlight primary actions. |

- Sizes: 24dp standard; 20dp (desktop, dense, small visuals); 40dp and 48dp (display or headline type, large screens).
- Compose: `androidx.compose.material.icons` is no longer recommended or updated, and material3 stopped depending on it in 1.4.0. Download the Vector Drawable from the Android tab of fonts.google.com/icons and use `Icon(painterResource(...), contentDescription)`. `Icon` defaults to 24dp.

Sources: https://m3.material.io/styles/icons/overview · https://m3.material.io/styles/icons/applying-icons · https://m3.material.io/styles/icons/designing-icons · https://developer.android.com/jetpack/androidx/releases/compose-material3

## Applying icons

- Same size and same optical weight for symbol and adjacent text.
- Shift the symbol baseline down about 11.5% of the text size.
- Touch target: 48dp for a 24dp symbol. With mouse and keyboard as primary input, a 20dp symbol may use a 40dp target.
- Labels: navigation items must have labels. Use labels when an icon is abstract. Omit labels only where reduced visual impact is required and meaning stays unambiguous.
- Below 20dp, add a text label to complex icons and key-action icons. Simple symbols (rating stars) can stand alone at any size.
- Localize: test across ages, cultures and languages; swap metaphors per market (cart, bag, basket); check color and symbol meaning (red vs green warnings, owls).

Sources: https://m3.material.io/styles/icons/applying-icons

## Designing icons

- Simple, graphic, bold; one consistent style per set. Face forward; don't tilt, rotate or fake 3D. Don't be overly literal.
- Grid: 24x24dp; live area 20x20dp with 2dp padding. Content may extend into padding for weight, never past the 24dp trim area. Design at 100% scale and place "on pixel".
- Keylines: square 18x18dp, circle 20dp diameter, vertical rectangle 20h x 16w dp, horizontal rectangle 16h x 20w dp.
- Stroke: 2dp (weight 400) for curves, angles, interior and exterior strokes; squared terminals; consistent weights. Complex icons may use 1.5dp strokes (optical correction) without distorting base shapes.
- Corners: 2dp exterior radius. Outlined style: square interior corners; no rounding on parts 2dp wide or less. Rounded style: round inside and out. Sharp style: 0dp.
- Need an icon outside the 2,000+ catalog? Use the 24dp keyline template (Apache 2.0).

Sources: https://m3.material.io/styles/icons/designing-icons

## Spacing system

- Linear scale on an 8dp base: `space100` = 8dp; other tokens are multipliers (space200 = 16dp). Material defines only the most used steps, plus nested units below 8 (2, 4, 6, 10dp).
- Three kinds:
  - **Padding**: space inside an element (container edge to content).
  - **Gap**: space between elements in a grid or container (horizontal or vertical; complex components name gaps by neighbors, e.g. icon-label gap).
  - **Margin**: space outside an element (to parent or screen edge).
- Positions: vertical, top, bottom, horizontal, leading, trailing. Leading and trailing swap in RTL.
- Example: search container has 8dp vertical padding, 8dp horizontal gaps, 24dp horizontal margins (12dp when focused).
- Layouts use panes, spacers and margins for structure, and padding and gaps inside panes.

Sources: https://m3.material.io/styles/spacing/overview

## Spacing tokens

Token: `md.sys.measurement.space<N>`; value = 8dp x N/100.

| Token | dp | Token | dp |
|---|---|---|---|
| space0 | 0 | space250 | 20 |
| space25 | 2 | space300 | 24 |
| space50 | 4 | space400 | 32 |
| space75 | 6 | space450 | 36 |
| space100 | 8 | space500 | 40 |
| space125 | 10 | space600 | 48 |
| space150 | 12 | space700 | 56 |
| space175 | 14 | space800 | 64 |
| space200 | 16 | space900 | 72 |

- The spec lists system spacing tokens as Compose-only, but material3 1.5.0 exposes no public spacing-token API. Use these dp values directly or define your own constants.
- New component token naming: padding, gap, margin + horizontal, vertical, leading, trailing, top, bottom ("Medium button: leading padding"). Older tokens used "space" (leading-space, between-space).

Sources: https://m3.material.io/styles/spacing/tokens · https://m3.material.io/styles/spacing/overview

## Applying spacing

- Replace hard-coded values in custom components and layouts with system tokens.
- Prefer padding and gaps on the parent container. Use margins only beyond the parent's padding or in layouts. Don't put margins on child elements.
- Keep the same spacing when text scales up to 200%.
- Customize:
  - **Component spacing**: remap a component attribute (button top padding space125 -> space200 for taller buttons).
  - **New tokens**: follow the multiplier rule (space225 = 18dp). Tokenize repeated patterns (e.g. one horizontal content padding for cards and sheets).
  - **Adaptive and density**: map spacing to different tokens per device class; change vertical padding per density setting.

Sources: https://m3.material.io/styles/spacing/applying-spacing
