# Compose adaptive layouts

Compose APIs for Material adaptive layouts: window size classes, NavigationSuiteScaffold, pane scaffolds, back handling, Navigation 3 scenes, insets and foldables. Load it when Compose code must adapt to window size or posture. Design rules: [../layout/adaptive-layout.md](../layout/adaptive-layout.md).

Contents: Dependencies · Window size classes · NavigationSuiteScaffold · Pane scaffolds · Back handling and motion · Navigation 3 scenes · Insets and foldables

## Dependencies

| Artifact | Stable | Latest |
|---|---|---|
| `androidx.compose.material3.adaptive:adaptive` (window info, posture) | 1.3.0 | 1.4.0-alpha03 |
| `androidx.compose.material3.adaptive:adaptive-layout` (scaffolds, `AnimatedPane`) | 1.3.0 | 1.4.0-alpha03 |
| `androidx.compose.material3.adaptive:adaptive-navigation` (navigators, `Navigable*` scaffolds) | 1.3.0 | 1.4.0-alpha03 |
| `androidx.compose.material3.adaptive:adaptive-navigation3` (scene strategies; uses navigation3 1.0.0) | 1.3.0 | 1.4.0-alpha03 |
| `androidx.compose.material3:material3-adaptive-navigation-suite` (same versions as material3) | 1.5.0 | - |

- Scaffolds, navigators, directives and strategies need `@OptIn(ExperimentalMaterial3AdaptiveApi::class)` in 1.3.0. `currentWindowAdaptiveInfoV2`, `Posture` and the navigation suite don't.
- 1.4.0-alpha01 removes the component-override APIs of `NavigationSuiteScaffold` and `ThreePaneScaffold`. Don't use them.

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive, https://developer.android.com/develop/ui/compose/layouts/adaptive/list-detail

## Window size classes

- Use `currentWindowAdaptiveInfoV2()`: `WindowAdaptiveInfo(windowSizeClass, windowPosture)` with large and extra-large widths.
- `currentWindowAdaptiveInfo()` is deprecated since 1.3.0-alpha10. With its default `supportLargeAndXLargeWidth = false`, every width ≥ 840dp is expanded. Docs that pass `true` get the V2 result.
- Use `isWidthAtLeastBreakpoint` / `isHeightAtLeastBreakpoint` with `androidx.window.core.layout.WindowSizeClass` constants: `WIDTH_DP_MEDIUM_LOWER_BOUND` 600, `WIDTH_DP_EXPANDED_LOWER_BOUND` 840, `WIDTH_DP_LARGE_LOWER_BOUND` 1200, `WIDTH_DP_EXTRA_LARGE_LOWER_BOUND` 1600, `HEIGHT_DP_MEDIUM_LOWER_BOUND` 480, `HEIGHT_DP_EXPANDED_LOWER_BOUND` 900.
- No "isTablet" logic. Read the class near the root and pass it down.

```kotlin-fragment
val info = currentWindowAdaptiveInfoV2()
val twoPane = info.windowSizeClass.isWidthAtLeastBreakpoint(WindowSizeClass.WIDTH_DP_EXPANDED_LOWER_BOUND)
```

Pass it to components as plain state:

<!-- snippet: adaptive-extended-fab -->
```kotlin
@Composable
fun AdaptiveComposeFab(wideWindow: Boolean, onClick: () -> Unit) {
    ExtendedFloatingActionButton(
        text = { Text("Compose") },
        icon = { Icon(Icons.Filled.Edit, contentDescription = null) },
        onClick = onClick,
        expanded = wideWindow,
    )
}
```

Sources: https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes, https://developer.android.com/develop/ui/compose/layouts/adaptive/adaptive-dos-and-donts

## NavigationSuiteScaffold

Use the 1.5.0 overload `NavigationSuiteScaffold(navigationItems = { NavigationSuiteItem(...) }, navigationSuiteType, ...)`. It renders `ShortNavigationBar` and `WideNavigationRail`.

