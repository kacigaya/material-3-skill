# Compose migration and audit

M2 → M3 mapping, the steps from baseline M3 to M3 Expressive, and a ripgrep audit for Compose screens. Load it when you migrate a Compose app or review a screen against M3 Expressive. Report findings first; change code only when asked.

Contents: M2 to M3 · M3 to M3 Expressive · Audit procedure · Report format

## M2 to M3

`androidx.compose.material:material` is deprecated: migrate to `androidx.compose.material3:material3` 1.5.0 or later. New apps start on M3. For an existing app: add M3 next to M2, add M3 themes, migrate screen by screen, then remove M2 themes and the M2 dependency. Do not ship M2 and M3 together long-term.

| M2 | M3 |
|---|---|
| `MaterialTheme(colors = …)`, `lightColors()` / `darkColors()` | `MaterialTheme(colorScheme = …)`, `lightColorScheme()` / `darkColorScheme()` |
| `colors.isLight` | Your own `darkTheme` flag (`ColorScheme` has no `isLight`) |
| `Typography(defaultFontFamily = …)` | `Typography(fontFamily = …)` (1.5.0) or `fontFamily` per `TextStyle` |
| `h1` `h2` `h3` / — / `h4` `h5` `h6` | `displayLarge` `displayMedium` `displaySmall` / `headlineLarge` / `headlineMedium` `headlineSmall` `titleLarge` |
| `subtitle1` `subtitle2` `body1` `body2` `caption` `button` `overline` | `titleMedium` `titleSmall` `bodyLarge` `bodyMedium` `bodySmall` `labelLarge` `labelSmall` (`labelMedium` is new) |
| `Shapes(small, medium, large)` | `Shapes(extraSmall, small, medium, large, extraLarge, …)`; none / full = `RectangleShape` / `CircleShape` |
| `ContentAlpha.high` / `.medium` / `.disabled` | `onSurface` / `onSurfaceVariant` / `onSurface.copy(alpha = 0.38f)` |
| `Surface(elevation)`, `LocalAbsoluteElevation`, `ElevationOverlay` | `Surface(tonalElevation, shadowElevation)`, `LocalAbsoluteTonalElevation`, no overlay |
| `backgroundColor` parameters | `containerColor` |
| `BottomNavigation` / `BottomNavigationItem` | `NavigationBar` / `NavigationBarItem` (M3E: `ShortNavigationBar`) |
| `Chip` | `AssistChip` or `SuggestionChip` (M3E: XS button) |
| `ModalBottomSheetLayout`, `BottomDrawer` | `ModalBottomSheet` |
| `ModalDrawer`; `Scaffold(drawerContent = …)`, `ScaffoldState` | `ModalNavigationDrawer` (M3E: `ModalWideNavigationRail`); no drawer parameters on `Scaffold` |
| `BackdropScaffold` | `Scaffold` or `BottomSheetScaffold` |
| `swipeable` | Not available in M3 |
| `SnackbarData` | `SnackbarData` + `SnackbarVisuals` |
| `TopAppBar` elevation tricks | `scrollBehavior` + `Modifier.nestedScroll` |
| `RippleTheme`, `LocalRippleTheme` | `RippleConfiguration`, `LocalRippleConfiguration` |

- Colors: there is no 1:1 mapping. Feed the M2 colors into Material Theme Builder as sources: `primary` → Primary, `primaryVariant` → Secondary, `secondary` → Tertiary, `surface` or `background` → Neutral.
- XML themes: `Theme.MaterialComponents.*` → `Theme.Material3.*`; map `colorPrimary` → `primary`, `colorPrimaryVariant` → `primaryContainer` or `secondary`, `colorAccent` → `secondary` or `tertiary`. Keep the XML values as the source of truth.
- M2 value-based text fields are deprecated since Compose 1.13; move to the `TextFieldState` overloads of the M3 fields.

Sources: https://developer.android.com/develop/ui/compose/designsystems/material2-material3 · https://developer.android.com/develop/ui/compose/designsystems/migrate-xml-theme-to-compose

## M3 to M3 Expressive

