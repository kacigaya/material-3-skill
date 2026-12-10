# Compose setup and theme

Gradle setup, version check, `MaterialExpressiveTheme`, color schemes, type, shapes, motion scheme and content color for Compose `material3` 1.5.0. Load it before you write or review a Compose theme.

Contents: Gradle and version check · MaterialExpressiveTheme vs MaterialTheme · Color schemes · Brand scheme from Theme Builder · Contrast levels · Typography · Shapes · Motion scheme · Content color and tonal elevation

## Gradle and version check

```toml
[versions]
composeBom = "2026.12.00"

[libraries]
androidx-compose-bom = { group = "androidx.compose", name = "compose-bom", version.ref = "composeBom" }
androidx-compose-material3 = { group = "androidx.compose.material3", name = "material3" }
```

- BOM `2026.12.00` resolves `material3` 1.5.0 and Compose `ui` / `foundation` / `animation` 1.13.1. Use `implementation(platform(libs.androidx.compose.bom))`.
- `material3` 1.5.0 brings `androidx.graphics:graphics-shapes` 1.0.1 (compile scope). Pin `graphics-shapes` 1.1.0 (latest) only if you need it; `material3` 1.6.0-alpha01 moves to 1.1.0.
- `material3-ripple` (new in 1.5.0) replaces `androidx.compose.material:material-ripple`. Apps that use `material3` need nothing extra.
- `material-icons-core` stays at 1.7.8 in this BOM.

Check the resolved version, not the declared one:

```bash
./gradlew :app:dependencies --configuration releaseRuntimeClasspath | grep "androidx.compose.material3:material3"
```

