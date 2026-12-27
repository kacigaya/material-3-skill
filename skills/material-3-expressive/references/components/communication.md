# Communication components

Design specs for badges, snackbars, tooltips, loading indicators and progress indicators; load it to pick, size, color or place a status/feedback element. Compose code lives in [../compose/components.md](../compose/components.md).

Contents: Choosing loading vs progress · Badge · Snackbar · Tooltips · Loading indicator · Progress indicators

## Choosing loading vs progress

| Expected wait | Use |
|---|---|
| Instant (< 200ms) | No indicator. Show the content. |
| Short (200ms-5s), length unknown or not worth showing | Loading indicator (M3E) |
| Long (> 5s), or progress is measurable | Progress indicator (determinate when possible) |

- Use the loading indicator in place of most indeterminate circular progress indicators.
- Don't turn a loading indicator into a progress indicator. If a process goes from unknown to known length, use an indeterminate progress indicator and switch it to determinate.
- If the wait is very long, let people navigate away while the process finishes.
- Use one indicator for a group of items loading together.

Sources: https://m3.material.io/components/progress-indicators/guidelines · https://m3.material.io/components/loading-indicator/guidelines

## Badge

Status: M3 baseline; the badge pages list no M3E change · Compose: `Badge` (+ `BadgedBox`, `BadgeDefaults`) · Tokens: ../tokens/component-tokens-communication.md#badge

**Use / avoid**
- Use to show a notification, count or status on a navigation destination or icon (navigation bar, navigation rail, app bars, tabs).
- Small badge: unread notification, no text, use where space is tight (app bars).
- Large badge: count or status label, 1-4 characters including `+` (for example `999+`).
- Avoid a large badge where it could overlap a trailing element; use a small badge or move it to the trailing edge.

**Variants & configurations**

| Variant | M3 | M3E |
|---|---|---|
| Small (dot, no text); large (1-4 characters) | Available | Available |

**Anatomy:** 1 small badge · 2 large badge container · 3 large badge label.

**Measurements**

| Part | Value |
|---|---|
| Small badge size | 6dp (`Size`), corner full (page: 3dp radius) |
| Large badge height / min width | 16dp (`LargeSize`), corner full (page: 8dp radius) |
| Large badge at max characters | 16 x 34dp |
| Large badge label padding | 4dp each side of the text |
| Small badge offset (icon top-trailing corner -> badge bottom-leading corner) | 6 x 6dp |
| Large badge offset (same reference) | 14 x 12dp (H x W) |
| Label type | `type.labelSmall` |

- Anchor inside the icon bounding box at the upper trailing edge. As the count grows, width grows; the anchor stays.

**Color:** container `error`; large label `onError`. Keep the default mapping. If you must use custom roles, keep 3:1 contrast.

**States & behavior**
- Hide the badge after its destination is selected. Mirror its position in RTL. Truncate labels; never let it clip or collide.

**Guidelines**
- Do: use a large badge where collisions are not an issue (navigation rail); at the trailing edge when text follows the icon.
- Don't: move the badge arbitrarily, place it over the icon, or change its colors.

**Accessibility**
- The badge label is announced after the destination label.
- Numeric badge: announce the number. Non-count badge: announce "New notification".
- Keep 3:1 contrast.

Sources: https://m3.material.io/components/badges/overview · https://m3.material.io/components/badges/specs · https://m3.material.io/components/badges/guidelines · https://m3.material.io/components/badges/accessibility

## Snackbar

Status: M3 baseline; the snackbar pages list no M3E change · Compose: `Snackbar` (+ `SnackbarHost`, `SnackbarHostState`, `SnackbarDuration`) · Tokens: ../tokens/component-tokens-communication.md#snackbar

**Use / avoid**
- Use for short, low-priority updates about a process the app did or will do. Action is optional.
- Use a dialog instead when the message needs a required action or high priority.
- Don't make a snackbar action the only path to a core task.

**Variants & configurations**

| Configuration | M3 | M3E |
|---|---|---|
| One or two lines, with or without action (long action on its own line); optional close icon | Available | Available |

**Anatomy:** 1 container · 2 supporting text · 3 action (optional, text button) · 4 close icon button (optional).

