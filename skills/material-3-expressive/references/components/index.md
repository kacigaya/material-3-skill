# Component index

Every Material 3 component with its M3 Expressive status, Compose 1.5.0 API, design spec and token set. Load it first to pick a component or to find the file that specifies it.

Contents: Catalog · Replaced or not recommended in M3E · Opt-in components

## Catalog

Status key: **New** = added by M3E · **Updated** = M3E changed it · **Baseline** = no M3E change · **Legacy** = not recommended in M3E.

| Component | Status | Compose 1.5.0 | Spec | Tokens |
|---|---|---|---|---|
| Buttons (filled, tonal, elevated, outlined, text) | Updated: XS-XL sizes, round/square, press morph | `Button`, `FilledTonalButton`, `ElevatedButton`, `OutlinedButton`, `TextButton` + `shapes = ButtonDefaults.shapes()` | [actions](actions.md#buttons) | [actions](../tokens/component-tokens-actions.md#filledbutton) |
| Toggle buttons | New | `ToggleButton`, `FilledTonalToggleButton`, `ElevatedToggleButton`, `OutlinedToggleButton` | [actions](actions.md#buttons) | [actions](../tokens/component-tokens-actions.md#buttonsmall) |
| Icon buttons | Updated: XS-XL, narrow/default/wide, toggle | `IconButton`, `FilledIconButton`, `FilledTonalIconButton`, `OutlinedIconButton`, `*IconToggleButton` | [actions](actions.md#icon-buttons) | [actions](../tokens/component-tokens-actions.md#iconbutton) |
| Button groups (standard, connected) | New | `ButtonGroup`; connected = `Row` of `ToggleButton` + `ButtonGroupDefaults.connected*ButtonShapes()` | [actions](actions.md#button-groups) | [actions](../tokens/component-tokens-actions.md#buttongroupsmall) |
| Split button | New | `SplitButtonLayout` + `SplitButtonDefaults.*LeadingButton/*TrailingButton` | [actions](actions.md#split-button) | [actions](../tokens/component-tokens-actions.md#splitbuttonsmall) |
| FAB | Updated: medium 80dp added, small FAB legacy | `FloatingActionButton`, `MediumFloatingActionButton`, `LargeFloatingActionButton` | [actions](actions.md#fab) | [actions](../tokens/component-tokens-actions.md#fabbaseline) |
| Extended FAB | Updated: S/M/L sizes | `SmallExtendedFloatingActionButton`, `MediumExtendedFloatingActionButton`, `LargeExtendedFloatingActionButton` | [actions](actions.md#extended-fab) | [actions](../tokens/component-tokens-actions.md#extendedfabsmall) |
| FAB menu | New (replaces speed dial) | `FloatingActionButtonMenu`, `FloatingActionButtonMenuItem`, `ToggleFloatingActionButton` | [actions](actions.md#fab-menu) | [actions](../tokens/component-tokens-actions.md#fabmenubaseline) |
| Segmented buttons | Legacy | `SingleChoiceSegmentedButtonRow`, `MultiChoiceSegmentedButtonRow` | [actions](actions.md#segmented-buttons) | [navigation](../tokens/component-tokens-navigation.md#outlinedsegmentedbutton) |
| App bars (search, small, medium flexible, large flexible) | Updated | `TopAppBar`, `MediumFlexibleTopAppBar`, `LargeFlexibleTopAppBar`, `AppBarWithSearch` | [navigation](navigation.md#app-bars) | [navigation](../tokens/component-tokens-navigation.md#appbar) |
| Toolbars (docked, floating) | New (docked replaces bottom app bar) | `FlexibleBottomAppBar`, `HorizontalFloatingToolbar`, `VerticalFloatingToolbar` | [navigation](navigation.md#toolbars) | [navigation](../tokens/component-tokens-navigation.md#floatingtoolbar) |
| Navigation bar | Updated: flexible 64dp bar | `ShortNavigationBar`, `ShortNavigationBarItem` | [navigation](navigation.md#navigation-bar) | [navigation](../tokens/component-tokens-navigation.md#navigationbar) |
| Navigation rail (collapsed, expanded, modal) | Updated: expanded rail replaces drawer | `WideNavigationRail`, `ModalWideNavigationRail`, `WideNavigationRailItem` | [navigation](navigation.md#navigation-rail) | [navigation](../tokens/component-tokens-navigation.md#navigationrailcollapsed) |
| Navigation drawer | Legacy | `ModalNavigationDrawer`, `DismissibleNavigationDrawer`, `PermanentNavigationDrawer` | [navigation](navigation.md#navigation-drawer) | [navigation](../tokens/component-tokens-navigation.md#navigationdrawer) |
| Tabs (primary, secondary) | Baseline | `PrimaryTabRow`, `SecondaryTabRow`, `Primary/SecondaryScrollableTabRow` | [navigation](navigation.md#tabs) | [navigation](../tokens/component-tokens-navigation.md#primarynavigationtab) |
| Search (bar, view, app bar with search) | Updated: contained style | `SearchBar(state, inputField)`, `ExpandedFullScreenContainedSearchBar`, `ExpandedDockedSearchBarWithGap`, `AppBarWithSearch` | [navigation](navigation.md#search) | [navigation](../tokens/component-tokens-navigation.md#searchbar) |
| Cards (elevated, filled, outlined) | Baseline | `ElevatedCard`, `Card`, `OutlinedCard` | [containment](containment.md#cards) | [containment](../tokens/component-tokens-containment.md#filledcard) |
| Carousel | Baseline + multi-aspect layout (Nov 2025) | `HorizontalMultiBrowseCarousel`, `HorizontalUncontainedCarousel`, `HorizontalCenteredHeroCarousel` | [containment](containment.md#carousel) | none |
| Dialogs (basic, full-screen) | Baseline | `AlertDialog`, `BasicAlertDialog`; full-screen via `Dialog` | [containment](containment.md#dialogs) | [containment](../tokens/component-tokens-containment.md#dialog) |
| Bottom sheets (standard, modal) | Baseline | `ModalBottomSheet`, `BottomSheetScaffold`, `BottomSheet` | [containment](containment.md#bottom-sheets) | [containment](../tokens/component-tokens-containment.md#sheetbottom) |
| Side sheets | Baseline (no Compose API) | none | [containment](containment.md#side-sheets) | none |
| Divider | Baseline | `HorizontalDivider`, `VerticalDivider` | [containment](containment.md#divider) | [containment](../tokens/component-tokens-containment.md#divider) |
| Lists (expressive: standard, segmented) | Updated (Dec 2025); baseline list legacy | `ListItem { }`, `SegmentedListItem` + `ListItemDefaults.segmentedShapes(index, count)` | [containment](containment.md#lists) | [containment](../tokens/component-tokens-containment.md#list) |
| Menus (vertical, standard/vibrant) | Updated (Nov 2025) | `DropdownMenuPopup`, `DropdownMenuGroup`, `DropdownMenuItem`, `SelectableDropdownMenuItem`, `CheckableDropdownMenuItem` | [containment](containment.md#menus) | [containment](../tokens/component-tokens-containment.md#standardmenu) |
| Badges | Baseline | `Badge`, `BadgedBox` | [communication](communication.md#badge) | [communication](../tokens/component-tokens-communication.md#badge) |
| Snackbar | Baseline | `Snackbar`, `SnackbarHost` | [communication](communication.md#snackbar) | [communication](../tokens/component-tokens-communication.md#snackbar) |
| Tooltips (plain, rich) | Baseline | `TooltipBox`, `PlainTooltip`, `RichTooltip` | [communication](communication.md#tooltips) | [communication](../tokens/component-tokens-communication.md#plaintooltip) |
| Loading indicator | New | `LoadingIndicator`, `ContainedLoadingIndicator` | [communication](communication.md#loading-indicator) | [communication](../tokens/component-tokens-communication.md#loadingindicator) |
| Progress indicators | Updated: wavy, thickness | `LinearWavyProgressIndicator`, `CircularWavyProgressIndicator`, `LinearProgressIndicator`, `CircularProgressIndicator` | [communication](communication.md#progress-indicators) | [communication](../tokens/component-tokens-communication.md#progressindicator) |
| Chips (filter, input) | Updated: restyled | `FilterChip`, `InputChip` (+ `shapes`) | [inputs](inputs.md#chips) | [inputs](../tokens/component-tokens-inputs.md#filterchip) |
| Chips (assist, suggestion) | Legacy: use XS button | `AssistChip`, `SuggestionChip` | [inputs](inputs.md#chips) | [inputs](../tokens/component-tokens-inputs.md#assistchip) |
| Checkbox | Baseline | `Checkbox`, `TriStateCheckbox` | [inputs](inputs.md#checkbox) | [inputs](../tokens/component-tokens-inputs.md#checkbox) |
| Radio button | Baseline | `RadioButton` | [inputs](inputs.md#radio-button) | [inputs](../tokens/component-tokens-inputs.md#radiobutton) |
| Switch | Baseline | `Switch` | [inputs](inputs.md#switch) | [inputs](../tokens/component-tokens-inputs.md#switch) |
| Sliders (standard, centered, range; stops; vertical) | Updated: XS-XL, vertical, inset icon | `Slider(state)`, `RangeSlider(state)`, `VerticalSlider` | [inputs](inputs.md#sliders) | [inputs](../tokens/component-tokens-inputs.md#slider) |
| Text fields (filled, outlined) | Updated (June 2026): rounded, no indicator, label inside; baseline still available | `TextField(state)`, `OutlinedTextField(state)`, `SecureTextField` + `roundedShape`, `tonalColors()` | [inputs](inputs.md#text-fields) | [inputs](../tokens/component-tokens-inputs.md#filledtextfield) |
| Date pickers (docked, modal, modal input; range) | Baseline | `DatePicker`, `DateRangePicker`, `DatePickerDialog` | [inputs](inputs.md#date-pickers) | [inputs](../tokens/component-tokens-inputs.md#datepickermodal) |
| Time pickers (scroll, input, dial) | Updated: scroll picker new; baseline styles legacy | `TimeScroll`, `TimeInput`, `TimePicker`, `VibrantTimePickerDialog` | [inputs](inputs.md#time-pickers) | [inputs](../tokens/component-tokens-inputs.md#timepicker) |
| Scroll fields | New | `ScrollField` | [inputs](inputs.md#scroll-fields) | none |

Compose code for each: [../compose/components.md](../compose/components.md). Opt-ins and deprecations: [../compose/api-status.md](../compose/api-status.md).

Sources: https://m3.material.io/components · https://developer.android.com/develop/ui/compose/components

## Replaced or not recommended in M3E

| Don't use (new designs) | Use instead |
|---|---|
| Segmented buttons | Connected button group of toggle buttons |
| Navigation drawer | Expanded or modal expanded navigation rail |
| Baseline navigation bar (80dp) | Flexible navigation bar (`ShortNavigationBar`) |
| Baseline navigation rail | Collapsed navigation rail (`WideNavigationRail`) |
| Bottom app bar | Docked toolbar (`FlexibleBottomAppBar`) or floating toolbar + FAB |
| Medium / large top app bar | Medium flexible / large flexible app bar |
| Small FAB, surface FAB | FAB (56dp) or medium FAB (80dp), tone color styles |
| Baseline extended FAB, surface style | Small / medium / large extended FAB |
| Speed dial, stacked small FABs | FAB menu |
| Assist and suggestion chips | Extra-small button |
| Baseline list | Expressive list (standard or segmented) |
| Baseline input and dial time pickers | Scroll time picker, or vibrant input / dial |
| Indeterminate circular progress for short waits | Loading indicator |

Sources: per-component overview pages on https://m3.material.io/components

## Opt-in components

In Compose 1.5.0 almost all of M3E is stable. Still opt-in: `LoadingIndicator` family and `MaterialShapes` (`@ExperimentalMaterial3ExpressiveApi`); bottom sheets, tooltips, `AppBarWithSearch` and query-based search bars, `carouselParallaxScrollEffect` (`@ExperimentalMaterial3Api`). Full table: [../compose/api-status.md](../compose/api-status.md).

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3
