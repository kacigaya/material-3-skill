# Official sources

Entry points to the official documentation behind this skill. Load it when you need to cite or re-check a fact. Every reference file also ends each section with the exact pages it used. All links below appear on m3.material.io or developer.android.com.

Contents: m3.material.io · Jetpack Compose · Tools and libraries · How this skill was verified

## m3.material.io

| Area | Start here |
|---|---|
| Home, what's new | https://m3.material.io/ · https://m3.material.io/get-started · https://m3.material.io/blog · https://m3.material.io/blog/2026-wrapped |
| M3 Expressive | https://m3.material.io/blog/building-with-m3-expressive · https://m3.material.io/foundations/usability/applying-m-3-expressive · https://m3.material.io/blog/m3-expressive-motion-theming |
| Foundations | https://m3.material.io/foundations · https://m3.material.io/foundations/overview/principles · https://m3.material.io/foundations/designing/overview · https://m3.material.io/foundations/interaction/states/overview · https://m3.material.io/foundations/design-tokens/overview · https://m3.material.io/foundations/content-design/overview |
| Layout | https://m3.material.io/foundations/layout/layout-overview/overview · https://m3.material.io/foundations/layout/breakpoints/overview · https://m3.material.io/foundations/layout/scaffold/overview · https://m3.material.io/foundations/layout/canonical-examples/overview |
| Form factors | https://m3.material.io/foundations/desktop/overview · https://m3.material.io/foundations/watches/overview · https://m3.material.io/foundations/xr/design/overview |
| Styles | https://m3.material.io/styles · https://m3.material.io/styles/color/system/overview · https://m3.material.io/styles/typography/overview · https://m3.material.io/styles/shape/overview-principles · https://m3.material.io/styles/motion/overview/how-it-works · https://m3.material.io/styles/elevation/overview · https://m3.material.io/styles/icons/overview · https://m3.material.io/styles/spacing/overview |
| Components | https://m3.material.io/components · each component has `/overview`, `/specs`, `/guidelines`, `/accessibility`, e.g. https://m3.material.io/components/button-groups/specs |
| Platforms | https://m3.material.io/develop · https://m3.material.io/develop/android/jetpack-compose · https://m3.material.io/develop/android/mdc-android · https://m3.material.io/develop/flutter · https://m3.material.io/develop/web |

## Jetpack Compose

| Topic | Link |
|---|---|
| Material 3 in Compose | https://developer.android.com/develop/ui/compose/designsystems/material3 |
| M2 to M3 migration | https://developer.android.com/develop/ui/compose/designsystems/material2-material3 |
| Custom design systems | https://developer.android.com/develop/ui/compose/designsystems/custom |
| Components | https://developer.android.com/develop/ui/compose/components |
| Adaptive layouts | https://developer.android.com/develop/ui/compose/layouts/adaptive · https://developer.android.com/develop/ui/compose/layouts/adaptive/build-adaptive-navigation · https://developer.android.com/develop/ui/compose/layouts/adaptive/list-detail |
| Release notes | https://developer.android.com/jetpack/androidx/releases/compose-material3 · https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive |
| API reference | https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary |
| Artifacts (sources jars) | https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/ |

## Tools and libraries

| Tool | Link |
|---|---|
| Material Theme Builder (web) | https://material-foundation.github.io/material-theme-builder/ |
| Material Theme Builder (Figma plugin) | https://www.figma.com/community/plugin/1034969338659738588/material-theme-builder |
| Material 3 Design Kit (Figma) | https://www.figma.com/community/file/1035203688168086460 |
| material-color-utilities (HCT, schemes, dynamic color) | https://github.com/material-foundation/material-color-utilities |
| Material Symbols | https://fonts.google.com/icons |
| MDC-Android docs | https://github.com/material-components/material-components-android/tree/master/docs/components |

## How this skill was verified

- m3.material.io: every page in the site's sitemap plus pages found by following links (about 290 pages), rendered and read on 2026-12-10. Text field pages re-read on 2026-12-22. Pages the site changed later (search, breakpoints, grids and spacing) re-read on 2026-12-27.
- developer.android.com: Compose Material 3, adaptive and release-note pages (about 80 pages), same date.
- Compose APIs, opt-ins, deprecations and all token values: `material3-android-1.5.0-sources.jar`, adaptive 1.3.0 and navigation-suite 1.5.0 sources from Google Maven.
- Every `<!-- snippet -->` Kotlin block compiles against material3 1.5.0 with no deprecation warnings (`tests/compose/` in https://github.com/kacigaya/material-3-skill).
- Values that only appear in images or collapsed token menus on m3.material.io come from the Compose token tables; conflicts are noted inline as "(page says X)".
