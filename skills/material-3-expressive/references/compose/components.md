# Compose components (material3 1.5.0)

One minimal, compiling snippet per component in its M3 Expressive form, with the opt-ins it needs. Load it when you write or fix Compose UI code for a component. Specs and design rules live in `../components/`; token values in `../tokens/`.

Contents: Scaffold · Buttons · Toggle buttons · Icon buttons · Button groups · Split button · FAB and extended FAB · FAB menu · Floating toolbar · Top app bars · FlexibleBottomAppBar · ShortNavigationBar · WideNavigationRail · Tabs · Search · Cards · Carousel · Dialogs · Bottom sheets · Lists · Menus · Snackbar · Tooltips · Loading indicator · Progress indicators · Chips · Checkbox, radio, switch · Sliders · Text fields · Date and time pickers · Scroll fields

Rules for every snippet:
- No opt-in unless the snippet shows one. Opt-in and deprecation lists: [api-status.md](api-status.md).
- Snippets rely only on wildcard imports of `material3`, `foundation`, `foundation.layout`, `runtime`, `ui`, `animation` and `material.icons.filled`; anything else is fully qualified. `kotlin-fragment` blocks show the wiring left out (`nestedScroll`, `semantics`, `launch`).
- Use `rememberSaveable` for state that must survive rotation; snippets use `remember` to stay short.
- Icon-only controls need a `contentDescription`.

## Scaffold

`Scaffold(topBar, bottomBar, snackbarHost, floatingActionButton, floatingActionButtonPosition = FabPosition.End, containerColor = background, contentWindowInsets, content: (PaddingValues) -> Unit)`. Apply the `PaddingValues` to the content root (or a lazy list's `contentPadding`) so content clears the bars and system insets. Connect a collapsing app bar with `Modifier.nestedScroll(scrollBehavior.nestedScrollConnection)`. The developer.android.com sample uses `BottomAppBar`; in M3E use a docked or floating toolbar instead ([FlexibleBottomAppBar](#flexiblebottomappbar), [Floating toolbar](#floating-toolbar)).

<!-- snippet: compose-c-scaffold -->
```kotlin
import androidx.compose.ui.input.nestedscroll.nestedScroll

@Composable
fun InboxScreen(items: List<String>, onCompose: () -> Unit) {
    val scrollBehavior = TopAppBarDefaults.enterAlwaysScrollBehavior()
    val snackbarHostState = remember { SnackbarHostState() }
    Scaffold(
        modifier = Modifier.nestedScroll(scrollBehavior.nestedScrollConnection),
        topBar = { TopAppBar(title = { Text("Inbox") }, scrollBehavior = scrollBehavior) },
        snackbarHost = { SnackbarHost(snackbarHostState) },
        floatingActionButton = {
            MediumFloatingActionButton(onClick = onCompose) {
                Icon(Icons.Filled.Edit, contentDescription = "Compose")
            }
        },
    ) { innerPadding ->
        LazyColumn(contentPadding = innerPadding) {
            items(items) { item -> ListItem { Text(item) } }
        }
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/components/scaffold

## Buttons

M3E updated: sizes XS 32, S 40, M 56, L 96, XL 136dp; round or square; press morph. Pass `shapes` to get the morphing overload. Size shape, padding, icon and text together with the `…For(height)` helpers. Small buttons use 16dp side padding (24dp: not recommended in M3E). Tokens: [../tokens/component-tokens-actions.md](../tokens/component-tokens-actions.md).

<!-- snippet: compose-c-buttons -->
```kotlin
@Composable
fun SaveCancelButtons(onSave: () -> Unit, onCancel: () -> Unit) {
    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        OutlinedButton(onClick = onCancel, shapes = ButtonDefaults.shapes()) { Text("Cancel") }
        Button(onClick = onSave, shapes = ButtonDefaults.shapes()) { Text("Save") }
    }
}

