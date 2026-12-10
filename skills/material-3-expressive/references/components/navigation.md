# Navigation components

Design specs for app bars, toolbars (and the legacy bottom app bar), navigation bar, navigation rail, the legacy navigation drawer, tabs and search. Load it to choose, size, color or place a bar, rail, tab row or search surface. Compose code lives in [../compose/components.md](../compose/components.md); exact token values live in [../tokens/component-tokens-navigation.md](../tokens/component-tokens-navigation.md). Window size classes: [../layout/adaptive-layout.md](../layout/adaptive-layout.md#breakpoints).

Contents: Choosing navigation · App bars · Toolbars · Navigation bar · Navigation rail · Navigation drawer · Tabs · Search

## Choosing navigation

Status: M3E guidance · Compose: see each section · Tokens: ../tokens/component-tokens-navigation.md

| Window class | Primary navigation | Notes |
|---|---|---|
| Compact | Navigation bar (vertical items) or modal expanded navigation rail | Never a standard (docked) rail |
| Medium | Navigation bar (horizontal items) or collapsed navigation rail | Rail if persistent vertical navigation matters more than vertical space |
| Expanded, large, extra-large | Navigation rail (collapsed, or expanded standard / modal) | Not a navigation bar |

- Show one primary navigation component at a time. Never show a navigation bar and a rail together.
- More than 5 destinations: modal expanded navigation rail (not a navigation bar).
- Navigation drawer: not recommended in M3E; use the expanded navigation rail.
- Tabs organize related content inside a page; they are not app-level navigation.
- App bar = page title and 1-2 page actions at the top. Toolbar = page actions (docked at the bottom, or floating).
- Navigation bar and docked toolbar both sit at the bottom: show the navigation bar on primary pages, a toolbar on subsequent pages.

Sources: https://m3.material.io/components/navigation-bar/guidelines · https://m3.material.io/components/navigation-rail/guidelines · https://m3.material.io/components/toolbars/guidelines

## App bars

Status: M3E updated (May 2025: renamed from top app bar; search app bar added; medium flexible and large flexible replace medium and large; small gains subtitle and centered text) · Compose: `TopAppBar` (small; `subtitle`, `titleHorizontalAlignment`), `MediumFlexibleTopAppBar`, `LargeFlexibleTopAppBar`, `AppBarWithSearch` (+ `TopAppBarDefaults.pinnedScrollBehavior / enterAlwaysScrollBehavior / exitUntilCollapsedScrollBehavior`; legacy `CenterAlignedTopAppBar`, `MediumTopAppBar`, `LargeTopAppBar`) · Tokens: ../tokens/component-tokens-navigation.md#appbar, #appbarsmall, #appbarmediumflexible, #appbarlargeflexible, #appbarmedium, #appbarlarge, #searchbar

**Use / avoid**
- Use for content and actions about the current page: navigation (Back, Menu), headline, image, 1-2 essential actions. Global controls (search, notifications) are allowed.
- Primary action alters or exits the page (Send, Save, Edit). Many actions: use a toolbar. Avoid an overflow menu in the app bar.
- Search app bar: home pages where search is key. Small: dense layouts or scrolled pages. Medium flexible: larger headline, collapses to small. Large flexible: emphasize the headline.

**Variants & configurations**

| Variant | M3 | M3E |
|---|---|---|
| Search app bar | -- | Available |
| Small | Available | Available |
| Center-aligned | Available | Merged into small -> use centered-text configuration |
| Medium flexible | -- | Available |
| Large flexible | -- | Available |
| Medium (baseline) | Available | Not recommended -> use medium flexible |
| Large (baseline) | Available | Not recommended -> use large flexible |
| Bottom app bar | Available | Not recommended -> use docked toolbar (see [Toolbars](#toolbars)) |
| Text alignment: leading (default) / centered | Leading only | Both |

**Anatomy:** 1 container · 2 leading button · 3 headline · 4 subtitle · 5 trailing icons. Options: image or logo, subtitle, one filled icon button. Search app bar: container, leading icon button, search container with hinted text, trailing icon or avatar inside and/or outside the search container.

**Measurements**

| Variant | Height | Headline type | Subtitle type |
|---|---|---|---|
| Search app bar | search container 56dp (`SearchBar` ContainerHeight) | bodyLarge (hinted text) | -- |
| Small | 64dp | titleLarge | labelMedium |
| Medium flexible | 112dp; 136dp with subtitle | headlineMedium | labelLarge |
| Large flexible | 120dp; 152dp with subtitle | displaySmall | titleMedium |
| Medium (baseline) | 112dp | headlineSmall | -- |
| Large (baseline) | 152dp | headlineMedium | -- |

- Leading and trailing space 4dp; space between icon buttons 0dp; icons 24dp; avatar 32dp.
- Flexible bars hug their text, so they grow with a subtitle or a second headline line. Collapsed height of medium/large flexible = small (64dp).
- Container: full window width, straight corners, never shorter than default.
- Search container: fill 100% of the space between leading and trailing elements up to 312dp, then grow to fill only 50% of that space.

**Color**

| Part | Role |
|---|---|
| Container (flat) | surface |
| Container (on scroll) | surfaceContainer |
| Headline | onSurface |
| Subtitle | onSurfaceVariant |
| Leading icon | onSurface |
| Trailing icons | onSurfaceVariant |
| Search container (search app bar) | surfaceContainer; on dark backgrounds surfaceBright |
| Search hinted text | onSurfaceVariant |

- Keep 3:1 contrast between search text and container when you change roles.
- Scroll separation is a color fill, not a shadow (the token `OnScrollContainerElevation` is Level2).

**States & behavior**
- Scroll: start the color of the background; fill with surfaceContainer when content scrolls under. The bar can stay fixed or hide on scroll down and reappear on scroll up.
- Transparent option: keep the container transparent on scroll so buttons float; then give icon buttons a filled container and consider narrow icon buttons (Back).
- Medium and large flexible bars compress into a small bar on scroll and stay small until the page returns to the top. Don't transform any bar into a search app bar.
- Selecting the search bar opens the search view ([Search](#search)).
- Resizing: trailing actions collapse into an overflow menu at small breakpoints and return at larger ones. Mirror for RTL.
- Can animate on and off screen together with another bar of controls (for example a row of chips).

**Guidelines**
- Leading button: menu (opens a modal expanded navigation rail) or Back.
- Headline: brief; can be leading or centered. Wrap to max 2 lines only in medium/large flexible; never wrap in small; never truncate.
- Trailing: up to 2 icon buttons, most used closest to the headline. Don't open a menu of more actions from them.
- Emphasis: make one trailing action a filled or tonal icon button (default or wide). Never use more than one filled or tonal button.
- Use filled icons; outlined icons are OK for unselected toggles.
- Logo: can replace the text in small bars; sits above the text in others.
- Search app bar: hinted text always contains "Search" (Search, Search inbox, Search Photos). Mobile: avatar plus up to 2 trailing icons; large screens up to 4. Leading element can be a product logo; don't use it to open the navigation rail.
- Don't use curved container shapes.

**Accessibility**
- Initial focus: the leading button. Tab moves between items; Space or Enter activates.
- Title label = visible title; add context if needed. Label icon buttons by action ("View on map").
- Keep access to actions when content scrolls.

Sources: https://m3.material.io/components/app-bars/overview · https://m3.material.io/components/app-bars/specs · https://m3.material.io/components/app-bars/guidelines · https://m3.material.io/components/app-bars/accessibility

## Toolbars

Status: M3E new (May 2025: docked toolbar replaces bottom app bar; floating toolbar added) · Compose: `FlexibleBottomAppBar` (docked), `HorizontalFloatingToolbar`, `VerticalFloatingToolbar` (+ overloads with `floatingActionButton`, `FloatingToolbarDefaults.standardFloatingToolbarColors / vibrantFloatingToolbarColors / exitAlwaysScrollBehavior / StandardFloatingActionButton / VibrantFloatingActionButton`; legacy `BottomAppBar`) · Tokens: ../tokens/component-tokens-navigation.md#dockedtoolbar, #floatingtoolbar, #bottomappbar

**Use / avoid**
- Use for actions on the current page; toolbars can hold many actions and show more in larger windows.
- Docked: full width at the bottom; global actions that stay the same across pages.
- Floating: floats above content; contextual actions for the page. Can act as local tabs between related subsequent pages.
- Don't show a docked toolbar with a navigation bar or other bottom-aligned element. Don't show a navigation bar and a toolbar with navigation controls together.

**Variants & configurations**

| Category | Option | M3 | M3E |
|---|---|---|---|
| Variant | Docked toolbar | -- | Available |
| Variant | Floating toolbar | -- | Available |
| Variant | Bottom app bar | Available | Not recommended -> use docked toolbar |
| Color | Standard (default) | Available as bottom app bar | Available |
| Color | Vibrant | -- | Available |
| Floating layout | Horizontal (default), vertical | -- | Available |
| Other | With FAB | Available as bottom app bar | Available (Compose: built-in for floating toolbar; elsewhere add separately) |

**Anatomy:** 1 container · 2 placed components in slots (icon buttons, buttons, text fields, images, custom).

**Measurements**

| Part | Docked | Floating |
|---|---|---|
| Height | 64dp | 64dp |
| Shape | none (straight) | full |
| Start / end padding | 16dp minimum | 8dp |
| Space between items | 32dp default (min 4dp, max 32dp) | 4dp |
| Margin from window edge | -- | horizontal 16dp min; vertical 24dp min |
| Bottom app bar (legacy) | 80dp, surfaceContainer | -- |

- All items: 48x48dp target minimum. Default: center-aligned, equal spacing.
- Floating width: only as wide as its items, up to the 16dp margins; extra actions go into a trailing overflow menu. Width can be capped.
- Elevation: the page says floating toolbars have elevation by default (remove it on a visually distinct background). Compose defaults: 0dp alone, Level1 (1dp) expanded with a FAB.

**Color**

| Part | Standard | Vibrant |
|---|---|---|
| Container | surfaceContainer | primaryContainer |
| Filled icon button | primary / onPrimary | primary / onPrimary |
| Selected toggle (tonal) | secondaryContainer / onSecondaryContainer | surfaceContainer / onSurface |
| Standard icon button | primary (page) | onPrimaryContainer |

- Standard: low emphasis, keeps focus on content. Vibrant: high emphasis, or signals a temporary mode (edit mode).
- Other color roles can create more or less emphasis.

**States & behavior**
- Docked: stays on scroll or animates offscreen.
- Floating: stays, animates offscreen, or collapses into one high-emphasis action (Compose: collapse to a FAB or key action). Don't collapse and scroll off at the same time.
- Docked resizing: always 100% width; compact: evenly spaced; medium+: center all items, or center a key action and push others to the edges. Web and large screens: docked can be rounded; dividers can group items; shrink height and use XS buttons only if vertical space is tight.
- Floating resizing: reveal more items as space grows. Vertical toolbars: not recommended in compact windows.
- Large windows: multiple floating toolbars on opposite edges can group actions (undo/redo vs editing tools). Compact: one toolbar only.
- RTL: mirror items; flip action order when order matters (keep Next on the trailing edge).

**Guidelines**
- Emphasize at most one action: filled/tonal icon button, custom color roles, wide/narrow icon buttons, or pairing with a FAB. Don't emphasize a button and a FAB together.
- Don't mix too many control types. Don't overload with controls.
- Don't use square icon buttons in floating toolbars (square is fine in docked).
- Docked: straight corners only. Floating: never past the window or pane edge.
- Vertical floating: no wide icon buttons; place it opposite the navigation rail and use the rail's centered configuration.
- Pair floating toolbars with a FAB, not an extended FAB. Don't use a FAB menu next to a toolbar.

**Accessibility**
- The container has no interaction. Web: `toolbar` role; mobile: generic container.
- Initial focus: first interactive element. Tab or arrows move; Space or Enter activates.
- Keep controls reachable when content scrolls or the toolbar collapses.

Sources: https://m3.material.io/components/toolbars/overview · https://m3.material.io/components/toolbars/specs · https://m3.material.io/components/toolbars/guidelines · https://m3.material.io/components/toolbars/accessibility

## Navigation bar

Status: M3E updated (May 2025: flexible navigation bar replaces baseline; shorter; horizontal items in medium windows; active label secondary) · Compose: `ShortNavigationBar` + `ShortNavigationBarItem` (`ShortNavigationBarArrangement.EqualWeight / Centered`, `NavigationItemIconPosition.Top / Start`); legacy `NavigationBar` + `NavigationBarItem` · Tokens: ../tokens/component-tokens-navigation.md#navigationbar, #navigationbarverticalitem, #navigationbarhorizontalitem

**Use / avoid**
- Use for 3-5 top-level destinations of equal importance on mobile or tablet (compact and medium windows).
- Destinations stay the same on every screen. Not for single tasks (viewing one email).
- Fewer than 3: use tabs. More than 5: use a modal expanded navigation rail or tabs. Not for desktop.

**Variants & configurations**

| Category | Option | M3 | M3E |
|---|---|---|---|
| Variant | Flexible navigation bar | -- | Available |
| Variant | Navigation bar (baseline, 80dp) | Available | Not recommended -> use flexible |
| Item layout | Vertical (default; compact) | Available | Available |
| Item layout | Horizontal (medium) | -- | Available |

**Anatomy:** 1 container · 2 icon · 3 label text · 4 active indicator · 5 small badge (optional) · 6 large badge (optional).

**Measurements**

| Part | Value |
|---|---|
| Container height | 64dp (baseline 80dp) |
| Vertical item indicator | 56 x 32dp, corner full |
| Horizontal item indicator | height 40dp, leading/trailing 16dp, corner full |
| Icon | 24dp |
| Icon-label space | 4dp |
| Label | labelMedium |

- Vertical items share the width equally (Compose `EqualWeight`). Horizontal items have a fixed width and stay centered; extra space goes to the ends (Compose `Centered`).
- Container spans 100% of the window width.

**Color**

| Part | Role |
|---|---|
| Container | surfaceContainer |
| Active indicator | secondaryContainer |
| Active icon | onSecondaryContainer |
| Active label | secondary |
| Inactive icon and label | onSurfaceVariant |
| Badges | see [communication.md](communication.md#badge) |

- State layers: hover 8%, focus 10%, press 10%. No shadow (token `ContainerElevation` reads Level2).

**States & behavior**
- Select: the icon fills and the indicator expands from the icon center on one axis; the destination opens with a top-level transition.
- Navigation can preserve state (scroll, tab, search) or reset it; preserve it when users switch often.
- Reselecting the active destination scrolls to top.
- No swipe between destinations.
- Scroll: can hide on scroll down and reveal on scroll up. Don't hide it while a screen reader is active.
- Can be temporarily covered (dialogs, sheets, keyboard); never permanently obstructed.
- Large text: the bar grows vertically; labels can wrap; full label visible up to 2x text size.

**Guidelines**
- Every item has a label (1-2 words). Don't remove, wrap, truncate or shrink labels.
- Active: filled icon and bold label; inactive: outlined icon and medium label. No filled icon: use a heavier weight.
- Active indicator on one destination only. Icons need 3:1 against the container. Don't use multiple or low-contrast colors.
- Badges sit at the upper trailing corner of the icon.
- Place the FAB above the bar, trailing-aligned. Don't cover the bar with a FAB.
- Don't scroll the items or change their positions.

**Accessibility**
- Initial focus: first item. Tab moves between items; Space or Enter selects.
- Label = destination name; make it more descriptive when the visible text is ambiguous ("Music library" for "Library").
- Compose items expose the tab role.

Sources: https://m3.material.io/components/navigation-bar/overview · https://m3.material.io/components/navigation-bar/specs · https://m3.material.io/components/navigation-bar/guidelines · https://m3.material.io/components/navigation-bar/accessibility

## Navigation rail

Status: M3E updated (May 2025: collapsed rail replaces baseline rail; expanded rail replaces the navigation drawer) · Compose: `WideNavigationRail`, `ModalWideNavigationRail` (`hideOnCollapse`), `WideNavigationRailItem` (+ `rememberWideNavigationRailState`, `WideNavigationRailValue.Collapsed / Expanded`); legacy `NavigationRail` + `NavigationRailItem` · Tokens: ../tokens/component-tokens-navigation.md#navigationrailcollapsed, #navigationrailexpanded, #navigationrailverticalitem, #navigationrailhorizontalitem, #navigationrailcolor, #navigationrailbaselineitem

**Use / avoid**
- Collapsed: 3-7 destinations along the leading edge in medium to extra-large windows. Never hide it. Medium with few destinations: a navigation bar may fit better. Compact: navigation bar.
- Expanded standard: beside content in large windows with space; can show secondary destinations.
- Expanded modal: overlaps content; opened from a menu icon; for dense layouts or many destinations, and on compact screens.
- Immersive experiences: the expanded rail can be fully hidden until the menu icon is selected.

**Variants & configurations**

| Category | Option | M3 | M3E |
|---|---|---|---|
| Variant | Collapsed | -- | Available |
| Variant | Expanded | -- | Available |
| Variant | Navigation rail (baseline) | Available | Not recommended -> use collapsed |
| Expanded layout | Standard (default), modal | Available as navigation drawer | Available |
| Expanded behavior | Hide when collapsed | -- | Available |
| Item alignment | Top or center group | Available | Available |

**Anatomy:** 1 container · 2 menu (optional) · 3 FAB or extended FAB (optional) · 4 icon · 5 active indicator · 6 label text · 7 large badge + label (optional) · 8 small badge (optional) · divider (optional).

**Measurements**

| Part | Collapsed | Expanded |
|---|---|---|
| Width | 96dp (narrow 80dp) | 220-360dp |
| Top space | 44dp | 44dp |
| Item layout | vertical: indicator 56 x 32dp, icon-label 4dp, leading/trailing 16dp, labelMedium | horizontal: indicator height 56dp, start 16dp, icon-label 8dp, labelLarge |
| Space between items | 4dp | -- |
| Shape / elevation | none / Level0 | standard: none / Level0; modal: 16dp (`CornerLarge`) / Level2 |
| Icon | 24dp | 24dp |

- The expanded indicator hugs icon and label. Its touch target always spans the full rail width.
- Baseline item tokens: item height 64dp, indicator corner full, header minimum 40dp.

**Color**

| Part | Role |
|---|---|
| Container | surface (fill optional; page offers surfaceContainer); modal expanded: surfaceContainer |
| Active indicator | secondaryContainer |
| Active icon | onSecondaryContainer |
| Active label | secondary (vertical items), onSecondaryContainer (horizontal items) |
| Inactive icon and label | onSurfaceVariant |
| State layers | onSecondaryContainer |
| Badge | error / onError |

- Without a container fill, all items still need 3:1 contrast. Use at most two colors for destinations.

**States & behavior**
- Menu icon toggles collapsed <-> expanded; the icon changes to show it can collapse. Page content resizes to fit.
- On expand, the FAB becomes an extended FAB; extra destinations can appear.
- Select: icon fills, indicator expands from the icon center, top-level transition.
- Vertical scroll: destinations stay fixed. Horizontal scroll: rail can stay or scroll away; separate it with a divider or Level1 elevation.
- Predictive back (Android): only for the modal expanded rail; it pops off the window edge.
- Adaptive: rail -> navigation bar when the window shrinks to compact; never show both.

**Guidelines**
- Always vertical, on the leading edge (right in RTL), outside panes.
- Menu and FAB always top-aligned; destinations top or center (center on tablets for reach). Don't put the FAB below the items.
- FAB in the rail: resting elevation Level0. Don't use a logo that looks like a button or opens the rail.
- Labels: one word; break into two lines if necessary. Don't truncate, ellipsize or shrink type.
- Active: filled icon; no filled icon: semibold.
- Badges: on the icon's upper right in collapsed; next to the label in expanded.
- To mimic the old drawer, the expanded indicator can be overridden to fill the width.
- Tabs can be used together with a rail.

**Accessibility**
- Initial focus: first interactive item (menu, FAB or first destination). Tab moves from menu/FAB to items; Tab or arrows move between items; Space or Enter selects.
- Label = adjacent text; add context if ambiguous ("Recent images").
- Large text: items grow vertically; full labels visible up to 2x.

Sources: https://m3.material.io/components/navigation-rail/overview · https://m3.material.io/components/navigation-rail/specs · https://m3.material.io/components/navigation-rail/guidelines · https://m3.material.io/components/navigation-rail/accessibility

## Navigation drawer

Status: Not recommended in M3E -> use the expanded [navigation rail](#navigation-rail) · Compose: `ModalNavigationDrawer`, `DismissibleNavigationDrawer`, `PermanentNavigationDrawer` (+ `ModalDrawerSheet`, `DismissibleDrawerSheet`, `PermanentDrawerSheet`, `NavigationDrawerItem`, `rememberDrawerState`) · Tokens: ../tokens/component-tokens-navigation.md#navigationdrawer

**Use / avoid**
- Legacy only. Baseline guidance: 5+ top-level destinations, 2+ hierarchy levels, quick switching between unrelated destinations.
- Don't combine with another primary navigation component.

**Variants & configurations**

| Variant | Use (baseline) | M3E |
|---|---|---|
| Standard (permanent or dismissible) | Expanded, large, extra-large windows | Not recommended -> expanded rail (standard) |
| Modal | Compact and medium; any window | Not recommended -> expanded rail (modal) |

**Anatomy:** 1 sheet · 2 headline / section label (optional) · 3 icon (optional) · 4 label · 5 badge label · 6 active indicator · 7 divider · 8 scrim (modal).

**Measurements**

| Attribute | Value |
|---|---|
| Container | width 360dp, height 100% |
| Shape | end corners 16dp (0, 16, 16, 0); bottom drawer top corners `CornerLarge` |
| Active indicator | 336 x 56dp, corner 28dp (full) |
| Side padding | 28dp |
| Indicator padding | 12dp |
| Icon | 24dp |
| Label / headline | labelLarge / titleSmall |

**Color:** standard container surface (Level0); modal container surfaceContainerLow (Level1) with scrim; active indicator secondaryContainer; active icon and label onSecondaryContainer; inactive onSurfaceVariant; headline onSurfaceVariant.

**States & behavior**
- Modal dismiss: select an item, tap the scrim, or swipe toward the anchoring edge.
- Contents scroll independently; body content stays still. Enter/exit transition.

**Guidelines**
- Start edge only. Full-width dividers between groups, not between items.
- Icons for all destinations or none. Don't wrap or shrink labels; truncate if needed.

**Accessibility**
- Initial focus: first item. Tab enters; arrows move; Space or Enter selects and moves focus to the opened section.
- Web: below 320 CSS px wide, swap the drawer for a navigation bar.

Sources: https://m3.material.io/components/navigation-drawer/overview · https://m3.material.io/components/navigation-drawer/specs · https://m3.material.io/components/navigation-drawer/guidelines · https://m3.material.io/components/navigation-drawer/accessibility

## Tabs

Status: M3 baseline; the tabs pages list no M3E change · Compose: `PrimaryTabRow`, `SecondaryTabRow`, `PrimaryScrollableTabRow`, `SecondaryScrollableTabRow` (+ `Tab`, `LeadingIconTab`, `TabRowDefaults.PrimaryIndicator / SecondaryIndicator`) · Tokens: ../tokens/component-tokens-navigation.md#primarynavigationtab, #secondarynavigationtab

**Use / avoid**
- Use to organize related content at the same hierarchy level. Not for sequential content.
- Primary tabs: top of the content pane under the app bar; main content destinations; use when one set is needed.
- Secondary tabs: within a content area, below primary tabs, for a second level.

**Variants & configurations**

| Category | Option |
|---|---|
| Variant | Primary, secondary |
| Layout | Fixed (all visible), scrollable |
| Content | Label, icon, icon + label (stacked), inline icon + label; optional badge |

**Anatomy:** 1 container · 2 icon (optional) · 3 badge (optional) · 4 label · 5 divider · 6 active indicator.

**Measurements**

| Attribute | Value |
|---|---|
| Container height, label only | 48dp token (page: 47dp; the 1dp divider sits inside the height) |
| Container height, icon + label | 64dp token (page: 63dp) |
| Icon | 24dp |
| Divider | 1dp |
| Primary indicator | 3dp high, corners 3, 3, 0, 0; min length 24dp; inset 2dp each side |
| Secondary indicator | 2dp high, full tab width |
| Inline icon to text | 8dp |
| Text to badge | 4dp |
| Badge overlap on stacked icon | 6dp |
| Scrollable first-tab offset | 52dp from the leading edge |
| Label | titleSmall |

- Fixed tabs: equal widths, each as wide as the widest tab; fluid margin; centered or leading-aligned. Avoid more than 4 fixed tabs in compact windows.
- Scrollable tabs: width = label length; keep padding consistent.

**Color**

| Part | Primary | Secondary |
|---|---|---|
| Container | surface | surface |
| Active label / icon | primary | onSurface |
| Inactive label / icon | onSurfaceVariant | onSurfaceVariant |
| Active indicator | primary | primary |
| Divider | outlineVariant (secondary token `DividerColor` reads surfaceVariant) | outlineVariant |

- Inactive hover, focus, press: content onSurface.

**States & behavior**
- One active tab; active and inactive tabs take hover, focus, press states.
- Fixed tabs: tap a tab or swipe the content area. Avoid swipeable content (maps, swipe-to-dismiss lists) under swipeable tabs.
- Scrolling content: tabs stay fixed at the top or scroll away and return on scroll up. When attached to an app bar, they move as one unit; don't scroll tabs behind the app bar.
- Don't loop scrollable tabs infinitely.

**Guidelines**
- Labels short, clearly related to the title. Second line allowed with truncation; prefer scrollable tabs for long labels.
- Icons for all tabs or none. Icon-only tabs only with universally recognized icons.
- Badge content: max 4 characters including "+"; clear it after the content is viewed.
- Container spans the full window width.

**Accessibility**
- Arrows (or Tab) move between tabs; Space or Enter activates. Don't navigate with Space or Enter.
- Label icon-only tabs descriptively ("Video format media content").
- Don't apply density by default; keep 48x48 targets.
- Compose tabs expose the tab role.

Sources: https://m3.material.io/components/tabs/overview · https://m3.material.io/components/tabs/specs · https://m3.material.io/components/tabs/guidelines · https://m3.material.io/components/tabs/accessibility

## Search

Status: M3E updated (Feb 2025: search bar and search view renamed "search"; contained style; bar widens when focused; gaps between result groups) · Compose: `SearchBar` (state-based) + `SearchBarDefaults.InputField`, `ExpandedFullScreenSearchBar`, `ExpandedDockedSearchBar`, `ExpandedFullScreenContainedSearchBar`, `ExpandedDockedSearchBarWithGap`, `AppBarWithSearch` (+ `rememberSearchBarState`; opt-ins in [../compose/components.md](../compose/components.md)) · Tokens: ../tokens/component-tokens-navigation.md#searchbar, #searchview

**Use / avoid**
- Use when a product has many items to manage (files, messages).
- Entry point: search bar for one view ("Search your messages"); [search app bar](#app-bars) when search is the primary global function; search icon button when search is secondary.
- Focused search can be its own destination from the navigation bar.

**Variants & configurations**

| Category | Option | M3 | M3E |
|---|---|---|---|
| Style | Contained (filled container separates bar from results) | -- | Available |
| Style | Divided (divider separates bar from results) | Available | Not recommended -> use contained |
| Layout | Full-screen (default in compact) | Available | Available |
| Layout | Docked (medium and expanded) | Available | Available |

**Anatomy:** 1 search bar container · 2 leading icon · 3 supporting (hinted) text · 4 avatar or trailing icon (optional) · 5 input text · 6 container for suggestions and results (empty by default; fill with lists).

**Measurements**

| Part | Value |
|---|---|
| Search bar | height 56dp; width 360-720dp; corner full |
| Bar side padding | unfocused 24dp, focused 12dp (bar widens on focus) |
| Icon to label | 4dp from the tap target |
| Avatar | 30dp, corner full |
| Docked view | width 360-720dp; height 240dp to 2/3 of screen; corner 28dp (`CornerExtraLarge`); header 56dp |
| Full-screen view | full width and height; corner none; header 72dp (token) |
| Bar inside focused view | padding 16dp each side |
| Type | input and hinted text bodyLarge |

**Color**

| Part | Role |
|---|---|
| Search bar container | surfaceContainerHigh |
| Hinted / supporting text | onSurfaceVariant |
| Input text | onSurface |
| Leading icon | onSurface (token; page lists onSurfaceVariant) |
| Trailing icon | onSurfaceVariant |
| Full-screen view container | surfaceContainerLow (bar stays surfaceContainerHigh) |
| Docked view container | surfaceContainerHigh |
| Divider (divided style) | outline |

- Don't put surfaceContainerHigh on a surfaceContainer background; keep surface containers more than one step apart.

**States & behavior**
- Selecting the bar opens focused search: show history before typing, suggestions or results while typing, or wait until a query runs.
- Back releases focus, clears suggestions and restores the bar.
- Results appear in a list under the bar and scroll beneath it. Input text stays visible but unfocused after querying. Run a search with Enter or by picking a suggestion.
- Scroll: the bar scrolls away and returns on scroll up, or stays fixed.
- Adaptive: full-screen in compact; docked (with scrim over content) in larger windows. The bar stays in its pane, near the searchable content.
- Predictive back (Android): the search surface detaches from the edge and scales with the gesture.

**Guidelines**
- Hinted text says what can be searched ("Search replies").
- Leading: navigation icon button (menu, arrow) or a non-functional search icon.
- Trailing: 1-2 icons (voice search, location, profile, overflow); an avatar plus at most one icon button. Focused search may add a clear icon.
- Suggestions and results: lists with leading icons, category labels (Recent, Contacts), avatars, filter chips; separate groups with gaps.
- Keep the contained container shape the same in focused and unfocused states.

**Accessibility**
- Initial focus: leading icon button, else the text field.
- Label = hinted text. Role: text field (Android), search field (iOS).
- Announce suggestions and results when they appear; results read as a list.
- Keyboard: Tab / Shift+Tab between elements; Space or Enter activates the field; arrows move through results.
- Show a clear searching status (search icon or "Results" label).

Sources: https://m3.material.io/components/search/overview · https://m3.material.io/components/search/specs · https://m3.material.io/components/search/guidelines · https://m3.material.io/components/search/accessibility
