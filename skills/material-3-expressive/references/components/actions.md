# Action components

Design specs for every M3 Expressive button type: buttons, toggle buttons, icon buttons, button groups, split buttons, FABs, extended FABs, FAB menu and the legacy segmented button. Load it to choose, size, color or lay out an action. Compose code lives in [../compose/components.md](../compose/components.md); exact token values live in [../tokens/component-tokens-actions.md](../tokens/component-tokens-actions.md).

Contents: All buttons (chooser) · Buttons · Icon buttons · Button groups · Split button · FAB · Extended FAB · FAB menu · Segmented buttons

## All buttons (chooser)

Status: M3E guidance (10 button types) · Compose: see each section · Tokens: ../tokens/component-tokens-actions.md

**Use / avoid**

| Emphasis | Component | Use for | Example actions |
|---|---|---|---|
| High | FAB, extended FAB, FAB menu | The page's primary action. Extended FAB is best on large screens. FAB menu adds 2-6 related options. | Create, Compose, New thread |
| High | Button (filled) | Final or unblocking action in a flow | Save, Confirm, Done |
| High | Split button | Key action that has more options | Send, Add, Create |
| High | Standard button group | Several key actions shown together | Back, Pause, Next |
| Medium | Button (tonal) | Final, unblocking or supporting action, less prominent than filled | Save, Next |
| Medium | Button (elevated) | Only when the button needs separation from a patterned background | Reply, Add to cart |
| Medium | Button (outlined) | Important but not primary; the "change your mind / escape" action | See all, Add to cart, Cancel |
| Low | Connected button group | Related options that change the visible content | Walk, Bike, Drive |
| Low | Button (text) | Actions not essential to the journey | Learn more, Change account |
| Low | Icon button | Compact optional actions | Bookmark, Star, Print |

The 10 types: button, toggle button, icon button, toggle icon button, split button, standard button group, connected button group, FAB, extended FAB, FAB menu.

**Hierarchy and placement**
- Use one high-emphasis button per screen. Arrange the layout so other buttons read as less important.
- Use different color styles to show the importance of each extra button.
- Do: pair a higher-emphasis button with a lower one (filled + text, filled + outlined, outlined + text).
- Do: use a filled button alone for a single important action.
- Don't: stack a button below another if they fit side by side.

Sources: https://m3.material.io/components/all-buttons

## Buttons

Status: M3E updated (May 2025: sizes XS-XL, square shape, toggle variant, shape morph) · Compose: `Button`, `ElevatedButton`, `FilledTonalButton`, `OutlinedButton`, `TextButton` (+ `ToggleButton`, `ElevatedToggleButton`, `FilledTonalToggleButton`, `OutlinedToggleButton`, `ButtonDefaults`, `ToggleButtonDefaults`) · Tokens: ../tokens/component-tokens-actions.md#filledbutton, #elevatedbutton, #tonalbutton, #outlinedbutton, #textbutton, #buttonxsmall, #buttonsmall, #buttonmedium, #buttonlarge, #buttonxlarge, #baselinebutton

**Use / avoid**
- Use for discrete actions in dialogs, modal windows, forms, cards, toolbars and standard button groups.
- Don't overuse. Put low-priority actions in an overflow menu, icon buttons, chips, text links or a navigation rail.
- Use toggle buttons for binary selections (Save, Favorite). Use the default button for one-shot actions.

**Variants & configurations**

| Category | Option | M3 | M3E |
|---|---|---|---|
| Variant | Default | Available | Available |
| Variant | Toggle (selection) | -- | Available |
| Size | Small (default) | Available | Available |
| Size | XS, M, L, XL | -- | Available |
| Shape | Round (default) | Available | Available |
| Shape | Square | -- | Available |
| Color | Elevated, filled (default), tonal, outlined, text | Available | Available |
| Small padding | 24dp | Available | Not recommended -> use 16dp |
| Small padding | 16dp | -- | Available |

Toggle buttons have no text style.

**Anatomy:** 1 container · 2 label text · 3 icon (optional, leading).

**Measurements** (tokens `Button{XSmall,Small,Medium,Large,XLarge}`; label style from `ButtonDefaults.textStyleFor`)

