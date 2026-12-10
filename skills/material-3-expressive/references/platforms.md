# Platform support

Which Material 3 and M3 Expressive features exist on Jetpack Compose, Android Views (MDC-Android), Flutter and the web, and how to implement M3E where the library lacks it. Load it before you start work on a platform other than Compose, or when you pick a platform.

Contents: Status by platform · Jetpack Compose · Android Views (MDC-Android) · Flutter · Web · Compose Multiplatform and desktop

## Status by platform

| Platform | Library status | M3 | M3 Expressive |
|---|---|---|---|
| Jetpack Compose | Recommended for Android. Built in-house, gets Material updates first. `material3` 1.5.0 stable (2026-11-18). | Yes | Yes (since 2025-05-13) |
| Android Views (MDC-Android) | Maintenance mode: critical fixes only. Material Views 1.14 is the final stable release (2026-05-19). | Yes | Partial (since 2025-05-13), see below |
| Flutter | Maintained by the Flutter team, periodic Material updates | Yes | No |
| Web (Material Web Components) | Maintenance mode: no updates | Yes | No |

Feature availability (component and style pages):

| Feature | Compose | MDC-Android | Flutter | Web |
|---|---|---|---|---|
| Expressive buttons, icon buttons, button groups, split button, FAB and extended FAB sizes | Yes | Yes | No | No |
| FAB menu | Yes | No | No | No |
| Docked and floating toolbars | Yes | Yes | No (bottom app bar only) | No |
| Flexible app bars, navigation bar, navigation rail | Yes | Yes | No | No |
| Expressive lists, loading indicator, wavy progress, slider updates | Yes | Yes | No | No |
| Vertical menus, expressive chips, expressive search, scroll time picker | Yes | No | No | No |
| Motion physics (springs) | Yes, in components | Spring tokens only, not in components | No | Approximate with curves |
| Shape library (35 shapes) | Yes | Yes | No | No |
| Shape morph | Yes | No | No | No |

Sources: https://m3.material.io/develop · https://m3.material.io/develop/android/jetpack-compose · https://m3.material.io/develop/android/mdc-android · https://m3.material.io/develop/flutter · https://m3.material.io/develop/web · https://m3.material.io/styles/motion/overview/how-it-works · https://m3.material.io/styles/shape/overview-principles

## Jetpack Compose

- Use Compose for all new Android UI. Setup, versions and code: [compose/setup-theme.md](compose/setup-theme.md), [compose/components.md](compose/components.md).
- Material Android is "Compose-first" (announced 2026-05-19). Stable Expressive components shipped in `material3` 1.5.0.
- Wear OS and Android XR have their own Material guidance and libraries; this skill covers phone, tablet and desktop-size Android.

Sources: https://m3.material.io/develop/android/jetpack-compose · https://developer.android.com/jetpack/androidx/releases/compose-material3

## Android Views (MDC-Android)

- Do not start new features on Views. MDC-Android gets critical fixes only, and Material 1.14 is the last stable release. Migrate screens to Compose to get new Material features.
- If you must stay on Views:
  - Themes: replace `Theme.MaterialComponents.*` with `Theme.Material3.*` and `Widget.MaterialComponents.*` with `Widget.Material3.*`, or drop in the XML that Material Theme Builder exports.
  - Missing on Views: FAB menu, vertical menus, expressive chips and search, scroll time picker, shape morph. Build these screens in Compose.
  - Motion: components do not use springs. Use the spring tokens (damping and stiffness, [tokens/sys-tokens.md](tokens/sys-tokens.md)) for your own animations.
  - From MDC 1.12 the minimum SDK is API 19. On API 34+ dynamic color roles map directly to `@android:color/system_*` resources.
- Mixed apps: keep one source of truth for the theme. Map XML attributes to Compose roles with the table in [compose/migration-audit.md](compose/migration-audit.md#m2-to-m3).

Sources: https://m3.material.io/develop/android/mdc-android · https://m3.material.io/blog/android-stable-release-1-12-0 · https://m3.material.io/blog/migrating-material-3 · https://developer.android.com/develop/ui/compose/designsystems/migrate-xml-theme-to-compose

## Flutter

- Flutter supports the original M3 components. "M3 Expressive is not available on Flutter."
- The develop page tells you to set `ThemeData.useMaterial3` to `true` for M3 components, typography, color and elevation.
- For an Expressive look on Flutter you must build it yourself from the specs and tokens: [tokens/](tokens/), [styles/motion.md](styles/motion.md). Say so to the user; do not claim library support.
- Flutter has no springs in Material components (motion physics: unavailable). Use the curve approximations below.

Sources: https://m3.material.io/develop/flutter · https://m3.material.io/styles/motion/overview/how-it-works

## Web

- Material Web Components (MWC, "Material Web 2.0", npm `@material/web`) are in maintenance mode: "No updates are currently being made to this library. Material 3 Expressive is not implemented on Web."
- Angular Material implements Material 3 separately; its implementation may differ from MWC and from these guidelines.
- No M3E web components exist. For an Expressive web UI, build components from the specs, and expose tokens as CSS custom properties: `md.sys.<group>.<name>` → `--md-sys-<group>-<name>` (for example `--md-sys-color-primary-container`, `--md-sys-shape-corner-large`). Token values: [tokens/sys-tokens.md](tokens/sys-tokens.md).
- Motion: use springs when the runtime supports them. Otherwise use the curve and duration that mimic each spring token, for animations without interruptions or gestures (for example expressive fast spatial: `cubic-bezier(0.42, 1.67, 0.21, 0.90)` over 350ms). Full table: [styles/motion.md](styles/motion.md).
- Shape morph and the shape library are not available on web. Static SVG versions of abstract shapes are your own assets.

Sources: https://m3.material.io/develop/web · https://m3.material.io/styles/motion/overview/specs · https://m3.material.io/foundations/glossary

## Compose Multiplatform and desktop

- The sources cover the AndroidX `material3` artifacts only. In BOM 2026.12.00, `material3-android` is 1.5.0 but `material3-desktop` is 1.3.2, which has none of the Expressive APIs.
- On a multiplatform project, check which `material3` version each target resolves before you use Expressive APIs ([compose/api-status.md](compose/api-status.md#what-14x-lacks)).

Sources: https://developer.android.com/jetpack/androidx/releases/compose-material3