**Measurements**

| Part | Value |
|---|---|
| Height, one line | 48dp (`SingleLineContainerHeight`) |
| Height, two lines | 68dp (`TwoLinesContainerHeight`) (guidelines page says 48dp to 64dp on compact) |
| Shape | `shape.CornerExtraSmall` (4dp) |
| Elevation | Level3 (6dp) |
| Icon size | 24dp |
| Text | `type.bodyMedium`; action `type.labelLarge` |

- Compact: fixed distance from side and bottom edges; up to two lines. Medium/expanded: grow horizontally; 40-60 characters per line; aim for one line.

**Color**

| Part | Role |
|---|---|
| Container | `inverseSurface` (opaque; slight transparency only if text stays legible) |
| Supporting text | `inverseOnSurface` |
| Action label (all states) | `inversePrimary` |
| Close icon (all states) | `inverseOnSurface` |

**States & behavior**
- States: enabled, hovered, focused, pressed.
- Without action: auto-dismiss after 4-10 seconds (platform dependent). Compose: `SnackbarDuration.Short` 4s, `Long` 10s, `Indefinite`; `showSnackbar` defaults to `Indefinite` when an action label is set.
- With action: stay until the person acts or dismisses.
- Show one at a time. A newer snackbar can replace an outdated one immediately.
- Place at the bottom, in front of content, above FABs and docked toolbars. Don't animate the FAB with the snackbar.
- Full-width only when the UI has no persistent navigation (app bar, navigation bar). A full-width snackbar can push the FAB up.

**Guidelines**
- Do: keep text to one line when possible; offer "Undo".
- Do: use a text button for the action; give it a different color from the label.
- Don't: add icons (use a dialog), inline links, styled text, filled or elevated buttons.
- Don't: stack snackbars, show them side by side, or place them flush to one edge; don't cover navigation, a FAB or focused elements.
- Don't: add a dismiss action only for closing (caution); a snackbar goes away by itself.
- Web: avoid auto-dismiss unless the same feedback also appears inline ("Save" -> "Saved").

**Accessibility**
- Announce with a polite live region. Don't move or trap focus.
- Actionable snackbars must not auto-dismiss.
- Keyboard: Tab moves between interactive elements; Esc dismisses when focused. Web: add a documented shortcut that moves focus to a snackbar with actions (for example Alt+G).
- After dismissal, return focus to the trigger or the next logical element. At app launch, announce after the page title.

Sources: https://m3.material.io/components/snackbar/specs · https://m3.material.io/components/snackbar/guidelines · https://m3.material.io/components/snackbar/accessibility · https://developer.android.com/develop/ui/compose/components/snackbar

## Tooltips

Status: M3 baseline; the tooltip pages list no M3E change · Compose: `TooltipBox` (+ `PlainTooltip`, `RichTooltip`, `rememberTooltipState`, `TooltipDefaults`; all `@ExperimentalMaterial3Api`) · Tokens: ../tokens/component-tokens-communication.md#plaintooltip, #richtooltip

**Use / avoid**
- Plain: a short label for an icon-only button or field. Skip it if the element already has a visible label.
- Rich: extra context or actions about an element or a new feature (definitions, explanations).
- Don't hide critical information in a tooltip; use a dialog.

**Variants & configurations**

| Variant | M3 | M3E |
|---|---|---|
| Plain; rich (optional subhead, text, 0-2 text buttons); rich persistent (opens on click/tap, stays until other interaction) | Available | Available |

**Anatomy:** plain: 1 container · 2 supporting text. Rich: 1 subhead (optional) · 2 container · 3 supporting text · 4 text buttons (optional).

**Measurements**

| Part | Plain | Rich |
|---|---|---|
| Shape | `shape.CornerExtraSmall` (4dp) | `shape.CornerMedium` (12dp) |
| Height | 24dp min | content |
| Padding | 8dp | top 12dp, bottom 8dp, sides 16dp |
| Max width (Compose default) | 200dp | 320dp |
| Elevation | none | Level2 (3dp) |
| Type | `type.bodySmall` | subhead `type.titleSmall`, text `type.bodyMedium`, action `type.labelLarge` |
| Distance to anchor | 4dp with a visual boundary (button); 8dp without (text baseline) | repositions in 8dp steps to stay on screen |

