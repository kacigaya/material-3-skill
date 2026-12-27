# Compose API status (material3 1.5.0)

What is stable, opt-in, deprecated or missing in `androidx.compose.material3` 1.5.0, what 1.4.x lacks, what the 1.6.0 alphas change, and which M3E component replaces which old one. Load it when you pick an API, add an `@OptIn`, upgrade, or see a deprecation warning. Checked against the 1.5.0 and 1.4.0 sources and the release notes of 2026-12-02.

Contents: Still opt-in · Stable Expressive APIs · Deprecated in 1.5.0 · What 1.4.x lacks · 1.6.0-alpha changes · Release-note errors · Old to M3E mapping

## Still opt-in

`@OptIn(ExperimentalMaterial3ExpressiveApi::class)`:

| API | Notes |
|---|---|
| `LoadingIndicator`, `ContainedLoadingIndicator`, `LoadingIndicatorDefaults` | |
| `PullToRefreshDefaults.LoadingIndicator`, `.loadingIndicatorColor`, `.loadingIndicatorContainerColor` | package `material3.pulltorefresh` |
| `MaterialShapes`, `RoundedPolygon.toShape()`, `RoundedPolygon.toPath()`, `Morph.toPath()` | |
| `DropdownMenuItem(checked, onCheckedChange, text, shapes, …)`, `DropdownMenuItem(selected, onClick, text, shapes, …)`, one `SliderDefaults.Thumb` overload | `DeprecationLevel.HIDDEN`: not callable. Use `CheckableDropdownMenuItem`, `SelectableDropdownMenuItem`, the other `Thumb` overloads. |

`@OptIn(ExperimentalMaterial3Api::class)` (not Expressive-specific):

| Area | APIs |
|---|---|
| Sheets | `ModalBottomSheet`, `ModalBottomSheetProperties`, `ModalBottomSheetDefaults`, standalone `BottomSheet`, `BottomSheetScaffold`, `BottomSheetScaffoldState`, `rememberBottomSheetScaffoldState`, `SheetState`, `SheetValue`, `BottomSheetDefaults`, `rememberBottomSheetState` |
| Tooltips | `TooltipBox`, `PlainTooltip`, `RichTooltip`, `TooltipScope`, `TooltipDefaults`, `TooltipState`, `rememberTooltipState`, `TooltipAnchorPosition`, `RichTooltipColors`, `DefaultTooltipCaretShape` |
| Search | `AppBarWithSearch`, `AppBarWithSearchColors`, `SearchBarDefaults.appBarWithSearchColors`, and the deprecated search overloads |
| Other | `Label`, `Modifier.carouselParallaxScrollEffect` (+ its state types), `ComposeMaterial3Flags`, `TextFieldDefaults.ContainerBox` (deprecated) |

`ExposedDropdownMenuBox` and `ExposedDropdownMenuBoxScope.ExposedDropdownMenu` need no opt-in in 1.5.0. Put `@file:OptIn` only in files that use these APIs.

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3 · https://developer.android.com/develop/ui/compose/components/loading-indicator

## Stable Expressive APIs

