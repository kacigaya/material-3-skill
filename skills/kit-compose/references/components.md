# kit components

Contents: Pick a component · Settings · Choices · About · Licenses · Floating navigation bar · Predictive back · Loading and status · Links and time

## Pick a component

| Need | Use |
|---|---|
| A settings list | `SettingsGroup` with `SettingsRow` |
| Theme, wallpaper colors, app language | `ThemePicker`, `DynamicColorRow`, `LanguageRow` |
| One choice out of 2 to 4 | `ChoiceButtons` |
| About screen | `AboutScreen`, `AboutLinkRow`, `AboutDeveloperRow`, `AboutWhatsNewButton`, `ProjectLinks` |
| Open-source licenses | `LicensesScreen`, `LicenseTextScreen` |
| Bottom navigation that floats | `FloatingNavBar` |
| Card motion for the back gesture (Navigation 3) | `rememberBackCard`, `BackCardPage`, `BackCardTransform` |
| Loading with a known layout | `Skeleton` with `Bone` and `TextBone` |
| Loading without a known layout | `LoadingPane` |
| Empty, error or offline state | `StatusMessage` |
| Open a URL | `openLink` |
| Clock times and list dates | `rememberTimeFormatter`, `formatListDate`, `dayGroup` |
| A heading or an icon tile outside a settings row | `SectionTitle`, `IconTile` |

kit has no buttons, text fields, sheets, cards or general dialogs. Use Material 3 for them.

Sources: https://github.com/kacigaya/kit#components

## Settings

With `onCheckedChange`, the whole row is a switch. With `onClick`, it is a button. With neither, it only shows information. Do not put a `Switch` in `trailing`.

<!-- snippet: kit-settings -->
```kotlin
import androidx.compose.ui.graphics.painter.Painter
import app.kit.theme.ThemeMode
import app.kit.ui.DynamicColorRow
import app.kit.ui.SettingsGroup
import app.kit.ui.SettingsRow
import app.kit.ui.ThemePicker
import app.kit.ui.dynamicColorAvailable

@Composable
fun AppearanceSettings(
    themeMode: ThemeMode,
    onThemeModeChange: (ThemeMode) -> Unit,
    dynamicColor: Boolean,
    onDynamicColorChange: (Boolean) -> Unit,
    haptics: Boolean,
    onHapticsChange: (Boolean) -> Unit,
    paletteIcon: Painter,
) {
    val count = if (dynamicColorAvailable) 3 else 2
    SettingsGroup(title = "Appearance") {
        ThemePicker(themeMode, onThemeModeChange, title = "Theme", label = { it.name }, index = 0, count = count)
        DynamicColorRow(
            checked = dynamicColor,
            onCheckedChange = onDynamicColorChange,
            title = "Dynamic color",
            summary = "Colors from your wallpaper",
            icon = paletteIcon,
            index = 1,
            count = count,
        )
        SettingsRow(
            title = "Haptics",
            summary = "Vibrate on touch",
            checked = haptics,
            onCheckedChange = onHapticsChange,
            index = count - 1,
            count = count,
        )
    }
}
```

For icons without a colored tile, pass `plainIcon = true` (kit 0.2.0 or later). `tileColor` and `iconColor` then do nothing. Use one style for all rows of a screen. `ThemePicker`, `DynamicColorRow` and `LanguageRow` do not have this option.

The snippets use fixed English text to stay short. In an app, use `stringResource`.

`LanguageRow(title, summary = { language, setForApp -> ... })` opens the Android language setting of the app. The app must list its locales with `generateLocaleConfig` or `android:localeConfig`.

Sources: https://github.com/kacigaya/kit/blob/main/ui/src/main/kotlin/app/kit/ui/Settings.kt

## Choices

<!-- snippet: kit-choice-buttons -->
```kotlin
import app.kit.ui.Choice
import app.kit.ui.ChoiceButtons

@Composable
fun SortChoice(selected: Int, onSelect: (Int) -> Unit) {
    ChoiceButtons(
        choices = listOf(Choice("Newest"), Choice("Oldest"), Choice("Name")),
        selected = selected,
        onSelect = onSelect,
    )
}
```

- `label` is what a screen reader says. For a short button text, set `text`. For an icon-only button, set `icon` and `text = null`.
- From font scale 1.5, it becomes a vertical radio list.