Default `NavigationSuiteScaffoldDefaults.navigationSuiteType(adaptiveInfo)` (from source):

| First matching condition | Type | Renders |
|---|---|---|
| Width < 600dp | `ShortNavigationBarCompact` | Short bar, icon above label |
| Tabletop or height < 480dp | `ShortNavigationBarMedium` | Short bar, icon beside label |
| Otherwise | `WideNavigationRailCollapsed` | Collapsed wide rail |

- The default never picks `WideNavigationRailExpanded`; set it yourself (for example at extra-large).
- Legacy types: `NavigationBar`, `NavigationRail`, `NavigationDrawer`, `None` (prefer `state.hide()`).
- The older `navigationSuiteItems = { item(...) }` overload uses `calculateFromAdaptiveInfo`: `NavigationBar` if width or height is compact or tabletop, else `NavigationRail`. The "Build adaptive navigation" page still shows it.
- Other parameters: `navigationSuiteColors`, `containerColor` (`background`), `contentColor` (`onBackground`), `state` (`rememberNavigationSuiteScaffoldState()`: `hide`, `show`, `toggle`, `snapTo`), `navigationItemVerticalArrangement` (`Top`), `primaryActionContent` (FAB in the rail header or above the bar), `primaryActionContentHorizontalAlignment` (`End`).
- The scaffold consumes the bar's bottom insets or the rail's start insets.

<!-- snippet: adaptive-navigation-suite -->
```kotlin
import androidx.compose.material3.adaptive.currentWindowAdaptiveInfoV2
import androidx.compose.material3.adaptive.navigationsuite.NavigationSuiteItem
import androidx.compose.material3.adaptive.navigationsuite.NavigationSuiteScaffold
import androidx.compose.material3.adaptive.navigationsuite.NavigationSuiteScaffoldDefaults
import androidx.compose.material3.adaptive.navigationsuite.NavigationSuiteType
import androidx.window.core.layout.WindowSizeClass

enum class Destination(val label: String, val icon: ImageVector) {
    Home("Home", Icons.Filled.Home),
    Favorites("Favorites", Icons.Filled.Favorite),
    Settings("Settings", Icons.Filled.Settings),
}

@Composable
fun AdaptiveApp(content: @Composable (Destination) -> Unit) {
    var current by rememberSaveable { mutableStateOf(Destination.Home) }
    val info = currentWindowAdaptiveInfoV2()
    val type =
        if (info.windowSizeClass.isWidthAtLeastBreakpoint(WindowSizeClass.WIDTH_DP_EXTRA_LARGE_LOWER_BOUND)) {
            NavigationSuiteType.WideNavigationRailExpanded
        } else {
            NavigationSuiteScaffoldDefaults.navigationSuiteType(info)
        }
    NavigationSuiteScaffold(
        navigationSuiteType = type,
        navigationItems = {
            Destination.entries.forEach { dest ->
                NavigationSuiteItem(
                    selected = dest == current,
                    onClick = { current = dest },
                    icon = { Icon(dest.icon, contentDescription = null) },
                    label = { Text(dest.label) },
                    navigationSuiteType = type,
                )
            }
        },
    ) {
        content(current)
    }
}
```

- Pass the same `navigationSuiteType` to every `NavigationSuiteItem`. Its default is computed separately and mismatches a custom scaffold type.

Sources: https://developer.android.com/develop/ui/compose/layouts/adaptive/build-adaptive-navigation, https://developer.android.com/jetpack/androidx/releases/compose-material3

## Pane scaffolds

