# kit setup and theme

Contents: Install · Brand colors · Theme · Night mode · Typography · Tokens

## Install

kit 0.1.0 is not on Maven Central yet. Look at https://repo1.maven.org/maven2/io/github/kacigaya/kit-ui/ first. If the page exists, use the dependency block below and skip the submodule.

```kotlin-fragment
dependencies {
    implementation("io.github.kacigaya:kit-ui:0.1.0")
}
```

If the page does not exist, add the same dependency and build kit from a submodule:

```sh
git submodule add https://github.com/kacigaya/kit.git kit
```

In `settings.gradle.kts`:

```kotlin-fragment
includeBuild("kit") {
    dependencySubstitution {
        substitute(module("io.github.kacigaya:kit-theme")).using(project(":theme"))
        substitute(module("io.github.kacigaya:kit-ui")).using(project(":ui"))
        substitute(module("io.github.kacigaya:kit-update")).using(project(":update"))
    }
}
```

- With the submodule, the app needs the same Android Gradle Plugin version as kit. Read it in `kit/gradle/libs.versions.toml`.
- kit needs its own SDK path. Copy the app's `local.properties` into `kit/`, or set `ANDROID_HOME`. In CI, check out submodules recursively.
- Older apps use the names `app.kit:theme`, `app.kit:ui` and `app.kit:update` in both files. They keep working. Do not rename them unless asked.
- Set `compileSdk { version = release(37) { minorApiLevel = 2 } }` and `minSdk = 26`.

Sources: https://github.com/kacigaya/kit#install

## Brand colors

Generate the color schemes from one seed color. The script needs [uv](https://docs.astral.sh/uv/). Ask the user for the seed color if the app has none.

```sh
uv run https://raw.githubusercontent.com/kacigaya/kit/main/tools/gen_color_schemes.py "#3D5A98" app/src/main/kotlin/com/example/ui/theme/ExampleBrand.kt
```

It writes `val ExampleBrand = KitBrand(...)` with six schemes: light and dark, each in standard, medium and high contrast. The value name comes from the file name, and the package from the path after `src/<source set>/kotlin/`. Do not edit the file; run the script again.

Sources: https://github.com/kacigaya/kit#theme

## Theme

<!-- snippet: kit-theme -->
```kotlin
import app.kit.theme.KitBrand
import app.kit.theme.KitTheme
import app.kit.theme.ThemeMode

@Composable
fun ExampleTheme(
    brand: KitBrand,
    themeMode: ThemeMode,
    dynamicColor: Boolean,
    content: @Composable () -> Unit,
) {
    KitTheme(brand = brand.copy(rond = 100f), themeMode = themeMode, dynamicColor = dynamicColor, content = content)
}
```

- `themeMode` is `System` (default), `Light` or `Dark`.
- `dynamicColor` (default true) uses the wallpaper colors on Android 12+. Otherwise the brand schemes apply, and they follow the system contrast level on Android 14+.
- `rond` (0 to 100, default 50) sets how round the Allo font is.
- `KitTheme` already sets the expressive motion scheme. For your own components, animate with `MaterialTheme.motionScheme`.

Sources: https://github.com/kacigaya/kit#theme

## Night mode

`setAppNightMode` makes the splash screen, the window background and WebViews follow the choice in the app. It also stops Android from darkening the Light theme.

<!-- snippet: kit-night-mode -->
```kotlin
import android.app.Activity
import android.os.Bundle
import app.kit.theme.ThemeMode
import app.kit.theme.setAppNightMode

abstract class ExampleActivity : Activity() {
    abstract val savedThemeMode: ThemeMode

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setAppNightMode(this, savedThemeMode)
    }

    fun onThemeModeChange(themeMode: ThemeMode) = setAppNightMode(this, themeMode)
}
```

- Call it in `onCreate` with the activity, after `installSplashScreen()` and `setTheme`, and before `setContent`. A first call from a composition is too late.
- Call it again when the user changes the setting.
- Create each `WebView` with `ContextThemeWrapper(context, android.R.style.Theme_DeviceDefault_DayNight)`. If not, it reports a dark color scheme on Android 16+.

Sources: https://github.com/kacigaya/kit#theme

## Typography

`KitTheme` sets all Material type styles, with the emphasized ones, in the bundled Allo variable font. Use `MaterialTheme.typography`. For a custom style, use `alloFamily(opticalSize, rond)` with an optical size from 9 to 32.

Allo has the SIL Open Font License 1.1. Add it to the app's license screen.

Sources: https://github.com/kacigaya/kit#typography

## Tokens

| Token | Use |
|---|---|
| `Space.S2`, `S4`, `S8`, `S12`, `S16`, `S24`, `S32`, `S48` | Spacing in dp |
| `Space.ScreenMargin` | Side margin: 16 dp, or 24 dp from 600 dp window width (composable) |
| `Space.CardPadding` | 16 dp |
| `Space.ContentMaxWidth` | 840 dp, the maximum width of centered content |
| `KitEasing.BackGesture`, `EmphasizedDecelerate`, `EmphasizedAccelerate` | Only for transitions that a gesture moves. Otherwise use `motionScheme` |
| `screenCornerRadius()` | Corner radius of the display, else 28 dp (composable) |
| `readableOn(container, preferred)` | A text color with 4.5:1 contrast on any container color |

Sources: https://github.com/kacigaya/kit#tokens