Every Expressive API not listed under [Still opt-in](#still-opt-in) needs no opt-in in 1.5.0. That includes `MaterialExpressiveTheme`, `MotionScheme`, `expressiveLightColorScheme()`, emphasized type, the new shape steps, all `shapes` overloads (buttons, icon buttons, chips, list items, menus), toggle and split buttons, `ButtonGroup`, FABs and `FloatingActionButtonMenu`, floating toolbars, flexible app bars, `FlexibleBottomAppBar`, `AppBarRow`, `ShortNavigationBar`, `WideNavigationRail`, `SegmentedListItem`, `DropdownMenuPopup` and the new menu items, wavy progress, the state-based `SearchBar` family, state-based sliders including `VerticalSlider`, `TextFieldLabelPosition`, `TimeScroll`, `ScrollField`, `VibrantTimePickerDialog`, `Scrim`, `BasicAlertDialog`. Also newly stable in 1.5.0: `BottomAppBar`, `TopAppBarScrollBehavior`, multi-browse and uncontained carousels, `RippleThemeConfiguration`.

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3

## Deprecated in 1.5.0

Warnings, not errors. Do not write new code with them.

| Deprecated | Use |
|---|---|
| `ListItem(headlineContent = …)` | `ListItem(…) { headline }` |
| `ListItemDefaults.Elevation`, `.shape`; `ListItemColors.headlineColor`, `*IconColor`, `overlineColor`, `supportingTextColor` | `elevation()`, `shapes()`; `contentColor`, `*ContentColor` |
| `SearchBar(query, …, active, …)`, `SearchBar(inputField, expanded, onExpandedChange)`, `DockedSearchBar(…)`, `SearchBarDefaults.InputField(query, …)` | `SearchBar(state, inputField)` + `ExpandedFullScreenSearchBar` / `ExpandedDockedSearchBar`; `InputField(textFieldState, searchBarState, …)` |
| `TopSearchBar` | `AppBarWithSearch` |
| `SearchBarDefaults.enterAlwaysSearchBarScrollBehavior()` without state, `SearchBarDefaults.Elevation` | overload with `SearchBarScrollState`; `TonalElevation` |
| `Slider(value, onValueChange, …)`, `RangeSlider(value, …)`, `SliderDefaults.Track(sliderPositions)`, `SliderPositions` | `state` overloads; set `state.value` in `onValueChange` |
| `rememberModalBottomSheetState()`, `rememberStandardBottomSheetState()`, `BottomSheetDefaults.windowInsets` | `rememberBottomSheetState(initialValue, enabledValues)`; `modalWindowInsets` |
| `TopAppBarDefaults.enterAlwaysScrollBehavior(…, reverseLayout)` / `(…, isScrollingContentAtStart)`; `centerAligned…`, `medium…`, `largeTopAppBarColors()` | overload with `ScrollableState`; `topAppBarColors()` |
| `TooltipDefaults.rememberPlainTooltipPositionProvider()`, `rememberRichTooltipPositionProvider()` | `rememberTooltipPositionProvider(TooltipAnchorPosition.Above)` |
| `Modifier.floatingScrollBehavior()` | `floatingScrollBehaviorModifier` |
| `MenuItemColors.selected*` and its selected-color constructors | `SelectableMenuItemColors` |
| `NavigationItemColors.selectedTextColor` | `selectedTextColorTopIconPosition` |
| `TextFieldLabelPosition.Attached`; `TextFieldDefaults.contentPadding()` and the `*Padding` renames | `Inside` (filled) / `Cutout` (outlined); `contentPaddingWithLabel()` / `contentPaddingWithoutLabel()` |
| `TabRow`, `ScrollableTabRow`, `TabRowDefaults.Indicator` | `PrimaryTabRow` / `SecondaryTabRow`, `Primary…`/`SecondaryScrollableTabRow`, `SecondaryIndicator` |
| `Divider`; `AlertDialog(onDismissRequest, modifier, properties, content)` | `HorizontalDivider`; `BasicAlertDialog` |
| `LinearProgressIndicator(progress: Float)`, `CircularProgressIndicator(progress: Float)` | `progress = { … }` lambda overloads |
| `RippleAlpha`; `LocalMinimumInteractiveComponentEnforcement` | `RippleConfiguration`; `LocalMinimumInteractiveComponentSize` |

`LocalMotionScheme` no longer exists: use `MaterialTheme.motionScheme`. The value-based `TextField` / `OutlinedTextField` overloads are not deprecated in 1.5.0.

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3

## What 1.4.x lacks

Checked against the 1.4.0 sources.
- Public in 1.4.0: `ShortNavigationBar`, `WideNavigationRail` (and their items).
- `internal` in 1.4.0: `MaterialExpressiveTheme`, `expressiveLightColorScheme()`, `MotionScheme.expressive()`, the `MaterialTheme` overload with `motionScheme`, `MaterialTheme.motionScheme`, the `*Emphasized` styles, `largeIncreased` / `extraLargeIncreased` / `extraExtraLarge`, `MediumFlexibleTopAppBar`, `FlexibleBottomAppBar`, `VerticalSlider`.
- Missing in 1.4.0: `ButtonGroup`, `ToggleButton`, `SplitButtonLayout`, `FloatingActionButtonMenu`, `HorizontalFloatingToolbar`, `MediumFloatingActionButton`, `LoadingIndicator`, `LinearWavyProgressIndicator`, `SegmentedListItem`, `MaterialShapes`.

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3

## 1.6.0-alpha changes

1.6.0-alpha01 (2026-11-18):
- Deprecated: `TextField` / `OutlinedTextField` overloads with `value` / `onValueChange`, `TextFieldDefaults.DecorationBox`, `OutlinedTextFieldDefaults.DecorationBox`. Use `TextFieldState` overloads.
- New: `HorizontalSharedAxisNavigationTransitions`, `FadeThroughNavigationTransitions` (with predictive back).
- `ScrollFieldDefaults.ScrollFieldHeight` 200dp → 120dp. Wavy indicators show indeterminate while progress is not finite.
- Short `ModalBottomSheet` closes with one back press; with `PartiallyExpanded` it rests at half its content height (max half the screen), behind `ComposeMaterial3Flags.isBottomSheetPartiallyExpandedDeterministicEnabled`.
- `material3` depends on `graphics-shapes` 1.1.0.

1.6.0-alpha02 (2026-12-02):
- New: `Shapes.full`, `Shapes.none`, `ShapeDefaults.Full`, `ShapeDefaults.None`; `ButtonGroupMenuState.Saver`.
- Fixed: `Shapes.copy()` no longer resets the three new shape steps; `rememberTooltipState` keeps visibility across configuration changes.
- Typography `letterSpacing` changes: [setup-theme.md](setup-theme.md#typography). Switch thumb can be dragged.
- `ComposeMaterial3RippleFlags.isBorderRendererFocusRingEnabled`: the API note says disabled by default, the bug-fix note says BorderRenderer focus rings are on by default (set `false` to disable). Check before relying on it.

1.6.0-alpha03 (December 16, 2026):
- `Typography()` and `Typography` constructor calls that pass only baseline styles now use the Material emphasized type scale for the `*Emphasized` styles, instead of copying the corresponding baseline style. This affects the default `MaterialTheme` typography and components that use emphasized styles, such as the scroll field in `TimePicker`. To customize `*Emphasized` styles, pass them explicitly; to apply a custom font family to all baseline and emphasized styles, use `Typography(fontFamily = ...)`.
- Promoted `Modifier.carouselParallaxScrollEffect` and `CarouselParallaxScrollEffectLayoutInfoProvider` to stable.
- Added a `flingBehavior` parameter to `ScrollField` and `ScrollFieldDefaults.flingBehavior` to allow customizing fling and snapping behavior.
- Add an `OvershootScrollFieldSample` to `ScrollField` and provide an override for developer specification of a `selectionAnimationSpec`. `ScrollFieldDefaults.Item` now accepts modifier as an optional parameter; positional callers should switch to named arguments.
- Revised `CarouselParallaxScrollEffect` API by removing `CarouselParallaxScrollEffectItemInfo`, `calculateItemInfo`, and `orientation`, and renaming `CarouselParallaxScrollEffectState` to `CarouselParallaxScrollEffectLayoutInfoProvider` to provide viewport size and item offsets.
- Fixed `WideNavigationRailItem` label text style staying stale when collapsing from expanded state or updating theme typography.
- Fixed `TimeInput` moving focus to Minute when tapping or moving the cursor in a two-digit hour.
- Fixed `RangeSlider` thumbs being focused twice by `TalkBack`, where the second focus (Range start or Range end) could not be adjusted.

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3

## Release-note errors

The 1.5.0 summary on the release page does not match the 1.5.0 sources. Trust the sources:

| Release notes say | 1.5.0 sources |
|---|---|
| `SplitButton` replaces `SplitButtonLayout` | Only `SplitButtonLayout` exists, not deprecated |
| `WavyLinearProgressIndicator`, `WavyCircularProgressIndicator` | `LinearWavyProgressIndicator`, `CircularWavyProgressIndicator` |
| `Typography` takes `defaultFontFamily` | Parameter is `fontFamily` |
| `LocalMotionScheme` deprecated | Removed |
| `InteractiveListItemDefaults.verticalAlignment()` | `ListItemDefaults.verticalAlignment()` |
| Slider migration: `onValueChange = { /* optional side effects */ }` | The state does not update itself: `onValueChange = { state.value = it }` |
| Graduated `MaterialTheme.expressiveLightColorScheme`, `MaterialTheme.materialExpressTheme` | Top-level `expressiveLightColorScheme()` and `MaterialExpressiveTheme` |

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3

## Old to M3E mapping

| Old | Use in M3E (1.5.0) | Status |
|---|---|---|
| `Button(shape = …)` | `Button(shapes = ButtonDefaults.shapes())`, sizes XS-XL | M3E updated |
| Segmented buttons (`SingleChoiceSegmentedButtonRow`, …) | Connected `ToggleButton`s with `ButtonGroupDefaults.connected*ButtonShapes()` | Not recommended in M3E |
| Row of buttons | `ButtonGroup { clickableItem(…) }` | M3E new |
| Button + menu arrow | `SplitButtonLayout` | M3E new |
| Speed dial, stacked small FABs | `FloatingActionButtonMenu` + `ToggleFloatingActionButton` | Not recommended in M3E |
| `SmallFloatingActionButton`; surface-color FABs | `FloatingActionButton`, `MediumFloatingActionButton`, `LargeFloatingActionButton` | Not recommended in M3E |
| `ExtendedFloatingActionButton` | `SmallExtendedFloatingActionButton` | Not recommended in M3E |
| `BottomAppBar` | `FlexibleBottomAppBar` (docked toolbar) or `HorizontalFloatingToolbar` | Not recommended in M3E |
| `MediumTopAppBar`, `LargeTopAppBar` | `MediumFlexibleTopAppBar`, `LargeFlexibleTopAppBar` | Not recommended in M3E |
| `NavigationBar` | `ShortNavigationBar` | Not recommended in M3E |
| `NavigationRail` | `WideNavigationRail` (collapsed) | Not recommended in M3E |
| `ModalNavigationDrawer`, `PermanentNavigationDrawer` | `ModalWideNavigationRail`, expanded `WideNavigationRail` | Not recommended in M3E |
| Baseline `ListItem` lists | `ListItem` interactive overloads, `SegmentedListItem` | Not recommended in M3E |
| `DropdownMenu` with plain items | `DropdownMenuPopup` + `DropdownMenuGroup` + `Selectable`/`CheckableDropdownMenuItem` | M3E new (vertical menus) |
| `AssistChip`, `SuggestionChip` | Extra-small button | Not recommended in M3E |
| `FilterChip`, `InputChip` | Same, with `shapes = …Defaults.shapes()` | M3E updated |
| `TextField`, `OutlinedTextField` with default shape and colors | Same, with `roundedShape`, `tonalColors()` and `TextFieldLabelPosition.Inside()` | M3E updated (baseline stays valid) |
| Indeterminate `CircularProgressIndicator()` | `LoadingIndicator()` (opt-in) | M3E new |
| `LinearProgressIndicator`, `CircularProgressIndicator` | `LinearWavyProgressIndicator`, `CircularWavyProgressIndicator` | M3E updated (flat stays valid) |
| Search divided style (`ExpandedFullScreenSearchBar`, `ExpandedDockedSearchBar`) | `ExpandedFullScreenContainedSearchBar`, `ExpandedDockedSearchBarWithGap` + `SearchBarDefaults.containedColors(state)` | Not recommended in M3E |
| Baseline dial / input time pickers | `TimeScroll`, vibrant `TimePicker` / `TimeInput` in `VibrantTimePickerDialog` | Not recommended in M3E |

Sources: https://m3.material.io/components/button-groups/overview · https://m3.material.io/components/floating-action-button/overview · https://m3.material.io/components/extended-fab/overview · https://m3.material.io/components/toolbars/overview · https://m3.material.io/components/app-bars/overview · https://m3.material.io/components/navigation-bar/overview · https://m3.material.io/components/navigation-rail/overview · https://m3.material.io/components/navigation-drawer/overview · https://m3.material.io/components/lists/overview · https://m3.material.io/components/chips/overview · https://m3.material.io/components/search/overview · https://m3.material.io/components/time-pickers/overview · https://m3.material.io/components/text-fields/overview