- Use `NavigableListDetailPaneScaffold(navigator, listPane, detailPane, extraPane?, defaultBackBehavior, paneExpansionDragHandle?, paneExpansionState?)` or `NavigableSupportingPaneScaffold(navigator, mainPane, supportingPane, ...)`. They wrap `ListDetailPaneScaffold` / `SupportingPaneScaffold` and add predictive back.
- Navigator: `rememberListDetailPaneScaffoldNavigator<T>()` or `rememberSupportingPaneScaffoldNavigator<T>()`. `T` is a saveable content key. API: `navigateTo(role, key)`, `navigateBack(behavior)` (both suspend), `canNavigateBack()`, `currentDestination?.contentKey`, `scaffoldValue[role]` (`PaneAdaptedValue.Expanded`, `Hidden`, `Levitated`, `Reflowed`).
- Roles: `ListDetailPaneScaffoldRole.List`/`Detail`/`Extra`; `SupportingPaneScaffoldRole.Main`/`Supporting`/`Extra`.
- Wrap each pane in `AnimatedPane { }`.

Default directive `calculatePaneScaffoldDirective(currentWindowAdaptiveInfoV2())`:

| Width | Max panes | Spacer | Default pane width |
|---|---|---|---|
| Compact, medium | 1 | 0dp | 360dp |
| Expanded | 2 | 24dp | 360dp |
| Large, extra-large | 3 | 24dp | 412dp |

- Tabletop, or one pane with expanded height: 2 vertical partitions (24dp spacer).
- `calculatePaneScaffoldDirectiveWithTwoPanesOnMediumWidth` gives 2 panes at medium; use only for low-density content. `HingePolicy.AvoidSeparating` (default) keeps panes off vertical hinges.
- Adapt strategies (`*PaneScaffoldDefaults.adaptStrategies(...)`): `AdaptStrategy.Hide` (default), `AdaptStrategy.Reflow(reflowUnder)` (needs 2 vertical partitions; supporting pane default is `Reflow(Main)`), `AdaptStrategy.Levitate(alignment, scrim = { LevitatedPaneScrim() })` for the current destination, `.onlyIfSinglePane(directive)`.
- Size panes with `Modifier.preferredWidth(dp or 0..1f)` and `preferredHeight(...)` in the pane scope.
- Drag handle: `paneExpansionDragHandle = { state -> VerticalDragHandle(Modifier.paneExpansionDraggable(state, LocalMinimumInteractiveComponentSize.current, interactionSource), interactionSource = interactionSource) }`. Snap points: `rememberPaneExpansionState(anchors = listOf(PaneExpansionAnchor.Proportion(0.5f), PaneExpansionAnchor.Offset.fromStart(360.dp)))`.

<!-- snippet: adaptive-list-detail -->
```kotlin
import androidx.compose.material3.adaptive.ExperimentalMaterial3AdaptiveApi
import androidx.compose.material3.adaptive.layout.AnimatedPane
import androidx.compose.material3.adaptive.layout.ListDetailPaneScaffoldRole
import androidx.compose.material3.adaptive.navigation.NavigableListDetailPaneScaffold
import androidx.compose.material3.adaptive.navigation.rememberListDetailPaneScaffoldNavigator
import kotlinx.coroutines.launch

@OptIn(ExperimentalMaterial3AdaptiveApi::class)
@Composable
fun Inbox(
    mailIds: List<String>,
    mailList: @Composable (ids: List<String>, selectedId: String?, onOpen: (String) -> Unit) -> Unit,
    mailDetail: @Composable (id: String) -> Unit,
    emptyDetail: @Composable () -> Unit,
) {
    val navigator = rememberListDetailPaneScaffoldNavigator<String>()
    val scope = rememberCoroutineScope()
    NavigableListDetailPaneScaffold(
        navigator = navigator,
        listPane = {
            AnimatedPane {
                mailList(mailIds, navigator.currentDestination?.contentKey) { id ->
                    scope.launch { navigator.navigateTo(ListDetailPaneScaffoldRole.Detail, id) }
                }
            }
        },
        detailPane = {
            AnimatedPane {
                navigator.currentDestination?.contentKey?.let { mailDetail(it) } ?: emptyDetail()
            }
        },
    )
}
```

- Show the selection only when both panes show. Show a back button only when `scaffoldValue[ListDetailPaneScaffoldRole.List] == PaneAdaptedValue.Hidden`.
- If the supporting pane is `Hidden`, offer a button that calls `navigateTo(SupportingPaneScaffoldRole.Supporting)`.