@Composable
fun MediumCtaButton(onClick: () -> Unit) {
    val height = ButtonDefaults.MediumContainerHeight
    Button(
        onClick = onClick,
        shapes = ButtonDefaults.shapesFor(height),
        modifier = Modifier.heightIn(height),
        contentPadding = ButtonDefaults.contentPaddingFor(height, hasStartIcon = true),
    ) {
        Icon(Icons.Filled.Add, contentDescription = null, modifier = Modifier.size(ButtonDefaults.iconSizeFor(height)))
        Spacer(Modifier.size(ButtonDefaults.iconSpacingFor(height)))
        Text("Start trial", style = ButtonDefaults.textStyleFor(height))
    }
}
```

`ButtonDefaults.shapes(shape = ButtonDefaults.squareShape)` gives the square variant. All five button types have the `shapes` overload. Use one medium or larger button per screen, for the main action.

Sources: https://developer.android.com/develop/ui/compose/components/button · https://m3.material.io/components/buttons/overview

## Toggle buttons

M3E new. `ToggleButton`, `ElevatedToggleButton`, `FilledTonalToggleButton`, `OutlinedToggleButton`. Checked state changes color and shape (round when unchecked, square when checked by default). `buttonSize` (`ToggleButtonSize.ExtraSmall` … `ExtraLarge`) and the `icon` slot set height, padding and icon size for you. Role is `Checkbox`. Use filled toggles sparingly, ideally one per page.

<!-- snippet: compose-c-toggle-button -->
```kotlin
@Composable
fun FollowToggleButton() {
    var following by remember { mutableStateOf(false) }
    ToggleButton(
        checked = following,
        onCheckedChange = { following = it },
        buttonSize = ToggleButtonSize.Medium,
        icon = { Icon(if (following) Icons.Filled.Check else Icons.Filled.Add, contentDescription = null) },
    ) {
        Text(if (following) "Following" else "Follow")
    }
}
```

Reverse the shapes (square unchecked, round checked) with `shapes = ToggleButtonShapes(shape = ToggleButtonDefaults.checkedShape, pressedShape = ToggleButtonDefaults.pressedShape, checkedShape = ToggleButtonDefaults.shape)`.

Sources: https://developer.android.com/develop/ui/compose/components/button · https://m3.material.io/components/buttons/overview

## Icon buttons

M3E updated: five sizes, three widths (`IconButtonWidthOption.Narrow`, `Uniform` default, `Wide`), round or square, press and checked morph. `shapes = IconButtonDefaults.shapes()` on `IconButton`, `FilledIconButton`, `FilledTonalIconButton`, `OutlinedIconButton`; `IconButtonDefaults.toggleableShapes()` on the `*IconToggleButton` variants.

<!-- snippet: compose-c-icon-buttons -->
```kotlin
@Composable
fun FavoriteIconToggle() {
    var checked by remember { mutableStateOf(false) }
    FilledIconToggleButton(
        checked = checked,
        onCheckedChange = { checked = it },
        shapes = IconButtonDefaults.toggleableShapes(),
        modifier = Modifier.size(
            IconButtonDefaults.mediumContainerSize(IconButtonDefaults.IconButtonWidthOption.Wide),
        ),
    ) {
        Icon(
            Icons.Filled.Favorite,
            contentDescription = "Favorite",
            modifier = Modifier.size(IconButtonDefaults.mediumIconSize),
        )
    }
}
```

Add a tooltip to icon-only buttons whose meaning is not obvious ([Tooltips](#tooltips)).

Sources: https://developer.android.com/develop/ui/compose/components/icon-button · https://m3.material.io/components/icon-buttons/overview

## Button groups

M3E new. Two kinds:
- Standard `ButtonGroup`: the pressed button widens, neighbors shrink, items that do not fit go to the overflow menu. Add items only through `clickableItem`, `toggleableItem` or `customItem`. Keep the group on one line.
- Connected group: `ToggleButton`s with `ButtonGroupDefaults.connected{Leading,Middle,Trailing}ButtonShapes()`. Replaces segmented buttons (segmented buttons: not recommended in M3E). Do not use it when no button toggles.

<!-- snippet: compose-c-button-group -->
```kotlin
@Composable
fun EditorActionGroup(onAction: (String) -> Unit) {
    ButtonGroup(
        overflowIndicator = { menuState -> ButtonGroupDefaults.OverflowIndicator(menuState = menuState) },
    ) {
        listOf("Bold", "Italic", "Underline", "Strike", "Code", "Link").forEach { label ->
            clickableItem(onClick = { onAction(label) }, label = label)
        }
    }
}