| Size | Height | Icon | Leading / trailing space | Icon-label gap | Outline | Label type | Square radius | Pressed radius |
|---|---|---|---|---|---|---|---|---|
| XS | 32dp | 20dp | 16dp (Compose `ExtraSmallContentPadding` uses 12dp) | 8dp | 1dp | labelLarge | 12dp | 8dp |
| S (default) | 40dp | 20dp | 16dp (baseline 24dp) | 8dp | 1dp | labelLarge | 12dp | 8dp |
| M | 56dp | 24dp | 24dp | 8dp | 1dp | titleMedium | 16dp | 12dp |
| L | 96dp | 32dp | 48dp | 12dp | 2dp | headlineSmall | 28dp | 16dp |
| XL | 136dp | 40dp | 64dp | 16dp | 3dp | headlineLarge | 28dp | 16dp |

- Round shape: corner full at every size. Round and square buttons share the same pressed radius.
- Target: XS and S need a 48x48dp touch target around the container.
- Width hugs the label; it can stretch to the layout. Never narrower than the label.
- Elevation (elevated): Level1 (1dp) rest and focus, Level2 (3dp) hover, Level0 disabled. Filled and tonal: Level0, Level1 on hover.

**Color**

| Style | Default: container / content | Toggle unselected | Toggle selected |
|---|---|---|---|
| Elevated | surfaceContainerLow / primary | surfaceContainerLow / primary | primary / onPrimary |
| Filled | primary / onPrimary | surfaceContainer / onSurfaceVariant | primary / onPrimary |
| Tonal | secondaryContainer / onSecondaryContainer | secondaryContainer / onSecondaryContainer | secondary / onSecondary |
| Outlined | no fill, outline `outlineVariant` / onSurfaceVariant | same as default | inverseSurface / inverseOnSurface |
| Text | no fill / primary | -- | -- |

- Icon and label share one color.
- Don't use a neutral text button; it is no longer recommended. Use `primary`.
- Disabled: container `onSurface` at 10%, icon and label `onSurfaceVariant` at 38% (FilledButton tokens).
- Other roles (for example tertiary / onTertiary) are allowed if container and content keep 3:1 contrast. Filled buttons can use tertiary colors.
- Token note: `TextButton` LabelColor reads `onSurfaceVariant`, but the spec page and Compose `textButtonColors()` use `primary`. `ElevatedButton` UnselectedIconColor reads `onPrimary`; the spec page says `primary`. Follow the page.

**States & behavior**
- States: enabled, disabled, hovered, focused, pressed; toggle adds unselected/selected.
- Outlined and text containers are invisible at rest; state layers and disabled opacity behave as in other styles.
- Shape morph on press: the container becomes more square (pressed radius above).
- Shape morph on select (toggle): round unselected -> square selected. If the resting shape is square, the selected shape is round.
- Toggle content: outlined icon when unselected, filled icon when selected; if no filled icon exists, increase the weight. A toggle can also change its label.
- Adaptive: keep icon and label grouped and centered as width changes. Constrain width in large windows. Buttons can move (for example end-aligned below content in compact, start-aligned beside it in large) but keep the same order.
- Web: use the modified motion curve when rapid repeated clicks are expected.

**Guidelines**
- Label: 1-3 words, sentence case, one line. Don't truncate or wrap.
- Icon: leading side (right of label in RTL). Don't use two icons. Don't vertically center-stack icon and label.
- Elevated: same as tonal plus a shadow; use only when the button needs separation from a visually prominent background.
- Filled: the most impact after the FAB; ideally one per page for the final action (Save, Join now, Confirm).
- Tonal: between filled and outlined, for example Next in onboarding.
- Outlined: medium emphasis; pairs with filled for the alternative action. Place on simple backgrounds; on images add a contrasting fill or use filled. Caution: looks like a chip; consider filled or tonal near chips.
- Text: lowest priority; no visible container at rest. Use in cards, dialogs, snackbars. Align dialog text buttons to the trailing edge. Don't underline; use a hyperlink for links.
- Toggle: keep both labels a similar length.

**Accessibility**
- Role: button (Compose toggle buttons expose the checkbox role). Label = visible text (Done, Send); add context if needed.
- Keyboard: Tab to focus, Space or Enter to activate.
- Contrast 3:1 with the background: measured on the container for elevated, filled, tonal; on the label for outlined and text.
- Android: the label must fit in two lines at 200% text size. If it truncates, give a one-tap way to the full content.