| Resolved `material3` | Action |
|---|---|
| 1.5.0 or newer stable | Use these files as written. |
| 1.5.0 alpha / beta / rc | Upgrade to 1.5.0. Names and opt-ins moved between alphas. |
| 1.4.x | Only `ShortNavigationBar` and `WideNavigationRail` are public. The rest is `internal` or missing: [api-status.md](api-status.md#what-14x-lacks). Ask before you upgrade. |
| 1.6.0-alpha01/02 | Works. Check [api-status.md](api-status.md#160-alpha-changes). |

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3 · https://developer.android.com/develop/ui/compose/designsystems/material3 · https://m3.material.io/develop/android/jetpack-compose

## MaterialExpressiveTheme vs MaterialTheme

| | `MaterialTheme(colorScheme, motionScheme, shapes, typography)` | `MaterialExpressiveTheme(colorScheme?, motionScheme?, shapes?, typography?)` |
|---|---|---|
| Parameter default | Current theme value | `null` |
| At the root | `lightColorScheme()`, `MotionScheme.standard()`, `Shapes()`, `Typography()` | `expressiveLightColorScheme()`, `MotionScheme.expressive()`, `Shapes()`, `Typography()` |
| Under a `MaterialExpressiveTheme` | Inherits | `null` parameters inherit |
| Under a plain `MaterialTheme` only | Inherits | `null` parameters reset to the expressive defaults; outer colors are lost |

- Both provide the ripple `LocalIndication`, selection colors from `primary`, and `LocalTextStyle = typography.bodyLarge`.
- Use one `MaterialExpressiveTheme` at the app root. Pass dark and dynamic schemes yourself: its default scheme is light only.
- If you add it under an existing `MaterialTheme`, pass `colorScheme = MaterialTheme.colorScheme`.
- To change one value for a subtree, nest `MaterialTheme(…)`, for example `motionScheme = MotionScheme.standard()`.

<!-- snippet: compose-app-theme -->
```kotlin
@Composable
fun ExpressiveAppTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    dynamicColor: Boolean = true,
    content: @Composable () -> Unit,
) {
    val context = androidx.compose.ui.platform.LocalContext.current
    val colorScheme = when {
        dynamicColor && android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.S ->
            if (darkTheme) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
        darkTheme -> darkColorScheme()
        else -> expressiveLightColorScheme()
    }
    MaterialExpressiveTheme(
        colorScheme = colorScheme,
        motionScheme = MotionScheme.expressive(),
        content = content,
    )
}
```

Sources: https://developer.android.com/develop/ui/compose/designsystems/material3 · https://developer.android.com/develop/ui/compose/designsystems/custom

## Color schemes

| Builder | Notes |
|---|---|
| `lightColorScheme(…)` / `darkColorScheme(…)` | 48 roles with baseline defaults (seed #6750A4). |
| `expressiveLightColorScheme()` | `lightColorScheme()` with `onPrimaryContainer`, `onSecondaryContainer`, `onTertiaryContainer`, `onErrorContainer` at tone 30 (baseline: tone 10). No parameters. |
| `dynamicLightColorScheme(context)` / `dynamicDarkColorScheme(context)` | `@RequiresApi(31)`. API 34+ reads the system scheme; API 31-33 derives it from the wallpaper palette. |
| none | No `expressiveDarkColorScheme()` exists. Use `darkColorScheme()` or your generated dark scheme. |

- Role meanings and pairs: [../styles/color.md](../styles/color.md). Tones and hex: [../tokens/sys-tokens.md](../tokens/sys-tokens.md).
- Keep a fallback scheme for Android 11 and lower. Test with dynamic color off.
- `ColorScheme` has no `isLight`. Keep a `darkTheme` flag at theme level.
- Put content on the matching `on*` role. Mixed pairs (for example `primaryContainer` content on `tertiaryContainer`) fail contrast.

Sources: https://developer.android.com/develop/ui/compose/designsystems/material3 · https://developer.android.com/develop/ui/compose/designsystems/material2-material3 · https://m3.material.io/styles/color/roles

## Brand scheme from Theme Builder

- Generate light and dark schemes from brand source colors with Material Theme Builder. It exports Compose `Color.kt` and `Theme.kt`.
- Use every exported role. Do not set three roles and keep baseline purple for the rest. The snippet shows three roles only to stay short.
- When you migrate an XML theme, its values are the source of truth. Do not invent values.
- Extra roles (for example `caution` / `onCaution`): an `@Immutable` data class in a `staticCompositionLocalOf`, provided next to the theme.

<!-- snippet: compose-brand-scheme -->
```kotlin
private val BrandLightScheme = lightColorScheme(
    primary = Color(0xFF476810),
    onPrimary = Color(0xFFFFFFFF),
    primaryContainer = Color(0xFFC7F089),
)

private val BrandDarkScheme = darkColorScheme(
    primary = Color(0xFFACD370),
    onPrimary = Color(0xFF213600),
    primaryContainer = Color(0xFF324F00),
)

@Composable
fun BrandTheme(darkTheme: Boolean = isSystemInDarkTheme(), content: @Composable () -> Unit) {
    MaterialExpressiveTheme(colorScheme = if (darkTheme) BrandDarkScheme else BrandLightScheme, content = content)
}
```

Sources: https://developer.android.com/develop/ui/compose/designsystems/material3 · https://developer.android.com/develop/ui/compose/designsystems/custom · https://developer.android.com/develop/ui/compose/designsystems/migrate-xml-theme-to-compose

## Contrast levels

- M3 has three user contrast levels (standard, medium, high) in light and dark: [../styles/color.md](../styles/color.md).
- `material3` 1.5.0 has no contrast-level API. Scheme builders take no contrast parameter.
- Use role pairs only, so a higher-contrast scheme applies everywhere. Never put fixed hex values or palette tones in components.
- For a brand scheme, generate one scheme per contrast level and pick it in your theme function.

Sources: https://m3.material.io/styles/color/system/how-the-system-works · https://m3.material.io/styles/color/roles

## Typography

- 15 baseline styles and 15 `*Emphasized` styles: same size and line height, heavier weight. Values: [../tokens/sys-tokens.md](../tokens/sys-tokens.md).
- Use emphasized styles for a selected item, a key number or a hero headline. Keep body copy on baseline styles.
- `Typography(fontFamily = …)` (new in 1.5.0) sets one family for every style without its own. The release notes call it `defaultFontFamily`; the source parameter is `fontFamily`.
- Variable or multi-weight font: include weights 400, 500 and 700, so emphasized styles do not get a synthetic bold.
- 1.6.0-alpha02 changes `letterSpacing` of `displayLarge` (-0.25.sp), `titleMedium` (0.15.sp), `bodyMedium` (0.25.sp), `displayLargeEmphasized` (-0.25.sp), `bodyLargeEmphasized` (0.5.sp). Keep old values with `.copy(letterSpacing = …)`.

<!-- snippet: compose-typography -->
```kotlin
fun brandTypography(brand: androidx.compose.ui.text.font.FontFamily): Typography =
    Typography(fontFamily = brand)

@Composable
fun EmphasizedPlanHeader(name: String, price: String) {
    Column {
        Text(name, style = MaterialTheme.typography.titleLargeEmphasized)
        Text(price, style = MaterialTheme.typography.displaySmallEmphasized)
        Text("Billed yearly", style = MaterialTheme.typography.bodyMedium)
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/designsystems/material3 · https://developer.android.com/jetpack/androidx/releases/compose-material3 · https://m3.material.io/styles/typography/type-scale-tokens

## Shapes

| `MaterialTheme.shapes.` | Corner | Status |
|---|---|---|
| `extraSmall` / `small` / `medium` / `large` | 4 / 8 / 12 / 16dp | |
| `largeIncreased` | 20dp | M3E new |
| `extraLarge` | 28dp | |
| `extraLargeIncreased` | 32dp | M3E new |
| `extraExtraLarge` | 48dp | M3E new |
| none / full | `RectangleShape` / `CircleShape` | Not in `Shapes` in 1.5.0; 1.6.0-alpha02 adds `Shapes.none` / `Shapes.full` |

- The primary `Shapes(…)` constructor takes all eight steps. The 5-parameter constructor keeps the new steps at default.
- Bug in 1.5.0: `Shapes.copy()` with only classic parameters resets the three new steps (fixed in 1.6.0-alpha02). Build a new `Shapes(…)` instead.
- `MaterialShapes` and morphing: [motion-shapes.md](motion-shapes.md).

<!-- snippet: compose-shapes -->
```kotlin
val ExpressiveBrandShapes = Shapes(
    extraSmall = RoundedCornerShape(4.dp),
    small = RoundedCornerShape(8.dp),
    medium = RoundedCornerShape(12.dp),
    large = RoundedCornerShape(16.dp),
    extraLarge = RoundedCornerShape(28.dp),
    largeIncreased = RoundedCornerShape(20.dp),
    extraLargeIncreased = RoundedCornerShape(32.dp),
    extraExtraLarge = RoundedCornerShape(48.dp),
)

@Composable
fun IncreasedHeroCard(content: @Composable ColumnScope.() -> Unit) {
    Card(shape = MaterialTheme.shapes.extraLargeIncreased, content = content)
}
```

Sources: https://developer.android.com/develop/ui/compose/designsystems/material3 · https://developer.android.com/jetpack/androidx/releases/compose-material3 · https://m3.material.io/styles/shape/corner-radius-scale

## Motion scheme

- Read `MaterialTheme.motionScheme`. Set it on `MaterialExpressiveTheme` or `MaterialTheme`.
- `MotionScheme.expressive()` (spatial springs overshoot) is the `MaterialExpressiveTheme` default. `MotionScheme.standard()` is the `MaterialTheme` default.
- `LocalMotionScheme` does not exist in 1.5.0.
- Spring values: [../tokens/sys-tokens.md](../tokens/sys-tokens.md). Custom animations: [motion-shapes.md](motion-shapes.md).

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3 · https://m3.material.io/styles/motion/overview/how-it-works

## Content color and tonal elevation

- `LocalContentColor`: default color of `Text` and `Icon`. `Surface`, cards, buttons and bars set it from their container.
- `contentColorFor(color)`: the matching `on*` role, or the current `LocalContentColor` for a color outside the scheme.
- `Surface(tonalElevation = …)` changes the color only when `color` is `colorScheme.surface` (`surfaceTint` overlay). `shadowElevation` draws a shadow; use it only to separate from a patterned background.
- `LocalTonalElevationEnabled provides false` turns tonal elevation off for a subtree. Prefer `surfaceContainer*` roles for hierarchy.

<!-- snippet: compose-content-color -->
```kotlin
@Composable
fun CountPill(label: String) {
    val container = MaterialTheme.colorScheme.tertiaryContainer
    Surface(color = container, contentColor = contentColorFor(container), shape = CircleShape) {
        Text(label, modifier = Modifier.padding(horizontal = 8.dp))
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/designsystems/material2-material3 · https://developer.android.com/develop/ui/compose/designsystems/material3 · https://m3.material.io/styles/elevation/applying-elevation