@Composable
fun PeriodConnectedGroup(options: List<String>, selected: Int, onSelect: (Int) -> Unit) {
    Row(horizontalArrangement = Arrangement.spacedBy(ButtonGroupDefaults.ConnectedSpaceBetween)) {
        options.forEachIndexed { index, label ->
            ToggleButton(
                checked = selected == index,
                onCheckedChange = { onSelect(index) },
                shapes = when (index) {
                    0 -> ButtonGroupDefaults.connectedLeadingButtonShapes()
                    options.lastIndex -> ButtonGroupDefaults.connectedTrailingButtonShapes()
                    else -> ButtonGroupDefaults.connectedMiddleButtonShapes()
                },
                modifier = Modifier.weight(1f),
            ) { Text(label) }
        }
    }
}
```

For single select, give each item the radio role (the Android sample does this); multi select keeps the default checkbox role:

```kotlin-fragment
modifier = Modifier.weight(1f).semantics { role = Role.RadioButton }
```

Sources: https://developer.android.com/develop/ui/compose/components/button-group · https://m3.material.io/components/button-groups/overview

## Split button

M3E new. A leading action plus a trailing toggle that opens related options; the trailing icon rotates and the shape changes when checked. Sizes XS to XL. Variants: `SplitButtonDefaults.LeadingButton`/`TrailingButton` (filled), `Tonal…`, `Elevated…`, `Outlined…`; do not mix variants in one split button. The 1.5.0 release notes name a `SplitButton` composable, but the 1.5.0 sources have only `SplitButtonLayout` (not deprecated).

<!-- snippet: compose-c-split-button -->
```kotlin
@Composable
fun SaveSplitButton(onSave: () -> Unit, onSaveAs: () -> Unit) {
    var menuOpen by remember { mutableStateOf(false) }
    Box {
        SplitButtonLayout(
            leadingButton = { SplitButtonDefaults.LeadingButton(onClick = onSave) { Text("Save") } },
            trailingButton = {
                SplitButtonDefaults.TrailingButton(checked = menuOpen, onCheckedChange = { menuOpen = it }) {
                    val rotation by animateFloatAsState(if (menuOpen) 180f else 0f, label = "arrow")
                    Icon(
                        Icons.Filled.KeyboardArrowDown,
                        contentDescription = "More save options",
                        modifier = Modifier.size(SplitButtonDefaults.TrailingIconSize).graphicsLayer { rotationZ = rotation },
                    )
                }
            },
        )
        DropdownMenu(expanded = menuOpen, onDismissRequest = { menuOpen = false }) {
            DropdownMenuItem(text = { Text("Save as…") }, onClick = { menuOpen = false; onSaveAs() })
        }
    }
}
```

Announce the menu state on the trailing button: `Modifier.semantics { stateDescription = if (menuOpen) "Expanded" else "Collapsed" }`.

Sources: https://developer.android.com/develop/ui/compose/components/split-button · https://m3.material.io/components/split-button/overview

## FAB and extended FAB

M3E updated. Sizes: `FloatingActionButton` 56dp, `MediumFloatingActionButton` 80dp (M3E new, recommended for most cases), `LargeFloatingActionButton` 96dp. Not recommended in M3E: `SmallFloatingActionButton` (use a larger FAB), surface-color FABs, the baseline `ExtendedFloatingActionButton` (use `SmallExtendedFloatingActionButton`; `Medium…`/`LargeExtendedFloatingActionButton` also exist).

<!-- snippet: compose-c-fab -->
```kotlin
@Composable
fun NewItemFab(onClick: () -> Unit) {
    MediumFloatingActionButton(onClick = onClick) {
        Icon(
            Icons.Filled.Add,
            contentDescription = "New item",
            modifier = Modifier.size(FloatingActionButtonDefaults.MediumIconSize),
        )
    }
}
```

Extended: `SmallExtendedFloatingActionButton(text = { Text("Compose") }, icon = { Icon(…) }, onClick, expanded = !scrolling)`. Hide any FAB on scroll with `Modifier.animateFloatingActionButton(visible = …, alignment = Alignment.BottomEnd)`; it uses the motion scheme springs.

Sources: https://developer.android.com/develop/ui/compose/components/fab · https://m3.material.io/components/floating-action-button/overview · https://m3.material.io/components/extended-fab/overview

## FAB menu

M3E new. Replaces speed dials and stacked small FABs. The FAB morphs into a close button; 2 to 6 related actions open above it. One menu size for all FAB sizes. Not used with extended FABs. Items compose on first expand (1.6.0-alpha01).

<!-- snippet: compose-c-fab-menu -->
```kotlin
@Composable
fun ReplyFabMenu(modifier: Modifier = Modifier) {
    var expanded by remember { mutableStateOf(false) }
    val actions = listOf(Icons.Filled.Edit to "Reply", Icons.Filled.Share to "Forward", Icons.Filled.Star to "Star")
    FloatingActionButtonMenu(
        expanded = expanded,
        modifier = modifier,
        button = {
            ToggleFloatingActionButton(checked = expanded, onCheckedChange = { expanded = it }) {
                val icon by remember { derivedStateOf { if (checkedProgress > 0.5f) Icons.Filled.Close else Icons.Filled.Add } }
                Icon(
                    icon,
                    contentDescription = if (expanded) "Close menu" else "Open menu",
                    modifier = with(ToggleFloatingActionButtonDefaults) { Modifier.animateIcon({ checkedProgress }) },
                )
            }
        },
    ) {
        actions.forEach { (icon, label) ->
            FloatingActionButtonMenuItem(
                onClick = { expanded = false },
                icon = { Icon(icon, contentDescription = null) },
                text = { Text(label) },
            )
        }
    }
}
```

Accessibility (Android sample): put the toggle first in traversal (`semantics { traversalIndex = -1f }`), set `stateDescription` Expanded/Collapsed, and close the menu on Back (`BackHandler(expanded) { expanded = false }` from `androidx.activity.compose`).

Sources: https://developer.android.com/develop/ui/compose/components/fab-menu · https://m3.material.io/components/fab-menu/overview

## Floating toolbar

M3E new. `HorizontalFloatingToolbar` / `VerticalFloatingToolbar` for contextual actions of the page. Colors: `FloatingToolbarDefaults.standardFloatingToolbarColors()` (low emphasis) or `vibrantFloatingToolbarColors()` (high emphasis, for example edit mode). Pair with `FloatingToolbarDefaults.VibrantFloatingActionButton` / `StandardFloatingActionButton`. Keep it fully on screen; do not show it together with a navigation bar; vertical toolbars are not recommended in compact windows.

<!-- snippet: compose-c-floating-toolbar -->
```kotlin
@Composable
fun EditorFloatingToolbar(onAdd: () -> Unit, modifier: Modifier = Modifier) {
    HorizontalFloatingToolbar(
        expanded = true,
        floatingActionButton = {
            FloatingToolbarDefaults.VibrantFloatingActionButton(onClick = onAdd) {
                Icon(Icons.Filled.Add, contentDescription = "Add")
            }
        },
        modifier = modifier,
        colors = FloatingToolbarDefaults.vibrantFloatingToolbarColors(),
    ) {
        IconButton(onClick = {}) { Icon(Icons.Filled.Edit, contentDescription = "Edit") }
        IconButton(onClick = {}) { Icon(Icons.Filled.Share, contentDescription = "Share") }
    }
}
```

Collapse to the `content` slot while the list scrolls down (toolbar overload with `leadingContent`/`trailingContent`):

```kotlin-fragment
LazyColumn(modifier = with(FloatingToolbarDefaults) {
    Modifier.floatingToolbarVerticalNestedScroll(expanded, onExpand = { expanded = true }, onCollapse = { expanded = false })
}) { … }
HorizontalFloatingToolbar(expanded, leadingContent = { … }, trailingContent = { … }, modifier = Modifier.align(Alignment.BottomCenter).offset(y = -FloatingToolbarDefaults.ScreenOffset)) { … }
```

To slide the toolbar off screen instead of collapsing it, pass the same behavior to the container and the toolbar:

```kotlin-fragment
val exitAlways = FloatingToolbarDefaults.exitAlwaysScrollBehavior(exitDirection = FloatingToolbarExitDirection.Bottom)
Scaffold(modifier = Modifier.nestedScroll(exitAlways)) { … HorizontalFloatingToolbar(…, scrollBehavior = exitAlways) … }
```

`Modifier.floatingScrollBehavior()` is deprecated; use `floatingScrollBehaviorModifier`.

Sources: https://developer.android.com/develop/ui/compose/components/floating-toolbar · https://m3.material.io/components/toolbars/overview

## Top app bars

M3E: `MediumFlexibleTopAppBar` and `LargeFlexibleTopAppBar` replace `MediumTopAppBar` / `LargeTopAppBar` (baseline medium and large: not recommended). Flexible bars add `subtitle` and `titleHorizontalAlignment` (`Alignment.Start` or `Alignment.CenterHorizontally`). `TopAppBar(title, subtitle, …, titleHorizontalAlignment)` gives the small bar the same options. No opt-in in 1.5.0.

<!-- snippet: compose-c-flexible-top-app-bar -->
```kotlin
@Composable
fun InboxTopBar(
    unread: Int,
    backIcon: ImageVector,
    onBack: () -> Unit,
    scrollBehavior: TopAppBarScrollBehavior,
) {
    LargeFlexibleTopAppBar(
        title = { Text("Inbox") },
        subtitle = { Text("$unread unread") },
        navigationIcon = { IconButton(onClick = onBack) { Icon(backIcon, contentDescription = "Back") } },
        actions = { IconButton(onClick = {}) { Icon(Icons.Filled.MoreVert, contentDescription = "More options") } },
        scrollBehavior = scrollBehavior,
    )
}
```

```kotlin-fragment
val scrollBehavior = TopAppBarDefaults.exitUntilCollapsedScrollBehavior()
Scaffold(
    modifier = Modifier.nestedScroll(scrollBehavior.nestedScrollConnection),
    topBar = { InboxTopBar(unread, backIcon, onBack, scrollBehavior) },
) { padding -> LazyColumn(contentPadding = padding) { … } }
```

Scroll behaviors: `exitUntilCollapsedScrollBehavior()`, `enterAlwaysScrollBehavior()`, `pinnedScrollBehavior()`. Pass the list's `ScrollableState` (`LazyListState`, `ScrollState`) to `enterAlways…`/`pinned…` for reversed or pre-scrolled lists.

Sources: https://developer.android.com/develop/ui/compose/components/app-bars · https://m3.material.io/components/app-bars/overview

## FlexibleBottomAppBar

M3E docked toolbar: replaces `BottomAppBar` (baseline bottom app bar: not recommended). Shorter, flexible arrangement. `AppBarRow` moves items that do not fit into an overflow menu.

<!-- snippet: compose-c-flexible-bottom-app-bar -->
```kotlin
@Composable
fun DocumentBottomBar(onAction: (String) -> Unit) {
    val actions = listOf(Icons.Filled.Edit to "Edit", Icons.Filled.Share to "Share", Icons.Filled.Delete to "Delete")
    FlexibleBottomAppBar(horizontalArrangement = BottomAppBarDefaults.FlexibleFixedHorizontalArrangement) {
        AppBarRow {
            actions.forEach { (icon, label) ->
                clickableItem(
                    onClick = { onAction(label) },
                    icon = { Icon(icon, contentDescription = label) },
                    label = label,
                )
            }
        }
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/components/app-bars · https://m3.material.io/components/toolbars/overview

## ShortNavigationBar

M3E: the flexible navigation bar; replaces `NavigationBar` (baseline: not recommended). 3 to 5 destinations. Vertical items on compact windows; on medium windows use `iconPosition = NavigationItemIconPosition.Start` and `arrangement = ShortNavigationBarArrangement.Centered`. Public since 1.4.0.

<!-- snippet: compose-c-short-navigation-bar -->
```kotlin
@Composable
fun AppBottomBar(labels: List<String>, icons: List<ImageVector>, selected: Int, onSelect: (Int) -> Unit) {
    ShortNavigationBar {
        labels.forEachIndexed { index, label ->
            ShortNavigationBarItem(
                selected = selected == index,
                onClick = { onSelect(index) },
                icon = { Icon(icons[index], contentDescription = null) },
                label = { Text(label) },
            )
        }
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/components/navigation-bar · https://m3.material.io/components/navigation-bar/overview

## WideNavigationRail

M3E: collapsed `WideNavigationRail` replaces `NavigationRail`; the expanded rail replaces the navigation drawer (drawers: not recommended in M3E). 3 to 7 destinations. The header button must announce expanded or collapsed. `ModalWideNavigationRail` overlaps content, has a scrim, and `hideOnCollapse = true` makes it dismissible with predictive back. Public since 1.4.0.

<!-- snippet: compose-c-wide-navigation-rail -->
```kotlin
@Composable
fun AppRail(labels: List<String>, icons: List<ImageVector>, selected: Int, onSelect: (Int) -> Unit) {
    var expanded by remember { mutableStateOf(false) }
    val state = rememberWideNavigationRailState()
    LaunchedEffect(expanded) { if (expanded) state.expand() else state.collapse() }
    WideNavigationRail(
        state = state,
        header = {
            IconButton(onClick = { expanded = !expanded }) {
                Icon(Icons.Filled.Menu, contentDescription = if (expanded) "Collapse rail" else "Expand rail")
            }
        },
    ) {
        labels.forEachIndexed { index, label ->
            WideNavigationRailItem(
                selected = selected == index,
                onClick = { onSelect(index) },
                icon = { Icon(icons[index], contentDescription = null) },
                label = { Text(label) },
                railExpanded = state.targetValue == WideNavigationRailValue.Expanded,
            )
        }
    }
}
```

Modal variant: `ModalWideNavigationRail(state = state, hideOnCollapse = true) { WideNavigationRailItem(…, railExpanded = true) }`; open it with `state.expand()` from a menu button and collapse it after a selection.

With `material3-adaptive-navigation-suite`, `NavigationSuiteScaffold` picks bar or rail by window size.

Sources: https://developer.android.com/develop/ui/compose/components/navigation-rail · https://m3.material.io/components/navigation-rail/overview · https://m3.material.io/components/navigation-drawer/overview

## Tabs

No M3E change in the sources. Use `PrimaryTabRow` (under the top app bar) or `SecondaryTabRow` (inside content). `TabRow` and `ScrollableTabRow` are deprecated.

<!-- snippet: compose-c-tabs -->
```kotlin
@Composable
fun SectionTabs(titles: List<String>, selected: Int, onSelect: (Int) -> Unit) {
    PrimaryTabRow(selectedTabIndex = selected) {
        titles.forEachIndexed { index, title ->
            Tab(selected = selected == index, onClick = { onSelect(index) }, text = { Text(title, maxLines = 2) })
        }
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/components/tabs · https://m3.material.io/components/tabs/overview

## Search

M3E updated: contained style (filled container, no divider; divided style: not recommended), and the bar widens when focused. Stable API: `SearchBar(state, inputField)` with `rememberSearchBarState()` and `SearchBarDefaults.InputField(textFieldState, searchBarState, onSearch)`. Contained expansion: `ExpandedFullScreenContainedSearchBar` (phones) or `ExpandedDockedSearchBarWithGap` (larger windows), with `SearchBarDefaults.containedColors(state)`. `ExpandedFullScreenSearchBar` / `ExpandedDockedSearchBar` are the divided-style expansions. `AppBarWithSearch(state, inputField, navigationIcon, actions)` puts the same input field in a top app bar; it is `@ExperimentalMaterial3Api`. Older search APIs are deprecated: [api-status.md](api-status.md#deprecated-in-150).

<!-- snippet: compose-c-search-bar -->
```kotlin
@Composable
fun AppSearchBar(suggestions: List<String>, onSearch: (String) -> Unit) {
    val searchBarState = rememberSearchBarState()
    val textFieldState = androidx.compose.foundation.text.input.rememberTextFieldState()
    val colors = SearchBarDefaults.containedColors(state = searchBarState)
    val inputField = @Composable {
        SearchBarDefaults.InputField(
            textFieldState = textFieldState,
            searchBarState = searchBarState,
            onSearch = onSearch,
            placeholder = { Text("Search") },
            leadingIcon = { Icon(Icons.Filled.Search, contentDescription = null) },
            colors = colors.inputFieldColors,
        )
    }
    SearchBar(state = searchBarState, inputField = inputField, colors = colors)
    ExpandedFullScreenContainedSearchBar(state = searchBarState, inputField = inputField, colors = colors) {
        suggestions.forEach { suggestion ->
            ListItem(onClick = {
                textFieldState.edit { replace(0, length, suggestion) }
                onSearch(suggestion)
            }) { Text(suggestion) }
        }
    }
}
```

Collapse after a search: `scope.launch { searchBarState.animateToCollapsed() }`. For many results put a `LazyColumn` in the expanded bar.

Sources: https://developer.android.com/develop/ui/compose/components/search-bar · https://m3.material.io/components/search/overview

## Cards

No M3E card variant in the sources. `Card`, `ElevatedCard`, `OutlinedCard`; use the `onClick` overload for clickable cards. Larger shape steps: [setup-theme.md](setup-theme.md#shapes).

<!-- snippet: compose-c-card -->
```kotlin
@Composable
fun ArticleCard(title: String, summary: String, onOpen: () -> Unit) {
    ElevatedCard(onClick = onOpen, modifier = Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp)) {
            Text(title, style = MaterialTheme.typography.titleMedium)
            Text(summary, style = MaterialTheme.typography.bodyMedium, color = MaterialTheme.colorScheme.onSurfaceVariant)
        }
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/components/card · https://m3.material.io/components/cards/overview

## Carousel

`HorizontalMultiBrowseCarousel` (`preferredItemWidth`), `HorizontalUncontainedCarousel` (`itemWidth`), `HorizontalCenteredHeroCarousel`. Clip items with `Modifier.maskClip(shape)` from the item scope. `Modifier.carouselParallaxScrollEffect` is `@ExperimentalMaterial3Api`.

<!-- snippet: compose-c-carousel -->
```kotlin
import androidx.compose.material3.carousel.HorizontalMultiBrowseCarousel
import androidx.compose.material3.carousel.rememberCarouselState

@Composable
fun PhotoCarousel(photos: List<androidx.compose.ui.graphics.painter.Painter>, descriptions: List<String>) {
    HorizontalMultiBrowseCarousel(
        state = rememberCarouselState { photos.size },
        preferredItemWidth = 186.dp,
        modifier = Modifier.fillMaxWidth().padding(vertical = 16.dp),
        itemSpacing = 8.dp,
        contentPadding = PaddingValues(horizontal = 16.dp),
    ) { index ->
        Image(
            painter = photos[index],
            contentDescription = descriptions[index],
            contentScale = androidx.compose.ui.layout.ContentScale.Crop,
            modifier = Modifier.height(205.dp).maskClip(MaterialTheme.shapes.extraLarge),
        )
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/components/carousel · https://m3.material.io/components/carousel/overview

## Dialogs

`AlertDialog` for title, text and up to two actions; `BasicAlertDialog` (stable in 1.5.0) for custom content. The `AlertDialog(onDismissRequest, modifier, properties, content)` overload is deprecated: use `BasicAlertDialog`.

<!-- snippet: compose-c-dialog -->
```kotlin
@Composable
fun DeleteDialog(onConfirm: () -> Unit, onDismiss: () -> Unit) {
    AlertDialog(
        onDismissRequest = onDismiss,
        icon = { Icon(Icons.Filled.Delete, contentDescription = null) },
        title = { Text("Delete draft?") },
        text = { Text("This removes the draft from all devices.") },
        confirmButton = { TextButton(onClick = onConfirm) { Text("Delete") } },
        dismissButton = { TextButton(onClick = onDismiss) { Text("Cancel") } },
    )
}
```

Sources: https://developer.android.com/develop/ui/compose/components/dialog · https://m3.material.io/components/dialogs/overview

## Bottom sheets

Still `@ExperimentalMaterial3Api`. Create state with `rememberBottomSheetState(initialValue, enabledValues)`; `rememberModalBottomSheetState()` and `rememberStandardBottomSheetState()` are deprecated. Since 1.5.0 sheets no longer drop the `PartiallyExpanded` anchor by themselves: leave it out of `enabledValues` to open full height. Sheets follow `MaterialTheme.motionScheme` and support predictive back. Remove the sheet from composition after it hides.

<!-- snippet: compose-c-bottom-sheet -->
```kotlin
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ShareSheet(onDismiss: () -> Unit) {
    val sheetState = rememberBottomSheetState(
        initialValue = SheetValue.Hidden,
        enabledValues = setOf(SheetValue.Hidden, SheetValue.Expanded),
    )
    var closing by remember { mutableStateOf(false) }
    LaunchedEffect(closing) {
        if (closing) {
            sheetState.hide()
            onDismiss()
        }
    }
    ModalBottomSheet(onDismissRequest = onDismiss, sheetState = sheetState) {
        ListItem(onClick = { closing = true }) { Text("Copy link") }
        ListItem(onClick = { closing = true }) { Text("Send to…") }
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/components/bottom-sheets · https://developer.android.com/develop/ui/compose/components/bottom-sheets-partial · https://m3.material.io/components/bottom-sheets/overview

## Lists

M3E: expressive lists (rounded, segmented, selection states) replace baseline lists (not recommended). In 1.5.0:
- `ListItem(headlineContent = …)` is deprecated. The headline is now the trailing `content` lambda.
- Interactive overloads: `ListItem(onClick)`, `ListItem(selected, onClick)` (radio role), `ListItem(checked, onCheckedChange)` (checkbox role), each with `shapes`, `onLongClick`, `verticalAlignment`.
- `SegmentedListItem` has the same four forms plus a required `shapes`; use `ListItemDefaults.segmentedShapes(index, count)` and space items by `ListItemDefaults.SegmentedGap`.

<!-- snippet: compose-c-lists -->
```kotlin
@Composable
fun WifiRow(network: String, onClick: () -> Unit) {
    ListItem(onClick = onClick, supportingContent = { Text(network) }) { Text("Wi-Fi") }
}

@Composable
fun SettingsGroup(titles: List<String>, enabled: List<Boolean>, onToggle: (Int, Boolean) -> Unit) {
    Column(verticalArrangement = Arrangement.spacedBy(ListItemDefaults.SegmentedGap)) {
        titles.forEachIndexed { index, title ->
            SegmentedListItem(
                checked = enabled[index],
                onCheckedChange = { onToggle(index, it) },
                shapes = ListItemDefaults.segmentedShapes(index = index, count = titles.size),
                trailingContent = { Switch(checked = enabled[index], onCheckedChange = null) },
            ) { Text(title) }
        }
    }
}
```

The trailing `Switch` takes `onCheckedChange = null` because the row is the toggle: one target, one announcement.

Sources: https://m3.material.io/components/lists/overview · https://developer.android.com/jetpack/androidx/releases/compose-material3

## Menus

M3E new: vertical menus with groups, gaps, selection states and a vibrant color style. `DropdownMenuPopup` + `DropdownMenuGroup(shapes = MenuDefaults.groupShape(i, n))` + `SelectableDropdownMenuItem` / `CheckableDropdownMenuItem` / `DropdownMenuItem(onClick, text, shape)`. `MenuDefaults.itemVibrantColors()` gives the vibrant style. The checked/selected `DropdownMenuItem(…, shapes)` overloads are hidden in 1.5.0. `MenuItemColors.selected*` is deprecated: use `SelectableMenuItemColors`. Plain `DropdownMenu` + `DropdownMenuItem(text, onClick)` still works.

<!-- snippet: compose-c-menus -->
```kotlin
@Composable
fun SortMenu(options: List<String>, selected: Int, onSelect: (Int) -> Unit) {
    var expanded by remember { mutableStateOf(false) }
    Box {
        IconButton(onClick = { expanded = true }) { Icon(Icons.Filled.MoreVert, contentDescription = "Sort options") }
        DropdownMenuPopup(expanded = expanded, onDismissRequest = { expanded = false }) {
            DropdownMenuGroup(shapes = MenuDefaults.groupShape(index = 0, count = 1)) {
                options.forEachIndexed { index, option ->
                    SelectableDropdownMenuItem(
                        selected = selected == index,
                        onClick = { onSelect(index); expanded = false },
                        text = { Text(option) },
                        shapes = MenuDefaults.itemShape(index = index, count = options.size),
                        selectedLeadingIcon = { Icon(Icons.Filled.Check, contentDescription = null) },
                    )
                }
            }
        }
    }
}
```

Between groups put `Spacer(Modifier.height(MenuDefaults.GroupSpacing))`; a label goes in `MenuDefaults.DropdownMenuGroupLabel { Text(…) }`.

Sources: https://developer.android.com/develop/ui/compose/components/menu · https://m3.material.io/components/menus/overview

## Snackbar

No M3E change in the sources. Host it in `Scaffold(snackbarHost = …)`; `showSnackbar` suspends and returns `SnackbarResult.ActionPerformed` or `Dismissed`.

<!-- snippet: compose-c-snackbar -->
```kotlin
@Composable
fun UndoSnackbarScreen(message: String?, onUndo: () -> Unit, content: @Composable (PaddingValues) -> Unit) {
    val hostState = remember { SnackbarHostState() }
    LaunchedEffect(message) {
        if (message != null) {
            val result = hostState.showSnackbar(message, actionLabel = "Undo")
            if (result == SnackbarResult.ActionPerformed) onUndo()
        }
    }
    Scaffold(snackbarHost = { SnackbarHost(hostState) }, content = content)
}
```

Sources: https://developer.android.com/develop/ui/compose/components/snackbar · https://m3.material.io/components/snackbar/overview

## Tooltips

Still `@ExperimentalMaterial3Api`. Plain tooltips label icon buttons (hover or long press); rich tooltips add a title and actions. Use `TooltipDefaults.rememberTooltipPositionProvider(TooltipAnchorPosition.Above)` (also `Below`, `Left`, `Right`, `Start`, `End`); `rememberPlainTooltipPositionProvider()` and `rememberRichTooltipPositionProvider()` are deprecated.

<!-- snippet: compose-c-tooltip -->
```kotlin
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun FavoriteWithTooltip(onClick: () -> Unit) {
    TooltipBox(
        positionProvider = TooltipDefaults.rememberTooltipPositionProvider(TooltipAnchorPosition.Above),
        tooltip = { PlainTooltip { Text("Add to favorites") } },
        state = rememberTooltipState(),
    ) {
        IconButton(onClick = onClick) { Icon(Icons.Filled.Favorite, contentDescription = "Add to favorites") }
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/components/tooltip · https://m3.material.io/components/tooltips/overview

## Loading indicator

M3E new; still `@ExperimentalMaterial3ExpressiveApi`. Morphing shapes for short waits (under about 5 seconds); replaces most indeterminate circular indicators. `ContainedLoadingIndicator` adds a container for contrast over content. Pass `progress = { … }` for determinate. Pull to refresh: `PullToRefreshDefaults.LoadingIndicator` (also opt-in).

<!-- snippet: compose-c-loading-indicator -->
```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun ExpressiveScreenLoading() {
    Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        LoadingIndicator()
    }
}

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun RefreshableBox(isRefreshing: Boolean, onRefresh: () -> Unit, content: @Composable BoxScope.() -> Unit) {
    val state = androidx.compose.material3.pulltorefresh.rememberPullToRefreshState()
    androidx.compose.material3.pulltorefresh.PullToRefreshBox(
        isRefreshing = isRefreshing,
        onRefresh = onRefresh,
        state = state,
        indicator = {
            androidx.compose.material3.pulltorefresh.PullToRefreshDefaults.LoadingIndicator(
                state = state,
                isRefreshing = isRefreshing,
                modifier = Modifier.align(Alignment.TopCenter),
            )
        },
        content = content,
    )
}
```

Sources: https://developer.android.com/develop/ui/compose/components/loading-indicator · https://developer.android.com/develop/ui/compose/components/pull-to-refresh · https://m3.material.io/components/loading-indicator/overview

## Progress indicators

M3E updated: wavy shape and configurable thickness. `LinearWavyProgressIndicator` / `CircularWavyProgressIndicator` (stable) for long, visible waits; flat `LinearProgressIndicator` / `CircularProgressIndicator` stay valid. Omit `progress` for indeterminate. Waves move even when determinate: `waveSpeed = 0.dp` stops them. Overloads with `progress: Float` (not a lambda) are deprecated. From 1.6.0-alpha01 a non-finite progress (`Float.NaN`) shows indeterminate.

<!-- snippet: compose-c-wavy-progress -->
```kotlin
@Composable
fun WavyDownloadProgress(progress: Float) {
    val animated by animateFloatAsState(progress, animationSpec = WavyProgressIndicatorDefaults.ProgressAnimationSpec)
    Column(verticalArrangement = Arrangement.spacedBy(16.dp)) {
        LinearWavyProgressIndicator(progress = { animated }, modifier = Modifier.fillMaxWidth())
        CircularWavyProgressIndicator()
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/components/progress · https://m3.material.io/components/progress-indicators/overview

## Chips

M3E: filter and input chips get larger corners and a corner morph (12dp unselected to fully round selected) when you pass `shapes`. Assist and suggestion chips: not recommended in M3E, use extra-small buttons.

<!-- snippet: compose-c-chips -->
```kotlin
@Composable
fun FilterChips(labels: List<String>, selected: Set<Int>, onToggle: (Int) -> Unit) {
    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        labels.forEachIndexed { index, label ->
            val isSelected = index in selected
            FilterChip(
                selected = isSelected,
                onClick = { onToggle(index) },
                label = { Text(label) },
                shapes = FilterChipDefaults.shapes(),
                leadingIcon = if (isSelected) {
                    { Icon(Icons.Filled.Done, contentDescription = null, modifier = Modifier.size(FilterChipDefaults.IconSize)) }
                } else {
                    null
                },
            )
        }
    }
}
```

`InputChip(…, shapes = InputChipDefaults.shapes())` works the same way.

Sources: https://developer.android.com/develop/ui/compose/components/chip · https://m3.material.io/components/chips/overview

## Checkbox, radio, switch

No M3E tables in the sources. Behavior changes: 1.5.0 recalibrates the checkbox box and marks behind `ComposeMaterial3Flags.isCheckboxStylingFixEnabled` (`false` by default, `@ExperimentalMaterial3Api`); 1.6.0-alpha02 lets the switch thumb be dragged. Make the whole row the control: the `selected` and `checked` `ListItem` overloads add the radio and checkbox roles, and the inner control gets a `null` callback.

<!-- snippet: compose-c-selection-controls -->
```kotlin
@Composable
fun ThemeChoice(options: List<String>, selected: Int, onSelect: (Int) -> Unit) {
    Column {
        options.forEachIndexed { index, option ->
            ListItem(
                selected = selected == index,
                onClick = { onSelect(index) },
                leadingContent = { RadioButton(selected = selected == index, onClick = null) },
            ) { Text(option) }
        }
    }
}
```

Checkbox rows: `ListItem(checked, onCheckedChange, leadingContent = { Checkbox(checked, onCheckedChange = null) })`. Add `Modifier.selectableGroup()` to the radio `Column`. `TriStateCheckbox` handles an indeterminate parent.

Sources: https://developer.android.com/develop/ui/compose/components/checkbox · https://developer.android.com/develop/ui/compose/components/radio-button · https://developer.android.com/develop/ui/compose/components/switch · https://m3.material.io/components/switch/overview

## Sliders

M3E updated: vertical orientation, stops (was "discrete"), inset icon, sizes XS to XL (Compose has XS presets only; other sizes are tokens). In 1.5.0 the value-based `Slider(value, onValueChange)` and `RangeSlider(value, …)` are deprecated. The stateful overloads require `onValueChange`, and the state does not update itself: set `state.value` (or `startValue`/`endValue`) in the callback. `RangeSliderState.activeRangeStart/End` were renamed `startValue`/`endValue`.

<!-- snippet: compose-c-sliders -->
```kotlin
@Composable
fun VolumeSlider() {
    val state = rememberSliderState(value = 0.5f)
    Slider(state = state, onValueChange = { state.value = it })
}

@Composable
fun PriceRange() {
    val state = rememberRangeSliderState(startValue = 20f, endValue = 80f, steps = 9, trackRange = 0f..100f)
    RangeSlider(state = state, onValueChange = { state.startValue = it.start; state.endValue = it.endInclusive })
}

@Composable
fun BrightnessVerticalSlider() {
    val state = rememberSliderState(value = 0.3f)
    VerticalSlider(state = state, onValueChange = { state.value = it }, modifier = Modifier.height(200.dp))
}
```

`steps` counts the stops between the ends: `0f..50f` with `steps = 3` gives a 12.5 interval.

Sources: https://developer.android.com/develop/ui/compose/components/slider · https://developer.android.com/jetpack/androidx/releases/compose-material3 · https://m3.material.io/components/sliders/overview

## Text fields

Use the `TextFieldState` overloads of `TextField`, `OutlinedTextField`, `SecureTextField`, `OutlinedSecureTextField`. The `value`/`onValueChange` overloads still compile in 1.5.0 but are deprecated in 1.6.0-alpha01 (with `TextFieldDefaults.DecorationBox`). Secure fields default to `TextObfuscationMode.System`.

M3E updated (June 2026), but the defaults are still baseline. Set the expressive style on every field:

- Filled (use by default): `shape = TextFieldDefaults.roundedShape`, `colors = TextFieldDefaults.tonalColors()`. The label is already `TextFieldLabelPosition.Inside()`.
- Outlined (only when filled has too little contrast): the same two from `OutlinedTextFieldDefaults`, plus `labelPosition = TextFieldLabelPosition.Inside()`, because the default is `Cutout()`.
- `roundedShape` is 12dp in 1.5.0 (page says 16dp). For the page value, pass `MaterialTheme.shapes.large`.
- Use one variant per page, with at least 20dp between fields.
- `TextFieldLabelPosition.Above()` puts the label outside the field. `Attached` is deprecated.

<!-- snippet: compose-c-text-fields -->
```kotlin
@Composable
fun NameAndEmailFields() {
    val name = androidx.compose.foundation.text.input.rememberTextFieldState()
    val email = androidx.compose.foundation.text.input.rememberTextFieldState()
    Column(verticalArrangement = Arrangement.spacedBy(20.dp)) {
        TextField(
            state = name,
            label = { Text("Name") },
            shape = TextFieldDefaults.roundedShape,
            colors = TextFieldDefaults.tonalColors(),
        )
        TextField(
            state = email,
            label = { Text("Email") },
            supportingText = { Text("We never share it") },
            shape = TextFieldDefaults.roundedShape,
            colors = TextFieldDefaults.tonalColors(),
        )
    }
}
```

<!-- snippet: compose-c-text-fields-outlined -->
```kotlin
@Composable
fun OutlinedNameField() {
    OutlinedTextField(
        state = androidx.compose.foundation.text.input.rememberTextFieldState(),
        label = { Text("Name") },
        labelPosition = TextFieldLabelPosition.Inside(),
        shape = OutlinedTextFieldDefaults.roundedShape,
        colors = OutlinedTextFieldDefaults.tonalColors(),
    )
}
```

Read `state.text`; change it with `state.edit { replace(0, length, newText) }`.

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3 · https://developer.android.com/develop/ui/compose/designsystems/material2-material3 · https://m3.material.io/components/text-fields/overview · https://m3.material.io/components/text-fields/specs · https://m3.material.io/components/text-fields/guidelines

## Date and time pickers

No M3E table for date pickers. Time pickers: M3E adds a scroll time picker and "vibrant" styles (Compose's name for Expressive styling); baseline dial and input pickers are not recommended. APIs: `TimePicker` (dial), `TimeInput`, `TimeScroll` (scroll wheels), `TimePickerDialog(title = …)`, `VibrantTimePickerDialog`, `TimePickerDefaults.vibrantColors()`.

<!-- snippet: compose-c-pickers -->
```kotlin
@Composable
fun DateDialog(onDate: (Long?) -> Unit, onDismiss: () -> Unit) {
    val state = rememberDatePickerState()
    DatePickerDialog(
        onDismissRequest = onDismiss,
        confirmButton = { TextButton(onClick = { onDate(state.selectedDateMillis); onDismiss() }) { Text("OK") } },
        dismissButton = { TextButton(onClick = onDismiss) { Text("Cancel") } },
    ) {
        DatePicker(state = state)
    }
}

@Composable
fun ScrollTimeDialog(onTime: (Int, Int) -> Unit, onDismiss: () -> Unit) {
    val state = rememberTimePickerState(initialHour = 9, initialMinute = 0)
    VibrantTimePickerDialog(
        onDismissRequest = onDismiss,
        confirmButton = { TextButton(onClick = { onTime(state.hour, state.minute); onDismiss() }) { Text("OK") } },
        dismissButton = { TextButton(onClick = onDismiss) { Text("Cancel") } },
    ) {
        TimeScroll(state = state, shapes = TimePickerDefaults.shapes())
    }
}
```

Standard dialog: `TimePickerDialog(onDismissRequest, confirmButton, title = { Text("Select time") }) { TimePicker(state) }`. Ranges: `DateRangePicker(rememberDateRangePickerState())`.

Sources: https://developer.android.com/develop/ui/compose/components/datepickers · https://developer.android.com/develop/ui/compose/components/time-pickers · https://m3.material.io/components/time-pickers/overview · https://m3.material.io/components/date-pickers/overview

## Scroll fields

Stable in 1.5.0. `ScrollField` shows the indexes `0` until `itemCount`, always loops, and has no text input. Offer a text field or a keyboard toggle next to it. Put the range in `contentDescription`, because the wheel has no visible end.

<!-- snippet: compose-c-scroll-field -->
```kotlin
@Composable
fun WeightField(state: ScrollFieldState = rememberScrollFieldState(itemCount = 200, index = 70)) {
    ScrollField(
        state = state,
        contentDescription = "Weight in kilograms, from 0 to 199",
        modifier = Modifier.size(width = 144.dp, height = ScrollFieldDefaults.ScrollFieldHeight),
    )
}
```

Read `state.selectedOption`; change it with `state.animateScrollToOption(index)`. For other values or units, pass `field` and a matching `fieldAccessibilityDescription`. For time, use `TimeScroll` ([Date and time pickers](#date-and-time-pickers)).

Sources: https://m3.material.io/components/scroll-fields/overview · https://m3.material.io/components/scroll-fields/specs · https://m3.material.io/components/scroll-fields/accessibility