Sources: https://m3.material.io/components/buttons/overview · https://m3.material.io/components/buttons/specs · https://m3.material.io/components/buttons/guidelines · https://m3.material.io/components/buttons/accessibility

## Icon buttons

Status: M3E updated (May 2025: sizes XS-XL, narrow/wide widths, square shape, shape morph) · Compose: `IconButton`, `FilledIconButton`, `FilledTonalIconButton`, `OutlinedIconButton` (+ `IconToggleButton`, `FilledIconToggleButton`, `FilledTonalIconToggleButton`, `OutlinedIconToggleButton`, `IconButtonDefaults.*ContainerSize(IconButtonWidthOption)`) · Tokens: ../tokens/component-tokens-actions.md#iconbutton, #fillediconbutton, #filledtonaliconbutton, #outlinediconbutton, #xsmalliconbutton, #smalliconbutton, #mediumiconbutton, #largeiconbutton, #xlargeiconbutton

**Use / avoid**
- Use for common, easily understood actions. Default icon buttons can open a menu or search.
- Use the toggle variant for binary actions (favorite, bookmark). Don't use toggle for actions without a selected state (overflow menu).
- Place on the background or in cards, app bars, toolbars. Use only a few at once; in dense layouts group them in a toolbar or a standard button group.

**Variants & configurations**

| Category | Option | M3 | M3E |
|---|---|---|---|
| Variant | Default, toggle | Available | Available |
| Size | Small (default) | Available | Available |
| Size | XS, M, L, XL | -- | Available |
| Shape | Round (default) | Available | Available |
| Shape | Square | -- | Available |
| Color | Filled (default), tonal, outlined, standard | Available | Available |
| Width | Default | Available | Available |
| Width | Narrow, wide | -- | Available |

Emphasis order: filled > tonal > outlined > standard.

Token note: the specs page deprecates the filled, tonal and outlined icon button token sets in favor of the new sets. Compose 1.5.0 still reads its default colors from them, so the token tables keep them.

**Anatomy:** 1 icon · 2 container.

**Measurements** (width = icon + leading + trailing space from the size tokens; Compose: `IconButtonWidthOption.Narrow / Uniform / Wide`)

| Size | Height | Icon | Narrow | Default | Wide | Outline | Square radius | Pressed radius |
|---|---|---|---|---|---|---|---|---|
| XS | 32dp | 20dp | 28dp | 32dp | 40dp | 1dp | 12dp | 8dp |
| S (default) | 40dp | 24dp | 32dp | 40dp | 52dp | 1dp | 12dp | 8dp |
| M | 56dp | 24dp | 48dp | 56dp | 72dp | 1dp | 16dp | 12dp |
| L | 96dp | 32dp | 64dp | 96dp | 128dp | 2dp | 28dp | 16dp |
| XL | 136dp | 40dp | 104dp | 136dp | 184dp | 3dp | 28dp | 16dp |

- Round: corner full. Selected shape flips: round -> square radius, square -> full.
- Target: at least 48x48dp, also when nested (XS and S rely on the surrounding target area).
- Don't apply density by default; offer it as a user choice that keeps 48x48dp targets.

**Color**

| Style | Default: container / icon | Toggle unselected | Toggle selected |
|---|---|---|---|
| Filled | primary / onPrimary | surfaceContainer / onSurfaceVariant | primary / onPrimary |
| Tonal | secondaryContainer / onSecondaryContainer | secondaryContainer / onSecondaryContainer | secondary / onSecondary |
| Outlined | outline `outlineVariant` / onSurfaceVariant | outline `outlineVariant` / onSurfaceVariant | inverseSurface / inverseOnSurface |
| Standard | none / onSurfaceVariant | none / onSurfaceVariant | none / primary |

