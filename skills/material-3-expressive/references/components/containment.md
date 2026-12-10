# Containment components

Design specs for cards, carousels, dialogs, bottom and side sheets, dividers, lists and menus; load it to choose, size, color or lay out a surface that holds content. Compose code lives in [../compose/components.md](../compose/components.md).

Contents: Cards · Carousel · Dialogs · Bottom sheets · Side sheets · Divider · Lists · Menus

## Cards

Status: M3 baseline; the card pages list no M3E change · Compose: `Card`, `ElevatedCard`, `OutlinedCard` (+ `CardDefaults`; each has an `onClick` overload) · Tokens: ../tokens/component-tokens-containment.md#elevatedcard, #filledcard, #outlinedcard

**Use / avoid**
- Use for content and actions about one subject; a card can be the entry point to more detail.
- Show cards in a grid, vertical list or carousel.
- Don't force content into cards when spacing, headlines or dividers give a simpler hierarchy. On compact windows, consider a list instead.

**Variants & configurations**

| Variant | M3 | M3E | Emphasis |
|---|---|---|---|
| Elevated | Available | Available | Shadow; more separation than filled |
| Filled | Available | Available | Subtle; least emphasis |
| Outlined | Available | Available | Visual boundary |

- Directly actionable card: the whole card is one action; it has no buttons or links inside.
- Non-actionable card: a container for buttons, links and controls. Don't put actions on an actionable surface.

**Anatomy:** 1 container (only required part) · 2 image/thumbnail/video · 3 buttons · 4 supporting text · 5 subhead · 6 headline. Optional: dividers, overflow menu (top- or bottom-trailing corner), selection controls, chips, sliders.

**Measurements**

| Part | Value |
|---|---|
| Shape | `shape.CornerMedium` (12dp) |
| Side padding | 16dp |
| Space between cards | 8dp max |
| Icon size | 24dp |
| Text alignment | start |

**Color & elevation**

| Part / state | Elevated | Filled | Outlined |
|---|---|---|---|
| Container | `surfaceContainerLow` | `surfaceContainerHighest` | `surface` |
| Outline | - | - | `outlineVariant` 1dp (focus `onSurface`; disabled `outline` at 0.12) |
| Elevation rest / hover / dragged | 1 / 3 / 8dp | 0 / 1 / 6dp | 0 / 1 / 6dp |
| Disabled container | `surface` at 0.38 | `surfaceVariant` at 0.38 | - |
| Icon | `primary` | `primary` | `primary` |
| Focus indicator | `secondary` | `secondary` | `secondary` |

**States & behavior**
- States: hovered, focused, pressed, dragged, disabled. Only actionable cards show hover and ripple.
- Cards in a collection share one resting elevation; raise elevation while dragging. A picked-up card sits above everything except app bars and navigation.
- Expand: container transform to full screen; reserve for expressive hero moments.
- Swipe: one swipe action per card (dismiss, archive, flag).
- Mobile: no scrolling inside a card; expand it instead. Desktop: content may scroll inside a card.
- Put filter and sort controls outside the collection.

**Guidelines**
- Do: keep hierarchy clear and easy to scan.
- Don't: let a moving card push other elements away.
- Don't: put swipeable content (image carousel, pagination) in a card.
- Caution: avoid text on images; if needed, add a scrim or bounding shape for contrast.

**Accessibility**
- Directly actionable card: one tab stop; role button or link.
- Non-actionable card: not a tab stop, no role; each inner action is a tab stop (order: heading, image, body, primary button, secondary button).
- Provide a single-pointer alternative for drag and swipe (for example a menu with Move and Delete).
- Hide decorative images from screen readers.

Sources: https://m3.material.io/components/cards/specs · https://m3.material.io/components/cards/guidelines · https://m3.material.io/components/cards/accessibility

## Carousel