Sources: https://github.com/kacigaya/kit/blob/main/ui/src/main/kotlin/app/kit/ui/ChoiceButtons.kt

## About

<!-- snippet: kit-about -->
```kotlin
import androidx.compose.ui.graphics.painter.Painter
import app.kit.ui.AboutDeveloperRow
import app.kit.ui.AboutLinkRow
import app.kit.ui.AboutScreen
import app.kit.ui.AboutWhatsNewButton
import app.kit.ui.ProjectLinks
import app.kit.ui.SettingsGroup
import app.kit.ui.openLink

@Composable
fun ExampleAbout(versionName: String, backIcon: Painter, openIcon: Painter, avatar: Painter, onBack: () -> Unit) {
    val context = LocalContext.current
    val links = remember(versionName) { ProjectLinks("https://github.com/example/app", versionName) }
    AboutScreen(
        title = "About",
        appName = "Example",
        version = "Version $versionName",
        backIcon = backIcon,
        backLabel = "Back",
        onBack = onBack,
        action = { AboutWhatsNewButton("What's new", openIcon, onClick = { openLink(context, links.release) }) },
    ) {
        item {
            SettingsGroup(title = "Developer") {
                AboutDeveloperRow("Jane Doe", "github.com/example", avatar, openIcon, onClick = { openLink(context, "https://github.com/example") })
            }
        }
        item {
            SettingsGroup(title = "Project") {
                AboutLinkRow("Source code", "GitHub", openIcon, onClick = { openLink(context, links.source) }, index = 0, count = 2)
                AboutLinkRow("Report a problem", "GitHub issues", openIcon, onClick = { openLink(context, links.issues) }, index = 1, count = 2)
            }
        }
    }
}
```

- `content` is a `LazyListScope`. Put each group in an `item`.
- `ProjectLinks` expects release tags `v<version>` and `PRIVACY.md` on the `main` branch.
- Bundle the avatar as a drawable, so the screen makes no network request.
- A kit checkout from before 0.1.0 has no `avatar` parameter. If the call does not compile, read the function in `kit/ui`.
- If a floating bar covers the list, add its height to the bottom of `contentPadding`.

Sources: https://github.com/kacigaya/kit/blob/main/ui/src/main/kotlin/app/kit/ui/AboutScreen.kt

## Licenses

<!-- snippet: kit-licenses -->
```kotlin
import androidx.compose.ui.graphics.painter.Painter
import app.kit.ui.LicenseEntry
import app.kit.ui.LicenseGroup
import app.kit.ui.LicensesScreen

@Composable
fun ExampleLicenses(openIcon: Painter, backIcon: Painter, onOpen: (LicenseGroup) -> Unit, onBack: () -> Unit) {
    LicensesScreen(
        title = "Licenses",
        groups = listOf(
            LicenseGroup("GNU General Public License 3.0", listOf(LicenseEntry("kit", "0.2.0"))),
            LicenseGroup("SIL Open Font License 1.1", listOf(LicenseEntry("Allo", "Variable font"))),
        ),
        onOpen = { group, _ -> onOpen(group) },
        openIcon = openIcon,
        backIcon = backIcon,
        backLabel = "Back",
        onBack = onBack,
    )
}
```

Open `LicenseTextScreen(title, paragraphs, backIcon, backLabel, onBack)` for the full text. The app reads the text from its own resources.

Sources: https://github.com/kacigaya/kit/blob/main/ui/src/main/kotlin/app/kit/ui/Licenses.kt

## Floating navigation bar

Each tab is a `Triple(key, label, icon)`. Draw the filled icon for the selected tab. The bar labels each tab for screen readers, so the icon has no content description.

<!-- snippet: kit-floating-nav-bar -->
```kotlin
import androidx.compose.ui.graphics.painter.Painter
import app.kit.ui.FloatingNavBar

enum class Tab { Home, Library }

@Composable
fun ExampleNavBar(selected: Tab, onSelect: (Tab) -> Unit, home: Painter, homeFilled: Painter, library: Painter, libraryFilled: Painter) {
    FloatingNavBar(
        tabs = listOf(
            Triple(Tab.Home, "Home") { Icon(if (selected == Tab.Home) homeFilled else home, contentDescription = null) },
            Triple(Tab.Library, "Library") { Icon(if (selected == Tab.Library) libraryFilled else library, contentDescription = null) },
        ),
        selected = selected,
        onSelect = onSelect,
    )
}
```