- Disabled: icon `onSurface` at 38%; filled/tonal container `onSurface` at 10%.
- State layers: hover 8%, focus 10%, press 10%.
- Other roles (tertiary / onTertiary) are allowed with 3:1 contrast.
- Compose also ships vibrant variants (`iconButtonVibrantColors`, `outlinedIconButtonVibrantColors`) for vibrant toolbars; see [Toolbars](navigation.md#toolbars).

**States & behavior**
- Press: morphs toward square (pressed radius). Round and square share the pressed radius.
- Select (toggle): round -> square by default; square -> round.
- Toggle icon: outlined when unselected, filled when selected. If no filled icon exists, use semibold (then bold) so selection shows in two properties, not color alone.
- In a standard button group, adjacent icon buttons react to each other when pressed.
- Web hover: show a tooltip with the action (not the icon name).

**Guidelines**
- Default icon buttons use filled icons.
- Filled: high emphasis (download, delete); use sparingly.
- Tonal: secondary action next to a high-emphasis one (Raise hand beside End call).
- Outlined: medium emphasis (browsing cards). Standard: low emphasis, or on colorful surfaces.
- Use filled, tonal or outlined when the icon needs separation from the background (for example over an image).
- Use size and width to make the main action most prominent (play/pause, start/stop). Make buttons of equal importance the same size.

**Accessibility**
- Role: button (Compose toggles: checkbox). Label describes the action: "Add to favorites", not "Heart".
- Keyboard: Tab focuses a non-disabled icon button; Space or Enter activates it.
- Icon contrast 3:1 with the surface or background.

Sources: https://m3.material.io/components/icon-buttons/overview · https://m3.material.io/components/icon-buttons/specs · https://m3.material.io/components/icon-buttons/guidelines · https://m3.material.io/components/icon-buttons/accessibility

## Button groups

Status: M3E new (May 2025); connected group replaces segmented buttons · Compose: `ButtonGroup` (standard; + `ButtonGroupScope.clickableItem / toggleableItem / customItem`, `ButtonGroupDefaults.OverflowIndicator`); connected = `Row` of `ToggleButton`s with `ButtonGroupDefaults.connectedLeadingButtonShapes / connectedMiddleButtonShapes / connectedTrailingButtonShapes` and `ConnectedSpaceBetween` · Tokens: ../tokens/component-tokens-actions.md#buttongroupsmall, #connectedbuttongroupsmall

**Use / avoid**
- Standard group: several related actions that react to each other when pressed (media controls, editor actions). Mix buttons and icon buttons.
- Connected group: select options, switch views, sort. Use only with toggle buttons (single-select, multi-select, selection-required). Avoid when no button can be toggled.
- Use the connected group instead of the segmented button.

**Variants & configurations**

| Category | Option | M3 | M3E |
|---|---|---|---|
| Variant | Standard | -- | Available |
| Variant | Connected | Available as segmented button | Available |
| Size | XS, S, M, L, XL | -- | Available |
| Default shape | Round, square | -- | Available |
| Selection | Single, multi, selection-required | Available as segmented button | Available |

**Anatomy:** 1 container (invisible; adds spacing and modifies button shapes; holds no buttons by default).

**Measurements**

| Size | Standard: space between buttons | Connected: inner corner (round group) | Connected: outer corner (square group) |
|---|---|---|---|
| XS | 18dp | 4dp | 4dp |
| S | 12dp | 8dp | 8dp |
| M | 8dp | 8dp | 8dp |
| L | 8dp | 16dp | 16dp |
| XL | 8dp | 20dp | 20dp |

- Connected: 2dp gap at every size. Round group: outer corners full. Selected button: inner corners 50% (fully round).
- Connected XS and S: 48dp targets and 48dp minimum width per button.
- Group height follows the buttons, including density.
- Compose defaults (small): standard spacing 12dp; pressed button expands by `ExpandedRatio` 0.15 of its width and neighbors compress.

**Color:** the group has no color. Use filled, tonal, outlined or elevated buttons. Avoid standard icon buttons and text buttons (no container). Don't mix color styles in a connected group.

**States & behavior**
- Standard, press: the pressed button changes width and shape; adjacent buttons temporarily change width.
- Standard, select: the selected button changes shape (round <-> square) and, for toggles, color.
- Connected: only the pressed or selected button changes shape; neighbors don't move.
- Resizing: keep the group on one line; don't wrap. Stack groups vertically if needed (they don't interact vertically).
- Fixed resizing: set width (narrow to wide), size or padding per breakpoint. Flexible resizing: buttons grow until all flexible buttons reach their largest width. Don't stretch icon buttons beyond wide.
- Trailing buttons can collapse into an overflow menu at the trailing end in small windows.
- Standard group hugs its buttons. Connected group spans its container; cap its width in large windows.

**Guidelines**
- Use the same size and shape for all buttons in a standard group. Vary width and color for emphasis.
- Use mixed sizes only for hero moments. Use a different shape only for a selected button or to add meaning.
- Keep the primary action the largest or most prominent at every breakpoint.