Status: M3; uncontained multi-aspect ratio layout added Nov 2025 (the page doesn't label it M3E) · Compose: `HorizontalMultiBrowseCarousel`, `HorizontalUncontainedCarousel`, `HorizontalCenteredHeroCarousel` (+ `rememberCarouselState`, `CarouselDefaults`, `Modifier.carouselParallaxScrollEffect` `@ExperimentalMaterial3Api`) · Tokens: none in the Compose token tables

**Use / avoid**
- Use for a scrollable collection of visual items (images, video) with brief optional labels.
- Use a card collection or the uncontained layout when items need a lot of text.
- Keep items fully visible on screen, except in uncontained layouts.

**Variants & configurations**

| Layout | Use | Scrolling | Compose |
|---|---|---|---|
| Multi-browse | Browse many visual items (photos) | Snap | `HorizontalMultiBrowseCarousel` |
| Uncontained | Custom or text-heavy items; traditional carousel | Default (free) | `HorizontalUncontainedCarousel` |
| Uncontained multi-aspect ratio | Items with different widths, 9:16 to 16:9 | Default | `Modifier.carouselParallaxScrollEffect` on `LazyRow` |
| Hero | Spotlight one large item + one small item (compact) | Snap, one item at a time | none dedicated |
| Center-aligned hero | Large centered item, small items on both sides | Snap | `HorizontalCenteredHeroCarousel` |
| Full-screen | Vertical immersive feeds; portrait, compact/medium only | Snap only | none dedicated |

- All layouts are available in M3 and M3E. Layouts can be start- or center-aligned.

**Anatomy:** 1 container · 2 large item (max width adjustable) · 3 medium item (dynamic) · 4 small item (40-56dp) · 5 item text (optional; full title on large, hidden on medium, abbreviated on small).

**Measurements**

| Layout | Side padding | Top/bottom | Between items | Item corner |
|---|---|---|---|---|
| Multi-browse, hero, center-aligned hero | 16dp | 8dp | 8dp | 28dp |
| Uncontained, multi-aspect | 16dp leading only; items bleed over padding | 8dp | 8dp | 28dp |
| Full-screen | 0dp (edge to edge) | 0dp | 16dp | none listed |

- Small item width 40-56dp (`CarouselDefaults.MinSmallItemSize`/`MaxSmallItemSize`). Compose `ItemSpacing` default is 0dp: set 8dp to match the spec.
- Compact: show up to three items; more only if they stay recognizable. Max two text lines on compact unless the background is plain.

**Color:** item container `surface`. States: enabled, hovered, focused, pressed, disabled.

**States & behavior**
- Tap changes the item shape slightly and shows a ripple.
- Items change size while moving through the carousel; visuals parallax at a different speed than the container.
- Larger windows show more items.
- Reduced motion: remove parallax, keep all items the same size, extend to window edges.

**Guidelines**
- Do: set a large item size where images and text stay readable.
- Do: add "Show all" below a carousel without a header (4dp padding), or an arrow icon button (48dp) next to the header; both open a vertical page of all items.
- Don't: place buttons or arrows inside, beside or over the carousel; place them above or below.
- Don't: use multi-browse for text-heavy or complex imagery; don't use full-screen in landscape or with default scrolling.

**Accessibility**
- On vertically scrolling pages, give a way to see all items without horizontal scrolling (not needed for full-screen).
- Keyboard: Tab focuses the first item (not the container); Tab/arrows move between items; Up/Down leave the carousel; Space/Enter activate.
- Label the container; item labels state the position and total ("2 of 10").

Sources: https://m3.material.io/components/carousel/specs · https://m3.material.io/components/carousel/guidelines · https://m3.material.io/components/carousel/accessibility · https://developer.android.com/develop/ui/compose/components/carousel

## Dialogs

Status: M3 baseline; the dialog pages list no M3E change · Compose: `AlertDialog` (+ `BasicAlertDialog`, `AlertDialogDefaults`); full-screen: no M3 composable, use `Dialog` with `DialogProperties(usePlatformDefaultWidth = false)` · Tokens: ../tokens/component-tokens-containment.md#dialog, #scrim

**Use / avoid**
- Use for prompts that block the flow and need a decision, task or acknowledgement (confirm a high-risk delete).
- Use a snackbar for low/medium priority; a menu is a less disruptive alternative. Use dialogs sparingly.

**Variants & configurations**

| Variant | M3 | M3E | Use |
|---|---|---|---|
| Basic | Available | Available | Alerts, quick selection, confirmation; can hold lists, date and time pickers |
| Full-screen | Available | Available | Multi-step tasks; keyboard input; changes not saved instantly; content opens more dialogs. Compact windows only |

- At medium and expanded windows, swap full-screen for basic.

**Anatomy**
- Basic: 1 container · 2 icon (optional) · 3 headline (optional) · 4 supporting text · 5 divider (optional) · 6 buttons · scrim.
- Full-screen: 1 container · 2 header · 3 close icon · 4 headline (optional) · 5 confirm button · 6 divider (optional).

**Measurements**

| Part | Basic | Full-screen |
|---|---|---|
| Shape | `shape.CornerExtraLarge` (28dp) | 0dp |
| Width | 280-560dp | window width (max 560dp on spec page) |
| Padding | 24dp all sides | 24dp top/sides |
| Icon -> title / title -> body / body -> actions | 16 / 16 / 24dp | - |
| Between buttons | 8dp | 8dp between elements |
| Header / bottom action bar height | - | 56dp / 56dp |
| Icon | 24dp | 24dp close icon |
| Alignment | centered with icon; start-aligned without | headline start-aligned |
| Elevation | Level3 (6dp) | - |
| Type | headline `type.headlineSmall`; text `type.bodyMedium`; actions `type.labelLarge` | - |

**Color**

| Part | Role |
|---|---|
| Container | `surfaceContainerHigh` |
| Icon | `secondary` |
| Headline | `onSurface` |
| Supporting text | `onSurfaceVariant` |
| Action labels (all states) | `primary` |
| Scrim | `scrim` at 0.32 |

**States & behavior**
- Appear with the enter/exit transition; a FAB can container-transform into a full-screen dialog.
- Basic dialogs center by default; on expanded windows they may be custom-positioned, keeping a 56dp margin to window edges.
- Avoid scrolling. If content scrolls, pin title at top and buttons at bottom; background doesn't scroll.
- Only full-screen dialogs can have other dialogs on top.
- Closing a full-screen dialog with unsaved changes: confirm discard with a basic dialog.

**Guidelines**
- Do: write a clear headline statement or question. Avoid apology, alarm ("Warning!") or "Are you sure?".
- Do: align buttons to the trailing edge, confirming action at the edge, dismissive action before it. When stacked, confirm goes above dismiss.
- Do: use max two actions: one = acknowledge; two = confirm + dismiss.
- Do: disable confirm until a choice is made; never disable dismiss.
- Don't: add a third action like "Learn more" that leaves the dialog.
- Full-screen: name the confirm action by its result ("Send", "Create"), not "Done/OK"; never disable it; make the close "X" the only app-bar navigation.
- Errors: show field errors inline; show general errors (network) in a basic dialog when confirm fails.

**Accessibility**
- Initial focus: first interactive element. Tab/Shift+Tab cycle inside; Space/Enter activate; Esc closes.
- Label the dialog with its headline. Web basic dialogs use the alert dialog role.
- At 200% text, headlines must fit in four lines; else give one-tap access to the full text.

Sources: https://m3.material.io/components/dialogs/specs · https://m3.material.io/components/dialogs/guidelines · https://m3.material.io/components/dialogs/accessibility

## Bottom sheets

Status: M3 baseline; the sheet pages list no M3E change · Compose: `ModalBottomSheet` (+ `BottomSheetScaffold` for standard, `BottomSheet` in-tree sheet, `BottomSheetDefaults.DragHandle`, `rememberBottomSheetState` (`rememberModalBottomSheetState` is deprecated in 1.5.0); all `@ExperimentalMaterial3Api`) · Tokens: ../tokens/component-tokens-containment.md#sheetbottom, #scrim

**Use / avoid**
- Use for secondary content and actions anchored to the bottom, on compact and medium windows.
- Modal: alternative to menus or simple dialogs on mobile, especially long action lists or items with descriptions and icons.
- On expanded windows/desktop, swap for a side sheet, dialog or menu. If used on desktop, detach it from the bottom edge.

**Variants & configurations**

| Variant | M3 | M3E | Behavior |
|---|---|---|---|
| Standard | Available | Available | Coexists with the main UI, no scrim (music player, map details); preset heights from preview to full |
| Modal | Available | Available | Above a scrim; blocks the app until dismissed or acted on |
| Drag handle | Available | Available | Optional; toggles preset heights |

**Anatomy:** 1 container (only required part) · 2 drag handle (optional) · 3 list items · 4 dividers · 5 media · 6 scrim (modal only).

**Measurements**

| Part | Value |
|---|---|
| Width | full window width up to 640dp (`BottomSheetDefaults.SheetMaxWidth`) |
| Top margin | 72dp; 56dp when window > 640dp |
| Side margins when window > 640dp | 56dp |
| Shape | `shape.CornerExtraLargeTop` (28dp top corners); minimized: none |
| Drag handle | 32 x 4dp, centered, 16dp padding above and below; 48dp touch target |
| Elevation | Level1 (1dp) |
| Modal initial height | max 50% of screen height |
| Standard peek height (Compose) | 56dp |

**Color**

| Part | Role |
|---|---|
| Container | `surfaceContainerLow` |
| Drag handle | `onSurfaceVariant` |
| Scrim (modal) | `scrim` at 0.32 (Android system UI may handle it) |
| Focus indicator | `secondary` |

**States & behavior**
- Modal dismiss: tap an item or action, tap the scrim, swipe down, or tap the close icon in a full-screen sheet.
- Content taller than 50%: pull to full screen, then scroll inside. Sheets may also scroll horizontally on their own.
- Drag handle: drag or select to cycle preset heights or close.
- Predictive back: sheet detaches from the side edges and previews the previous screen; release to commit.
- Full-height standard sheet: add a collapse icon in an app bar.

**Guidelines**
- Do: keep content secondary; span the full width on mobile.
- Do: show a close affordance in a full-screen modal sheet.
- Medium/expanded: keep the max width (overridable); for complex flows prefer a non-transient surface.

**Accessibility**
- Resizing must not need gestures: selecting the drag handle cycles heights; if no handle, add a button.
- Keyboard: Tab focuses the drag handle; Space/Enter toggle heights.
- Label only the drag handle; role button.

Sources: https://m3.material.io/components/bottom-sheets/specs · https://m3.material.io/components/bottom-sheets/guidelines · https://m3.material.io/components/bottom-sheets/accessibility · https://developer.android.com/develop/ui/compose/components/bottom-sheets

## Side sheets

Status: M3 baseline; the sheet pages list no M3E change · Compose: none (page: unavailable on Compose, Flutter and web; MDC-Android only) · Tokens: none in the Compose token tables

**Use / avoid**
- Standard: supplementary content and actions beside primary content on medium/expanded windows (filters, photo details). Stays visible while people use the main content.
- Modal: preferred on compact windows; must be dismissed to reach content behind.
- Desktop: a side sheet with no scrim for tools and configuration panels.

**Variants & configurations**

| Variant | M3 | M3E | Notes |
|---|---|---|---|
| Standard | Available | Available | No scrim; body area shrinks to fit the sheet |
| Modal | Available | Available | Scrim; 16dp corner radius; can become standard on larger windows |

**Anatomy:** 1 container · 2 headline · 3 close icon button (highly recommended) · 4 back icon button (optional) · 5 divider (optional) · 6 content · 7 action buttons (optional) · 8 scrim (modal).

**Measurements**

| Part | Value |
|---|---|
| Max width | 400dp; spans the screen height |
| Side padding | 24dp (16dp start padding with a back icon, modal) |
| Between top elements | 12dp |
| Bottom action area | 72dp high; 16dp top, 24dp bottom padding; start-aligned |
| Detached margin | 16dp |
| Modal corner | 16dp |

**Color**

| Part | Standard | Modal |
|---|---|---|
| Container | `surface` | `surfaceContainerLow` |
| Headline, icons | `onSurfaceVariant` | `onSurfaceVariant` |
| Divider/outline | `outlineVariant` | - |
| Scrim | - | `scrim` |

**States & behavior**
- Place on the trailing (right) edge, away from navigation; mirror in RTL. May inset 16dp.
- Scrolls vertically, independent of the page. Never scroll horizontally.
- Predictive back: sheet detaches from top and bottom edges and scales with the gesture.

**Guidelines**
- Do: always offer a close icon button.
- Do: use a divider between actions and content, or user- and system-generated content.
- Don't: inset far beyond the margin; it hides content and makes scrolling unclear.

**Accessibility**
- Role: dialog. Tab focuses the first enabled icon button; Space/Enter activate.
- Without a close button, people can't tell whether the sheet is transient.

Sources: https://m3.material.io/components/side-sheets/overview · https://m3.material.io/components/side-sheets/specs · https://m3.material.io/components/side-sheets/guidelines · https://m3.material.io/components/side-sheets/accessibility

## Divider

Status: M3 baseline; the divider pages list no M3E change · Compose: `HorizontalDivider`, `VerticalDivider` (+ `DividerDefaults`; `Divider` is deprecated) · Tokens: ../tokens/component-tokens-containment.md#divider

**Use / avoid**
- Use thin lines to group content when open space can't do it. Group things; don't separate each item.
- Use sparingly; repeated list items often need only spacing.

**Variants & configurations**

| Variant | M3 | M3E | Use |
|---|---|---|---|
| Full-width | Available | Available | Separate unrelated sections; interactive vs non-interactive areas in a card |
| Inset | Available | Available | Separate related content; align with anchors (icons, avatars) |
| Middle-inset | Available | Available | Inset on both sides (spec values only) |
| Vertical | Available | Available | Side-by-side content on large screens |

**Anatomy:** 1 line.

**Measurements**

| Part | Value |
|---|---|
| Thickness | 1dp |
| Full-width | 100% |
| Inset | leading 16dp, trailing 0dp (guidelines page says "equally indented from both sides") |
| Middle-inset | 16dp both sides |
| Margin above / below | 8dp / 8dp |
| Divider to supporting text | 4dp |

**Color:** `outlineVariant`.

**Guidelines**
- Do: combine full-width (different kinds of content) and inset (nested items) to show hierarchy.
- Don't: make dividers bold or overuse them.

**Accessibility:** decorative; no contrast minimum.

Sources: https://m3.material.io/components/divider/overview · https://m3.material.io/components/divider/specs · https://m3.material.io/components/divider/guidelines · https://m3.material.io/components/divider/accessibility

## Lists

Status: M3E updated: expressive list (Dec 2025) recommended; baseline list "Not recommended in M3E -> use expressive lists" · Compose: `ListItem` (standard style) and `SegmentedListItem` (segmented style), each with plain, `onClick`, `selected` and `checked` overloads (+ `ListItemDefaults.shapes()`, `segmentedShapes(index, count)`, `segmentedColors()`, `SegmentedGap`; all stable) · Tokens: ../tokens/component-tokens-containment.md#list, #expandedlist, #reorderlist, #reveallist

**Use / avoid**
- Use for a continuous vertical index of text and images, to find an item and act on it, or to select discrete items.
- Order logically (alphabetical, numerical); keep items short; keep element positions the same in every row.
- Caution: avoid visuals in the center of a row.
- At larger windows, consider list-detail side by side, two columns, cards or a carousel.

**Variants & configurations**

| Category | Configuration | M3 | M3E |
|---|---|---|---|
| Variant | Expressive list | -- | Available |
| Variant | Baseline list | Available | Not recommended; use expressive |
| Style | Standard | Available | Available |
| Style | Segmented (filled items with gaps, rounded group) | -- | Available |
| Selection | Single-action, multi-action, single-select, multi-select | Available | Available |
| Interaction | Expand/collapse, swipe to reveal (Android Views only) | Available | Available |

- One selection mode per list at a time.
- Single-select: radio buttons. Multi-select: checkboxes or switches. Single-action: whole row is one action, no nested actions. Multi-action: primary action plus 2-3 trailing secondary actions.
- Expressive lists are Compose and MDC-Android only; on web they build on baseline lists.

**Anatomy:** required: container, label text. Optional: overline, trailing text, supporting text, trailing icon, divider, leading avatar, leading icon, leading media (image/video), selection control.
- Slots: leading (avatar, checkbox, icon, image, radio, switch, video thumbnail), content (widest, middle; label + supporting text, optional badge/icon/inline label), trailing (checkbox, icon, icon button, radio, switch, trailing text). Slots need custom code and must keep list accessibility.

**Measurements**

| Part | Value |
|---|---|
| Item height (tallest element) | 56 / 72 / 88dp (one / two / three lines) |
| Padding | leading 16dp, trailing 16dp, top 10dp, bottom 10dp, between elements 12dp |
| Segmented gap | 2dp (`ListItemDefaults.SegmentedGap`) |
| Expressive shape, unselected | 4dp inner corners (`shape.CornerExtraSmall`), 16dp outer corners of the group (`shape.CornerLarge`) |
| Expressive shape, selected / pressed / focused / dragged | 16dp all corners (`shape.CornerLarge`); hovered 12dp (`shape.CornerMedium`) |
| Baseline shape | none (square); selected baseline 16dp |
| Leading/trailing icon | 20dp expressive; 24dp baseline |
| Leading avatar | 40dp, `shape.CornerFull`, label `type.titleMedium` |
| Leading image | 56 x 56dp; expressive `shape.CornerSmall` (8dp) |
| Leading video | small 100 x 56dp, large 114 x 64dp; `shape.CornerSmall` |
| Type | label `type.bodyLarge`; supporting `type.bodyMedium`; overline and trailing text `type.labelSmall` |
| Baseline layout | label 16dp start; trailing element 24dp end (page); top-aligned when 88dp+ or 3+ lines |
| Touch targets | 48dp |
| Divider inset | 16dp each side (tokens); baseline page: 16dp left, 24dp right |

**Color**

| Part | Enabled | Selected | Dragged (reorder) |
|---|---|---|---|
| Container | `surface` | `secondaryContainer` | `tertiaryContainer`, Level4 (8dp) |
| Label | `onSurface` | `onSecondaryContainer` | `onTertiaryContainer` |
| Supporting, overline, trailing text | `onSurfaceVariant` | `onSecondaryContainer` | `onTertiaryContainer` |
| Leading/trailing icon | `onSurfaceVariant` | `onSecondaryContainer` | `onTertiaryContainer` |
| Leading avatar | `primaryContainer` / `onPrimaryContainer` | - | - |
| Divider | `outlineVariant` | - | - |

- Disabled: content `onSurface` at 0.38; selected-disabled container `onSurface` at 0.38.
- Reorder drop zone: `surfaceContainerLow`. Reveal actions: action button `primary`/`onPrimary`; icon buttons `secondaryContainer`/`onSecondaryContainer`, `shape.CornerFull`.
- Expand: expanded item `surface`, `shape.CornerLarge`; expanded trailing icon container `surfaceContainer` (`shape.CornerFull`).
- With image content, consider a content-based color scheme.

**States & behavior**
- States (default and selected): enabled, disabled, hovered, focused, pressed, dragged. Selection applies to the whole item, including its control.
- Selection morphs corners from 4dp inner to 16dp all round.
- Expand: items with children expand like a folder (container transform).
- Swipe (Android Views only): primary action is the final end-aligned option; full swipe triggers it.

**Guidelines**
- Do: use gaps with filled items to define a group; limit dividers to uncontained or complex lists.
- Do: keep supporting text 1-3 lines; line length 40-60 characters (up to 120 on large screens).
- Do: use trailing icons for status only; use an icon button for a trailing action.
- Don't: put more than one selection control in one item.
- Don't: vary element positions between rows.

**Accessibility**
- Don't rely on color alone for selection; add a checkmark, radio, checkbox or other cue.
- Single-action lists: focus goes to the selected item if any, else the first; arrows move and wrap.
- Multi-action lists: only actions take focus; arrows move between actions and items.
- Keyboard: Tab enters/leaves the list; Space/Enter select or activate.
- Compose roles: single-select item = Radio button, multi-select item = Checkbox, on the whole item. Non-selectable lists have no role.
- Swipe needs an alternative (more icon, long press). Slots need 48 x 48dp targets.

Sources: https://m3.material.io/components/lists/specs · https://m3.material.io/components/lists/guidelines · https://m3.material.io/components/lists/accessibility

## Menus

Status: M3E updated: vertical menus (Nov 2025) recommended; baseline menu still available · Compose: `DropdownMenu` (baseline) and `DropdownMenuPopup` + `DropdownMenuGroup` + `DropdownMenuItem`/`SelectableDropdownMenuItem`/`CheckableDropdownMenuItem` (vertical; + `MenuDefaults.itemShape(index, count)`, `groupShape(index, count)`, `itemVibrantColors()`, `selectableItemVibrantColors()`, `groupVibrantContainerColor`; all stable) · Tokens: ../tokens/component-tokens-containment.md#segmentedmenu, #standardmenu, #vibrantmenu, #menu

**Use / avoid**
- Use for a temporary set of actions or choices: overflow, select, text-field dropdown, context menu (right-click, long press).
- Use a toolbar for actions that must stay visible.
- Compact: consider a bottom sheet for long items. Medium/expanded and desktop: prefer menus in context.

**Variants & configurations**

| Category | Configuration | M3 | M3E |
|---|---|---|---|
| Variant | Vertical menu (rounded) | -- | Available |
| Variant | Baseline menu (square corners) | Available | Available |
| Color | Standard (surface-based) | Available | Available |
| Color | Vibrant (tertiary-based; use sparingly) | -- | Available |
| Layout | Standard | Available | Available |
| Layout | Grouped (gaps between groups) | -- | Available |

- Selection: single-select (new choice clears old) or multi-select (menu stays open).
- Submenus: open beside the parent item without overlap; best on large screens. Page note: not available on Compose (the 1.5.0 `DropdownMenuPopup` docs include a cascading-menus sample).

**Anatomy (vertical):** 1 container · 2 menu item · 3 leading icon · 4 item text · 5 trailing icon · 6 badge · 7 trailing text (shortcut) · 8 supporting text · 9 group label text · 10 gap · 11 divider (all optional except 1, 2, 4).

**Measurements**

| Part | Vertical (M3E tokens) | Baseline |
|---|---|---|
| Container shape | `shape.CornerLarge` (16dp) | `shape.CornerExtraSmall` (4dp) |
| Item height | 44dp min | 48dp |
| Item shape | 4dp; first/last item 12dp outer corners (`CornerMedium`); selected 12dp | - |
| Item padding | 16dp leading/trailing, 8dp top/bottom, 12dp between | 12dp sides, 12dp between |
| Icons | 20dp | 24dp |
| Group | padding 4dp; middle group `shape.CornerSmall` (8dp); first/last group 16dp outer, 8dp inner; gap 2dp | - |
| Width | - | 112-280dp |
| Divider | 1dp, 8dp above/below | same |
| Elevation | Level2 (3dp) | Level2 (3dp) |
| Type | item `type.bodyLarge`; supporting `type.bodyMedium`; trailing text `type.labelSmall` | - |

**Color**

| Part | Standard | Vibrant | Baseline |
|---|---|---|---|
| Container | `surfaceContainerLow` | `tertiaryContainer` | `surfaceContainer` |
| Item text | `onSurface` | `onTertiaryContainer` | `onSurface` |
| Icons, supporting, trailing text | `onSurfaceVariant` | `onTertiaryContainer` (hover/focus/press icons `tertiary`) | `onSurfaceVariant` |
| Selected item container | `tertiaryContainer` | `tertiary` | `secondaryContainer` |
| Selected item content | `onTertiaryContainer` | `onTertiary` | `onSecondaryContainer` |
| Disabled content | `onSurface` at 0.38 | `onTertiaryContainer` at 0.38 | - |
| Focus indicator | `secondary` | `secondary` | `secondary` |

**States & behavior**
- States: enabled, disabled, hovered, focused, pressed, active (item showing a submenu).
- Selected items change shape and color; focused submenu corners round more, unfocused round less.
- The trigger keeps its look plus a pressed state while the menu is open; picking an item doesn't change the trigger icon.
- Position below, beside or over the trigger; reposition to stay on screen. Enter/exit transition ties the menu to its trigger; dense desktop UIs may open instantly.
- Scroll when items don't fit; show a persistent scrollbar.
- With a text field (combo box/autocomplete), highlight or filter matches while typing.
- Close on selection, Esc, outside tap or system back.

**Guidelines**
- Do: group related actions with a gap (more expressive) or a divider (subtler). Use one or two gaps at most and keep their size.
- Do: use dividers, not gaps, in scrolling menus and text-field dropdowns.
- Do: show unavailable actions as disabled, not removed.
- Don't: put buttons, switches or other direct actions inside an item.
- Slots: simple content only (images, progress, color swatches), same item padding, 48 x 48dp targets.

**Accessibility**
- Selection by default changes shape and color (3:1 between selected and unselected); add a checkmark as a second cue.
- Focus goes to the first item on open. Disabled items take focus but can't be selected; gaps and dividers never take focus.
- Keyboard: Space/Enter open or select; Up/Down move; Left/Right open/close submenus; letters jump to items; Esc closes.
- Label = item text; mark item icons decorative. Compose role: generic actionable element.

Sources: https://m3.material.io/components/menus/specs · https://m3.material.io/components/menus/guidelines · https://m3.material.io/components/menus/accessibility