**Color**

| Part | Plain | Rich |
|---|---|---|
| Container | `inverseSurface` | `surfaceContainer` |
| Subhead | - | `onSurfaceVariant` |
| Supporting text | `inverseOnSurface` | `onSurfaceVariant` |
| Action label (all states) | - | `primary` |

**States & behavior**
- Show on hover (desktop), long press (mobile) or focus. Rich tooltips can also open when the element is selected.
- Transient tooltips hide 1.5s after leaving the target (Compose `BasicTooltipDefaults.TooltipDuration` = 1500ms).
- Persistent rich tooltips open only on click/tap (or on page load to explain a new feature) and stay until the person interacts elsewhere.
- One tooltip at a time; a new one closes the old one.
- Placement: plain sits above the anchor (below it when the anchor is in a top app bar). Rich defaults to bottom-right of the anchor. Never cover the anchor.

**Guidelines**
- Do: keep the subhead to one line; include one when the rich tooltip opens automatically. Keep buttons brief; at most two.
- Don't: wrap plain tooltip text to several lines (caution).
- Don't: stack text buttons (caution).
- Don't: use a persistent rich tooltip on icon buttons.

**Accessibility**
- Container role: Tooltip (or similar). Label inner elements per their own rules.
- Rich tooltip focus moves top to bottom; never trap focus.
- Keyboard: Tab focuses a button inside; Space/Enter activates.
- Keep transient tooltips on screen long enough to read.

Sources: https://m3.material.io/components/tooltips/specs · https://m3.material.io/components/tooltips/guidelines · https://m3.material.io/components/tooltips/accessibility

## Loading indicator

Status: M3E new · Compose: `LoadingIndicator` (+ `ContainedLoadingIndicator`, `LoadingIndicatorDefaults`, `PullToRefreshDefaults.LoadingIndicator`; all `@ExperimentalMaterial3ExpressiveApi`) · Tokens: ../tokens/component-tokens-communication.md#loadingindicator