1. Check the resolved `material3` version ([setup-theme.md](setup-theme.md#gradle-and-version-check)). Below 1.5.0, stop and ask before upgrading.
2. Wrap the app in `MaterialExpressiveTheme` with explicit light, dark and dynamic schemes ([setup-theme.md](setup-theme.md#materialexpressivetheme-vs-materialtheme)).
3. Fix deprecations and remove opt-ins that 1.5.0 no longer needs ([api-status.md](api-status.md)).
4. Replace components that are not recommended in M3E ([api-status.md](api-status.md#old-to-m3e-mapping)): segmented buttons, small FABs, bottom app bar, baseline medium and large app bars, navigation bar, rail and drawer, assist and suggestion chips.
5. Pass `shapes` to buttons, icon buttons, toggles and chips to get the press and selection morph ([components.md](components.md)).
6. Replace in-screen `tween()` / easing animations with `MaterialTheme.motionScheme` springs ([motion-shapes.md](motion-shapes.md)).
7. Make the main action bigger (medium or large button or FAB) and use emphasized type for the key text. Keep one or two expressive moments per screen.
8. Test light, dark, dynamic color off, 200% font scale and reduced motion.

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3 · https://m3.material.io/develop/android/jetpack-compose

## Audit procedure

Run from the module root. Each hit is a candidate, not a verdict: a flat progress indicator or a `tween` in a screen transition can be right.

```bash
./gradlew :app:dependencies --configuration releaseRuntimeClasspath | grep "androidx.compose.material3:material3"
rg -n "MaterialExpressiveTheme\(|MaterialTheme\(" -g '*.kt'
rg -n "ExperimentalMaterial3ExpressiveApi|ExperimentalMaterial3Api" -g '*.kt'
```

- Hardcoded colors (use `MaterialTheme.colorScheme` roles): `rg -n "Color\(0x|Color\.(Red|Blue|Green|Black|White|Gray)" -g '*.kt' -g '!**/theme/**'`
- Hardcoded type (use `MaterialTheme.typography`): `rg -n "fontSize\s*=\s*[0-9.]+\.sp|fontWeight\s*=" -g '*.kt' -g '!**/theme/**'`
- Hardcoded corners (use `MaterialTheme.shapes` or `MaterialShapes`): `rg -n "RoundedCornerShape\([0-9]+\.dp\)" -g '*.kt' -g '!**/theme/**'`
- Component motion (use `motionScheme` spatial / effects specs): `rg -n "tween\(|keyframes\s*\{|LinearEasing|FastOutSlowInEasing" -g '*.kt'`
- Deprecated APIs (replacements: [api-status.md](api-status.md#deprecated-in-150)): `rg -n "ListItem\(\s*headlineContent|DockedSearchBar\(|TopSearchBar\(|SearchBar\(\s*query|rememberModalBottomSheetState|rememberStandardBottomSheetState|rememberPlainTooltipPositionProvider|rememberRichTooltipPositionProvider|\bTabRow\(|ScrollableTabRow\(|\bDivider\(" -g '*.kt'`
- Value sliders (use `state` overloads): `rg -n "(Range)?Slider\(\s*value\s*=" -g '*.kt'`
- Old components (M3E replacements in [api-status.md](api-status.md#old-to-m3e-mapping)): `rg -n "\b(NavigationBar|NavigationRail|ModalNavigationDrawer|BottomAppBar|SmallFloatingActionButton|MediumTopAppBar|LargeTopAppBar|SingleChoiceSegmentedButtonRow|MultiChoiceSegmentedButtonRow|AssistChip|SuggestionChip)\(" -g '*.kt'`
- Missing labels (`null` only if a visible label or the parent describes the element): `rg -n "contentDescription\s*=\s*null" -g '*.kt'`
- Small targets (custom clickables need 48 x 48dp, for example `Modifier.minimumInteractiveComponentSize()`; M3 components enforce it): `rg -n "\.clickable|\.toggleable|\.selectable|pointerInput\(" -g '*.kt'`

Then check by reading the screen:
- Root theme is `MaterialExpressiveTheme`, or a `MaterialTheme` with `MotionScheme.expressive()`, and dark and dynamic schemes are passed.
- Text sits on the matching `on*` role. Contrast ≥ 4.5:1 for small text, 3:1 for large text.
- Icon-only buttons have `contentDescription` and, if unclear, a tooltip. Toggles, split buttons and FAB menus announce their state.
- Connected single-select groups use the radio role; radio lists use `Modifier.selectableGroup()`.
- Abstract `MaterialShapes` only on images and decoration, never on text containers.
- State is never shown by motion or color alone. The layout survives 200% font scale.

Sources: https://m3.material.io/foundations/designing/color-contrast · https://developer.android.com/develop/ui/compose/components/radio-button · https://developer.android.com/develop/ui/compose/components/fab-menu

## Report format

```markdown
## M3 Expressive review: <screen>
material3: <resolved version> · theme: <MaterialExpressiveTheme | MaterialTheme>

### Must fix
- <file:line> <problem> -> <fix>

### Should fix
- <file:line> <problem> -> <fix>

### Expressive opportunities
- <where> <what to add> <why it guides attention>
```

Sources: https://m3.material.io/develop/android/jetpack-compose