**Accessibility**
- The container is not focusable and needs no label. Label each button by its own guidance.
- Keyboard: Tab enters the group on the first button; arrow keys move between buttons; Space or Enter activates.
- Every button: 48x48dp target. Don't reduce the larger XS and S inner padding.
- Selected state must be announced.

Sources: https://m3.material.io/components/button-groups/overview · https://m3.material.io/components/button-groups/specs · https://m3.material.io/components/button-groups/guidelines · https://m3.material.io/components/button-groups/accessibility

## Split button

Status: M3E new (May 2025) · Compose: `SplitButtonLayout` (+ `SplitButtonDefaults.LeadingButton / TrailingButton`, `TonalLeadingButton / TonalTrailingButton`, `OutlinedLeadingButton / OutlinedTrailingButton`, `ElevatedLeadingButton / ElevatedTrailingButton`) · Tokens: ../tokens/component-tokens-actions.md#splitbuttonxsmall, #splitbuttonsmall, #splitbuttonmedium, #splitbuttonlarge, #splitbuttonxlarge

**Use / avoid**
- Use for a main action plus a menu of related actions (Send, Add, Create). It hides extra options and reduces clutter.
- Usually opens a menu; can open other components (cards). Don't modify the menu in unusual ways.
- Works alone or next to buttons; can be a different size from them.

**Variants & configurations**

| Category | Option | M3 | M3E |
|---|---|---|---|
| Size | XS, S (default), M, L, XL | -- | Available |
| Color | Elevated, filled, tonal, outlined | -- | Available |

**Anatomy:** 1 leading button (icon, label or both) · 2 icon · 3 label text · 4 trailing button (menu icon only).

**Measurements**

| Size | Height | Leading btn padding (start/end) | Trailing btn padding (each side) | Trailing icon | Inner corner | Inner corner hovered/pressed | Menu icon offset (unselected) |
|---|---|---|---|---|---|---|---|
| XS | 32dp | 12 / 10dp | 13dp | 22dp | 4dp | 8dp | -1dp |
| S | 40dp | 16 / 12dp | 13dp | 22dp | 4dp | 12dp | -1dp |
| M | 56dp | 24 / 24dp | 15dp | 26dp | 4dp | 12dp | -2dp |
| L | 96dp | 48 / 48dp | 29dp | 38dp | 8dp | 20dp | -3dp |
| XL | 136dp | 64 / 64dp | 43dp | 50dp | 12dp | 20dp | -6dp |

- Gap between the two buttons: always 2dp. Outer corners: full (50%).
- Selected trailing button: inner corners 50% (fully round) and the icon is centered. Unselected, the icon is optically offset from center (table).
- Leading icon follows the matching button size (S: 20dp).
- Target: 48x48dp for each button; XS and S need taller target areas.
- Menu: 4dp from the split button; align to the trailing button, else to either edge of the split button.