**Use / avoid**
- Use for short waits (200ms-5s) where progress isn't measurable or not worth showing, for background work, inside buttons (validating, checking for updates) and for pull-to-refresh.
- Always tie it to a real process; never decorative.
- Avoid for waits under 200ms and for processes that become determinate (see [Choosing loading vs progress](#choosing-loading-vs-progress)).

**Variants & configurations**

| Configuration | M3 | M3E |
|---|---|---|
| Default (uncontained) | -- | Available |
| Contained (circle container) | -- | Available |

- Compose also offers a progress-driven form: `LoadingIndicator(progress = { … })`.

**Anatomy**
1. Active indicator: looping morph through seven Material shapes (Compose indeterminate set: SoftBurst, Cookie9Sided, Pentagon, Pill, Sunny, Cookie4Sided, Oval).
2. Container (optional): circle for contrast over content.

**Measurements**

| Part | Value |
|---|---|
| Overall size | 48 x 48dp (`ContainerWidth`/`ContainerHeight`) |
| Shape (active indicator) area | 38dp (`ActiveSize`) |
| Container shape | `shape.CornerFull` |
| Size range | 24dp-240dp; keep the container-to-indicator ratio when scaling |

- The default size fits compact windows. Scale up with the empty space in larger windows; reserve very large sizes for large and extra-large windows.

**Color**

| Part | Default | Contained |
|---|---|---|
| Active indicator | `primary` | `onPrimaryContainer` |
| Container | none | `primaryContainer` |

- The indicator needs 3:1 against what is behind it; the container doesn't.

**States & behavior**
- Center it in the page or container that is loading; when loading more items, place it in the empty space where they will appear, not over content.
- Pull-to-refresh: the pull must pass a threshold; reversing past it cancels. Keep the indicator in view until new content shows or the person leaves. Pull-to-refresh with the loading indicator is Compose only.
- Show the container when the indicator sits over other content and always with pull-to-refresh. Omit it directly on a surface.

**Guidelines**
- Do: keep 3:1 contrast; inside a button, keep 3:1 against the button.
- Don't: scroll the indicator off-screen during pull-to-refresh.
- Don't: transition a loading indicator into a progress indicator.

**Accessibility**
- Role: progress bar. Label the purpose: "Loading news article", "Refreshing page".
- Pull-to-refresh needs a single-pointer alternative (refresh button in an app bar or menu).

Sources: https://m3.material.io/components/loading-indicator/specs · https://m3.material.io/components/loading-indicator/guidelines · https://m3.material.io/components/loading-indicator/accessibility · https://developer.android.com/develop/ui/compose/components/loading-indicator

## Progress indicators

Status: M3E updated (wavy shape, configurable thickness) · Compose: `LinearProgressIndicator`, `CircularProgressIndicator` (+ `LinearWavyProgressIndicator`, `CircularWavyProgressIndicator`, `ProgressIndicatorDefaults`, `WavyProgressIndicatorDefaults`; all stable) · Tokens: ../tokens/component-tokens-communication.md#progressindicator, #linearprogressindicator, #circularprogressindicator

**Use / avoid**
- Use for long (> 5s) or measurable processes: loading an app, submitting a form, saving, downloads.
- Linear: best along the edge of a container. Circular: best centered in an element.
- Use the same variant for the same process across the product.
- Don't use linear inside elements smaller than 40dp.

**Variants & configurations**

| Category | Configuration | M3 | M3E |
|---|---|---|---|
| Variant | Linear, circular | Available | Available |
| Behavior | Determinate (default), indeterminate | Available | Available |
| Track thickness | Fixed 4dp | Available | Available |
| Track thickness | Configurable | -- | Available |
| Shape | Flat (default) | Available | Available |
| Shape | Wavy (active indicator only) | -- | Available |

**Anatomy**
1. Active indicator: progress so far; a dot at low values; grows and shrinks when indeterminate.
2. Track.
3. Stop indicator: 4dp dot at the end of a linear determinate track. Not used for indeterminate or circular.

- Wave: amplitude = resting center to peak center; wavelength = peak to peak. Height = whole container.

**Measurements**

| Part | Linear | Circular |
|---|---|---|
| Track and active thickness (default) | 4dp | 4dp |
| Gap between active indicator and track | 4dp | 4dp |
| Stop indicator | 4dp, `shape.CornerFull`, trailing space 0dp | - |
| Size | spans the element width; inset 4dp from screen edge, min 4dp end padding | 40dp flat, 48dp wavy (`WaveSize`); allowed 24dp-240dp |
| Wavy container height | 10dp (`WaveHeight`) | - |
| Wave amplitude | 3dp | 1.6dp |
| Wavelength | 40dp determinate, 20dp indeterminate | 15dp |
| Shapes | track, active indicator: `shape.CornerFull` (round caps) | same |

- Thicker variants on the page are samples; adjust from the default for your case.
- Wavy linear indicators make the overall container taller. At very small sizes the wave isn't visible: use flat in small buttons.

**Color**

| Part | Role |
|---|---|
| Active indicator | `primary` |
| Track | `secondaryContainer` |
| Stop indicator | `primary` |
| Inside a button | active indicator = button label/icon color; remove the track |

**States & behavior**
- Determinate fills 0-100% and must be accurate. Indeterminate grows and shrinks along the track.
- Switch from indeterminate to determinate as soon as progress is known.
- Linear animates leading to trailing; mirror it in RTL. Circular starts at top, clockwise; don't mirror.
- Placement: page top = whole page loading; card edge = card loading; use the animating edge if the container changes shape. Circular: centered on the loading container or in the space where new items appear.

**Guidelines**
- Do: keep the stop indicator unless track contrast is at least 3:1 with its surroundings.
- Do: use wavy for longer, more expressive moments; keep flat for dense or utilitarian UI.
- Don't: add an indicator to every activity or every button in a list.
- Don't: use colors below 3:1 contrast.

**Accessibility**
- Role: progress bar. Label the process and the content: "Loading news article", "Refreshing page".
- Active indicator and stop indicator: 3:1 against background; the stop indicator is required when track contrast is below 3:1.

Sources: https://m3.material.io/components/progress-indicators/specs · https://m3.material.io/components/progress-indicators/guidelines · https://m3.material.io/components/progress-indicators/accessibility