Sources: https://developer.android.com/develop/ui/compose/layouts/adaptive/list-detail, https://developer.android.com/develop/ui/compose/layouts/adaptive/build-a-supporting-pane-layout, https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts

## Back handling and motion

| `BackNavigationBehavior` | Back goes to |
|---|---|
| `PopUntilScaffoldValueChange` (default) | Last destination with a different pane layout |
| `PopUntilContentChange` | Previous content key, or a layout change |
| `PopUntilCurrentDestinationChange` | Previous different pane role |
| `PopLatest` | Previous history entry |

- For a plain `ListDetailPaneScaffold(directive, scaffoldState = navigator.scaffoldState, ...)`, call `ThreePaneScaffoldPredictiveBackHandler(navigator, backBehavior)` yourself.
- Predictive back on Android 15 and lower needs `android:enableOnBackInvokedCallback="true"`; it is on by default when targeting API 36+.
- `AnimatedPane(enterTransition, exitTransition, boundsAnimationSpec)`. `PaneMotionDefaults.AnimationSpec` is a spring (dampingRatio 0.8, stiffness 380).

Sources: https://developer.android.com/develop/ui/compose/layouts/adaptive/list-detail

## Navigation 3 scenes

```kotlin-fragment
@OptIn(ExperimentalMaterial3AdaptiveApi::class)
@Composable
fun AppNav(backStack: NavBackStack<NavKey>) {
    NavDisplay(
        backStack = backStack,
        sceneStrategy = rememberListDetailSceneStrategy<NavKey>(),
        entryProvider = entryProvider {
            entry<Inbox>(metadata = ListDetailSceneStrategy.listPane(detailPlaceholder = { EmptyDetail() })) { InboxList() }
            entry<Mail>(metadata = ListDetailSceneStrategy.detailPane()) { MailDetail(it.id) }
        },
    )
}
```

- Metadata: `ListDetailSceneStrategy.listPane/detailPane/extraPane`, `SupportingPaneSceneStrategy.mainPane/supportingPane/extraPane`, plus `preferredPaneSize(width, height)` and `paneAnimation(...)`.
- `rememberListDetailSceneStrategy(shouldHandleSinglePaneLayout = false, backNavigationBehavior = PopUntilScaffoldValueChange, directive, adaptStrategies, paneExpansionDragHandle, paneExpansionState)`. The supporting-pane strategy defaults to `PopUntilCurrentDestinationChange`.
- With one visible pane the strategy returns no scene unless `shouldHandleSinglePaneLayout = true`.

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive

## Insets and foldables

- Targeting SDK 35 makes the app edge-to-edge on Android 15+. Let `Scaffold` `contentWindowInsets` pad content. Use `WindowInsets.safeDrawing` for content, `safeGestures` for gesture surfaces, `safeContent` for both.
- Pane scaffolds support edge-to-edge since 1.3.0: `Modifier.paneMargins(fixedMargins, vararg insets: RectRulers)` in the pane scope (experimental). The larger of margin and inset wins. The supporting-pane doc sample uses `Modifier.safeContentPadding()` on `AnimatedPane`.
- Posture: `windowPosture.isTabletop` and `hingeList` (`HingeInfo`: `bounds`, `isFlat`, `isVertical`, `isSeparating`, `isOccluding`); helpers such as `separatingVerticalHingeBounds`.
- `collectFoldingFeaturesAsState()` gives `State<List<FoldingFeature>>`. Tabletop = `HALF_OPENED` + `HORIZONTAL`; book = `HALF_OPENED` + `VERTICAL`. The hinge angle is not exposed.
- Fold, unfold and resize recreate the activity: keep state in `rememberSaveable` or a ViewModel.

Sources: https://developer.android.com/develop/ui/compose/layouts/insets, https://developer.android.com/develop/ui/compose/layouts/adaptive/foldables/make-your-app-fold-aware