Sources: https://github.com/kacigaya/kit/blob/main/ui/src/main/kotlin/app/kit/ui/FloatingNavBar.kt

## Predictive back

This needs `androidx.navigation3:navigation3-ui` in the app. `BackCard` draws the motion. `NavDisplay` keeps the back handling.

<!-- snippet: kit-back-card -->
```kotlin
import androidx.navigation3.runtime.NavEntry
import androidx.navigation3.runtime.NavEntryDecorator
import androidx.navigation3.runtime.rememberSaveableStateHolderNavEntryDecorator
import androidx.navigation3.ui.NavDisplay
import app.kit.ui.BackCardPage
import app.kit.ui.BackCardTransform
import app.kit.ui.rememberBackCard

@Composable
fun ExampleNavigation(backStack: MutableList<Any>, entries: (Any) -> NavEntry<Any>) {
    val backCard = rememberBackCard { backStack.size }
    val page = remember(backCard) { NavEntryDecorator<Any> { entry -> BackCardPage(backCard) { entry.Content() } } }
    NavDisplay(
        backStack = backStack,
        onBack = { backStack.removeLastOrNull() },
        entryDecorators = listOf(rememberSaveableStateHolderNavEntryDecorator(), page),
        predictivePopTransitionSpec = { BackCardTransform },
        entryProvider = entries,
    )
}
```

Sources: https://github.com/kacigaya/kit/blob/main/ui/src/main/kotlin/app/kit/ui/BackCard.kt

## Loading and status

<!-- snippet: kit-loading-status -->
```kotlin
import app.kit.theme.Space
import app.kit.ui.Bone
import app.kit.ui.Skeleton
import app.kit.ui.StatusMessage
import app.kit.ui.TextBone

@Composable
fun SongListSkeleton() {
    Skeleton(label = "Loading songs") {
        Column(verticalArrangement = Arrangement.spacedBy(Space.S16)) {
            repeat(6) {
                Row(horizontalArrangement = Arrangement.spacedBy(Space.S12), verticalAlignment = Alignment.CenterVertically) {
                    Bone(Modifier.size(48.dp), shape = MaterialTheme.shapes.medium)
                    TextBone(MaterialTheme.typography.bodyLarge, Modifier.fillMaxWidth(0.6f))
                }
            }
        }
    }
}

@Composable
fun Offline(onRetry: () -> Unit) {
    StatusMessage(
        title = "You are offline",
        modifier = Modifier.fillMaxSize(),
        body = "Connect to the internet and try again.",
        actionLabel = "Try again",
        onAction = onRetry,
    )
}
```

- `StatusMessage` and `LoadingPane` take the full width. Pass `Modifier.fillMaxSize()` for a full screen, or nothing for an inline message.
- A screen reader gets only the `label` of a `Skeleton`, not its content.
- `Skeleton` and `StatusMessage` stop their motion when the user turns system animations off.

Sources: https://github.com/kacigaya/kit/blob/main/ui/src/main/kotlin/app/kit/ui/Skeleton.kt · https://github.com/kacigaya/kit/blob/main/ui/src/main/kotlin/app/kit/ui/StatusViews.kt

## Links and time

<!-- snippet: kit-time -->
```kotlin
import app.kit.ui.formatListDate
import app.kit.ui.rememberTimeFormatter
import java.time.Instant

@Composable
fun MessageDate(sentAt: Instant) {
    val time = rememberTimeFormatter()
    Text(formatListDate(sentAt, time), style = MaterialTheme.typography.labelMedium)
}
```

- `formatListDate` gives the time today, the month and day this year, and the short date before that.
- `dayGroup(instant, today)` gives `Today`, `Yesterday` or `Earlier` for list headers.
- `openLink(context, url)` opens only `https`, `http`, `mailto` and `tel`. If it returns false, tell the user.

Sources: https://github.com/kacigaya/kit/blob/main/ui/src/main/kotlin/app/kit/ui/TimeText.kt · https://github.com/kacigaya/kit/blob/main/ui/src/main/kotlin/app/kit/ui/Links.kt
