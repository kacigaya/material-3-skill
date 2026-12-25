# kit update check

Contents: Before you add it · Controller and dialog

## Before you add it

`kit-update` reads the app's GitHub releases, downloads the new APK, checks it, and opens the system installer.

- It adds the `INTERNET` and `REQUEST_INSTALL_PACKAGES` permissions. Tell the user, and add the GitHub request to the app's privacy notes.
- Google Play and F-Droid builds must not contain it. Use a product flavor without it.
- The app's `versionName` must be `X.Y.Z`, optionally with `-alpha.N`, `-beta.N` or `-rc.N`. The release tag is `v<versionName>`.
- Each release needs the APK and a `SHA256SUMS.txt` in `sha256sum` format. Without the checksum file, the app does not offer the release. If the checksum does not match, the update fails.
- Each release needs a higher `versionCode` and the same signing key.

Sources: https://github.com/kacigaya/kit#components

## Controller and dialog

Create one `UpdateController` per app, in the `Application` or in one activity-scoped `ViewModel`.

<!-- snippet: kit-update -->
```kotlin
import android.content.Context
import androidx.compose.ui.graphics.painter.Painter
import app.kit.update.UpdateController
import app.kit.update.UpdateDialog
import app.kit.update.UpdateSource
import app.kit.update.UpdateStrings
import kotlinx.coroutines.CoroutineScope

fun exampleUpdates(context: Context, scope: CoroutineScope, versionName: String) = UpdateController(
    context = context,
    scope = scope,
    source = UpdateSource("example", "app", userAgent = "Example/$versionName") { "example-$it.apk" },
    currentVersion = versionName,
)

@Composable
fun UpdateHost(updates: UpdateController, strings: UpdateStrings, icon: Painter, automatic: Boolean) {
    val state by updates.state.collectAsState()
    LaunchedEffect(updates, automatic) { if (automatic) updates.check() }
    UpdateDialog(state, strings, icon, onUpdate = updates::install, onDismiss = updates::dismiss)
}
```

- `check()` asks GitHub at most once in 24 hours. Use `check(force = true)` for a button.
- `UpdateCheckRow` is a settings row with that button. Pass `checking = lastCheck == LastCheck.Checking`, from `updates.lastCheck`.
- `UpdateStrings` holds every text of the dialog. `title` gets the version, and `downloading` gets the percentage.
- The app owns the setting for automatic checks. If it is off, do not call `check()` at launch.

Sources: https://github.com/kacigaya/kit/blob/main/update/src/main/kotlin/app/kit/update/UpdateController.kt · https://github.com/kacigaya/kit/blob/main/update/src/main/kotlin/app/kit/update/UpdateDialog.kt