**Color:** same roles and state layers as [Buttons](#buttons) for elevated, filled, tonal, outlined. Selection does not change color; only a state layer is applied.

**States & behavior**
- Leading button: inner corners change on hover, focus, press.
- Trailing button: inner corners change on hover, focus, press; when selected (menu open) it becomes fully round and the icon centers.
- The menu icon rotates 180° inward on open and close, using the standard (not expressive) motion scheme.
- RTL: mirror the layout.

**Guidelines**
- Leading label: 1-2 words, with an icon that matches the action. Don't use very long labels.
- Always use the expand/collapse icon on the trailing button. Don't change it.
- Scale up in large windows, or for hero moments in small ones.

**Accessibility**
- Role: button for both parts. Leading label as for buttons.
- Trailing label says more options exist and states expanded/collapsed ("More watch options").
- Focus: leading, then trailing (OS order may vary). Tab moves between them; Space or Enter activates.
- Label the opened menu per menu guidance.

Sources: https://m3.material.io/components/split-button/overview · https://m3.material.io/components/split-button/specs · https://m3.material.io/components/split-button/guidelines · https://m3.material.io/components/split-button/accessibility · https://developer.android.com/develop/ui/compose/components/split-button

## FAB

Status: M3E updated (May 2025: medium FAB added; small FAB not recommended; tone color styles added; surface FAB not recommended) · Compose: `FloatingActionButton`, `MediumFloatingActionButton`, `LargeFloatingActionButton` (+ `SmallFloatingActionButton` legacy, `Modifier.animateFloatingActionButton`, `FloatingActionButtonDefaults`) · Tokens: ../tokens/component-tokens-actions.md#fabbaseline, #fabmedium, #fablarge, #fabsmall, #fabprimarycontainer, #fabsecondarycontainer

**Use / avoid**
- Use for the single most important, constructive action: create, favorite, share, start a process.
- Avoid for minor or destructive actions (archive, trash), alerts, limited tasks (cut text), or toolbar-type controls (volume, font color).
- Not every screen needs a FAB. Never show more than one. Cards and other components don't get their own FAB.
- Use an extended FAB when a label is needed; use a FAB menu when several related actions belong to the FAB.

**Variants & configurations**

| Category | Option | M3 | M3E |
|---|---|---|---|
| Size | FAB (56dp) | Available | Available |
| Size | Medium FAB (80dp) | -- | Available (most recommended) |
| Size | Large FAB (96dp) | Available | Available |
| Size | Small FAB (40dp) | Available | Not recommended -> use a larger size |
| Color | Primary container (default), secondary container, tertiary container | Available as primary, secondary, tertiary | Available |
| Color | Primary, secondary, tertiary | -- | Available |
| Color | Surface | Available | Not recommended |

**Anatomy:** 1 container · 2 icon.

**Measurements**

| Size | Container | Icon | Corner radius |
|---|---|---|---|
| FAB | 56 x 56dp | 24dp | 16dp (`CornerLarge`) |
| Medium | 80 x 80dp | 28dp | 20dp (Compose `ShapeDefaults.LargeIncreased`) |
| Large | 96 x 96dp | 32dp token (Compose `LargeIconSize` = 36dp; source says the token is wrong) | 28dp (`CornerExtraLarge`) |
| Small (legacy) | 40 x 40dp | 24dp | 12dp (`CornerMedium`) |

- Margins from the window edge: 16dp.
- Elevation: Level3 (6dp) at rest, focus and press; Level4 (8dp) on hover. Nested in a navigation rail: Level0.

**Color**

| Style | Container / icon |
|---|---|
| Primary container (default) | primaryContainer / onPrimaryContainer |
| Secondary container | secondaryContainer / onSecondaryContainer |
| Tertiary container | tertiaryContainer / onTertiaryContainer |
| Primary | primary / onPrimary |
| Secondary | secondary / onSecondary |
| Tertiary | tertiary / onTertiary |

- State layers: hover 8%, focus 10%, press 10%. For non-default mappings, make the state layer the icon color.
- Icon contrast 3:1 with the container; container must stand out from its background.

**States & behavior**
- Appear: expands outward from its center; the icon can animate too.
- Scroll: stays in place. FABs move separately from content.
- Screen transitions: disappear and reappear; reappear only if relevant, in the same position.
- Tabs: briefly disappear and reappear when switching tabs. Don't animate the FAB with body content.
- Expand: container transform into any surface, or into a FAB menu. Can become an extended FAB in larger layouts.
- Never disable a FAB. If the action is unavailable, hide the FAB.

**Guidelines**
- Size by hierarchy: FAB in compact windows with other actions; medium FAB for most cases (compact, medium); large FAB for prominent actions, best in expanded and larger windows.
- Position: compact and medium: bottom trailing corner, above (or nested in) the navigation bar. Expanded: top of the navigation rail (upper leading area). See [navigation rail](navigation.md#navigation-rail).
- Icon: filled, clear, simple (add, message, edit). No badges or notifications on the container.

**Accessibility**
- Label describes the action ("Compose a new message"). Web: show a tooltip on hover and focus.
- Focus order: give the FAB priority (for example app bar -> navigation bar -> FAB).
- Keyboard: Tab focuses, Space or Enter activates.
- Don't fully hide another element's focus indicator with the FAB; partial overlap is OK.

Sources: https://m3.material.io/components/floating-action-button/overview · https://m3.material.io/components/floating-action-button/specs · https://m3.material.io/components/floating-action-button/guidelines · https://m3.material.io/components/floating-action-button/accessibility

## Extended FAB

Status: M3E updated (May 2025: small, medium, large sizes with larger type; baseline extended FAB and surface style not recommended) · Compose: `SmallExtendedFloatingActionButton`, `MediumExtendedFloatingActionButton`, `LargeExtendedFloatingActionButton` (overloads with `expanded`; + `ExtendedFloatingActionButton` baseline) · Tokens: ../tokens/component-tokens-actions.md#extendedfabsmall, #extendedfabmedium, #extendedfablarge, #extendedfabprimary

**Use / avoid**
- Use on long, scrolling screens that need persistent access to the main action (checkout), or when a label clarifies the action.
- One per screen. Don't use it as one option in a set of actions; use filled buttons there.
- Don't open a FAB menu from it.

**Variants & configurations**

| Variant | M3 | M3E |
|---|---|---|
| Small extended FAB | -- | Available |
| Medium extended FAB | -- | Available |
| Large extended FAB | -- | Available |
| Extended FAB (baseline, 56dp) | Available | Not recommended -> use small extended FAB |
| Surface color style | Available | Not recommended |

**Anatomy:** 1 container · 2 label text · 3 icon (optional).

**Measurements**

| Size | Height | Icon | Leading / trailing | Icon-label gap | Corner radius | Label type |
|---|---|---|---|---|---|---|
| Small | 56dp | 24dp | 16dp | 8dp | 16dp | titleMedium |
| Medium | 80dp | 28dp | 26dp | 16dp | 20dp (Compose `LargeIncreased`) | titleLarge |
| Large | 96dp | 32dp | 28dp | 20dp | 28dp | headlineSmall |
| Baseline | 56dp, min width 80dp | 24dp | 16dp | -- | 16dp | labelLarge |

- Margins: 16dp. Width hugs icon and label.
- Elevation and color: same as [FAB](#fab) (default primaryContainer / onPrimaryContainer; six mappings; Level3, hover Level4). Lowered variant (Compose tokens): Level1, hover Level2.

**States & behavior**
- Appear: enter/exit transition. Expand: container transform.
- Scroll: can collapse to a FAB on scroll down and expand on scroll up (or at the end of content). Collapse: shape changes, icon moves, label fades.
- Navigation rail: collapsed rail uses a FAB; expanded rail uses an extended FAB.

**Guidelines**
- Label: 1-2 words; plan for longer translations. Don't wrap or truncate.
- Icon optional; an icon without a label is not allowed.
- Compact and medium: bottom of the screen, centered or trailing. Expanded+: bottom right (LTR and RTL) or top of the navigation rail.
- Don't place it in the upper half of a mobile screen, over toolbars, on cards, or over another actionable element.
- Don't show it with a floating toolbar (a floating toolbar pairs with a FAB, not an extended FAB).
- Compact with one prominent action: large size can fit. Larger windows: medium or large.

**Accessibility**
- One focus stop for icon and label. No tooltip needed.
- The accessibility label starts with the visible label's first word ("Create a new invite" for "Create").
- Focus priority and keyboard as for the FAB.

Sources: https://m3.material.io/components/extended-fab/overview · https://m3.material.io/components/extended-fab/specs · https://m3.material.io/components/extended-fab/guidelines · https://m3.material.io/components/extended-fab/accessibility

## FAB menu

Status: M3E new (May 2025; replaces speed dial and stacked small FABs) · Compose: `FloatingActionButtonMenu` (+ `FloatingActionButtonMenuItem`, `ToggleFloatingActionButton`, `ToggleFloatingActionButtonDefaults`) · Tokens: ../tokens/component-tokens-actions.md#fabmenubaseline

**Use / avoid**
- Use to show 2-6 closely related actions from a FAB (for example under Share). Always open from a FAB, in the same place.
- Don't use with one item, with unrelated actions, from an extended FAB, or when the FAB sits next to a floating toolbar or navigation rail.

**Variants & configurations**

| Category | Option | M3 | M3E |
|---|---|---|---|
| Variant | FAB menu (one size for all FAB sizes) | -- | Available |
| Color set | Primary, secondary, tertiary | -- | Available |

**Anatomy:** 1 close button (replaces the FAB) · 2 menu items (label + icon).

**Measurements**

| Part | Value |
|---|---|
| Close button | 56 x 56dp, corner full, icon 20dp, Level3 |
| Close button to first item | 8dp |
| Item | height 56dp, corner full, leading/trailing 24dp, icon 24dp, icon-label 8dp, Level3 (same as medium button) |
| Between items | 4dp |
| Margins | 16dp; 24dp in large and extra-large windows |

- The close button and FAB share the top trailing corner as anchor. Larger FABs place the menu slightly higher.
- Items hug their content. Don't set fixed widths, truncate, or change shapes.

**Color**

| Set | Close button | Items | Pair with FAB style |
|---|---|---|---|
| Primary | primary / onPrimary | primaryContainer / onPrimaryContainer | primary, primary container |
| Secondary | secondary / onSecondary | secondaryContainer / onSecondaryContainer | secondary, secondary container |
| Tertiary | tertiary / onTertiary | tertiaryContainer / onTertiaryContainer | tertiary, tertiary container |

Compose: `ToggleFloatingActionButton` container animates primaryContainer -> primary and icon onPrimaryContainer -> onPrimary.

**States & behavior**
- Open: the FAB morphs into the close button; items use the enter/exit transition from the FAB's top trailing corner.
- Short windows (landscape phone): items scroll behind the close button; never obstruct it.
- Items can container-transform into any surface.
- Align to the trailing edge (left edge in RTL, mirrored). Keep the anchor corner at every window size.
- Web: uses the menu component; 4dp gap recommended.

**Guidelines**
- Always keep labels. Remove icons only if necessary.
- Use larger FABs in larger windows; the menu stays one size.

**Accessibility**
- Initial focus stays on the close button, then moves top to bottom through items.
- Android close button: label "Toggle menu", role button, state expanded/collapsed.
- Items: label = visible text, role button. Keyboard: Tab, Space or Enter.
- Web: follow FAB plus menu guidance; the FAB label describes the menu it opens.

Sources: https://m3.material.io/components/fab-menu/overview · https://m3.material.io/components/fab-menu/specs · https://m3.material.io/components/fab-menu/guidelines · https://m3.material.io/components/fab-menu/accessibility · https://developer.android.com/develop/ui/compose/components/fab-menu

## Segmented buttons

Status: Not recommended in M3E -> use the connected [button group](#button-groups) · Compose: `SingleChoiceSegmentedButtonRow`, `MultiChoiceSegmentedButtonRow`, `SegmentedButton` (+ `SegmentedButtonDefaults`) · Tokens: ../tokens/component-tokens-navigation.md#outlinedsegmentedbutton

**Use / avoid**
- Legacy only. For new M3E work use a connected button group with toggle buttons.
- Use for 2-5 choices: select an option, switch views, sort. More than 5: use chips.

**Variants & configurations**

| Variant | M3 | M3E |
|---|---|---|
| Single-select (radio-like) | Available | Not recommended |
| Multi-select (0 to all selected) | Available | Not recommended |

**Anatomy:** 1 segment · 2 container · 3 icon (optional) · 4 label text (optional) · 5 selected icon (checkmark).

**Measurements**

| Attribute | Value |
|---|---|
| Height | 40dp (each density step removes 4dp) |
| Width | from labels; segment = container width / segments |
| Outline | 1dp, corner full |
| Side padding | min 12dp |
| Gap between elements | 8dp |
| Icon | 18dp |
| Label | labelLarge, centered |
| Target | 48dp |

**Color:** outline `outline`; unselected content `onSurface`; selected container `secondaryContainer` with `onSecondaryContainer` content; disabled content `onSurface` at 38%, outline `onSurface` at 12%.

**States & behavior**
- With icon + label, the icon becomes a checkmark when selected.
- Set a maximum padding in large windows; don't span full width of large screens or panes.

**Guidelines**
- Keep labels short and of one type (all text or all icons). Don't wrap.
- Can sit on bottom sheets or full-screen dialogs. Keep margins from the viewport edge.

**Accessibility**
- Single-select: radio group semantics. Multi-select: checkbox semantics.
- Keyboard: Tab enters, arrows move between segments, Space or Enter selects/unselects.
- Initial focus: first segment (leftmost in LTR, rightmost in RTL), whatever the selection.
- Outline 3:1 against the surface; show selection with the checkmark plus color.

Sources: https://m3.material.io/components/segmented-buttons/overview · https://m3.material.io/components/segmented-buttons/specs · https://m3.material.io/components/segmented-buttons/guidelines · https://m3.material.io/components/segmented-buttons/accessibility
