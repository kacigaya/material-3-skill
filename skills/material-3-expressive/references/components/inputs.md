# Input components

Design specs for chips, checkboxes, radio buttons, switches, sliders, text fields, date pickers, time pickers and scroll fields; load it to choose, size, color or arrange a control that takes input. Compose code lives in [../compose/components.md](../compose/components.md).

Contents: Chips · Checkbox · Radio button · Switch · Sliders · Text fields · Date pickers · Time pickers · Scroll fields

## Chips

Status: M3E updated: filter and input chips restyled; assist and suggestion chips "Not recommended in M3E -> use XS button" · Compose: `FilterChip`, `ElevatedFilterChip`, `InputChip` (M3E overloads take `shapes: ChipShapes`, default `tonalFilterChipColors()`/`tonalInputChipColors()`), `AssistChip`, `ElevatedAssistChip`, `SuggestionChip`, `ElevatedSuggestionChip` (+ `*ChipDefaults`; all stable) · Tokens: ../tokens/component-tokens-inputs.md#chips, #filterchip, #inputchip, #assistchip, #suggestionchip

**Use / avoid**
- Use chips for secondary choices (refine, filter, enter tokens); use buttons for primary actions.
- Filter chip: narrow content with category nouns. Input chip: person-entered content (contacts, tags). Assist: action (M3E: XS button). Suggestion: product-generated suggestion (M3E: XS button).
- Don't use a filter chip set with only one option. Don't use negative labels ("Exclude images").
- M3E styling is called "vibrant" in Compose naming (page note); in code it appears as the `shapes` overloads and `tonal*Colors()`.

**Variants & configurations**

| Variant / config | M3 | M3E |
|---|---|---|
| Filter chip (outlined, elevated) | Available | Available (new shape and color) |
| Input chip (default, avatar) | Available | Available (new shape and color) |
| Assist chip (outlined, elevated) | Available | Not recommended; use XS button |
| Suggestion chip (outlined, elevated) | Available | Not recommended; use XS button |

- Avatar input chips ("people chips") are fully rounded, selected and unselected.
- Filter chips can be single-select (selecting one clears the others) or multi-select. Keep one behavior for all chip sets on a page.

**Anatomy:** filter/input: 1 container · 2 label · 3 trailing icon · 4 leading icon or avatar. Assist/suggestion: 1 container · 2 label · 3 leading icon.

**Measurements**

| Part | Baseline | M3E (filter, input) |
|---|---|---|
| Height | 32dp | 32dp |
| Shape | 8dp (`shape.CornerSmall`) | unselected 12dp (`shape.CornerMedium`); selected full (`shape.CornerFull`); pressed 8dp |
| Padding between elements | 8dp | 4dp |
| Side padding with icon | 8dp | 4dp (input avatar side 4dp) |
| Side padding without icon (assist, suggestion) | 16dp | - |
| Leading/trailing icon | 18dp | 18dp |
| Avatar | 24dp, `shape.CornerFull` | same |
| Gap between chips | 8dp | 8dp |
| Outline | 1dp; none when selected | same |
| Label | `type.labelLarge`, 20 characters or fewer | same |

- Every action target is at least 48 x 48dp; a two-action chip is at least 88dp wide.

**Color**

| Part | Baseline | M3E |
|---|---|---|
| Unselected container | transparent with `outlineVariant` outline; elevated `surfaceContainerLow` | same |
| Unselected label | `onSurfaceVariant` (assist: `onSurface`) | `onSurfaceVariant` |
| Unselected leading icon | `primary` | `onSurfaceVariant` |
| Selected container | `secondaryContainer` | `secondaryContainer` |
| Selected label and icons | `onSecondaryContainer` | `onSecondaryContainer` |
| Disabled | content `onSurface` at 0.38; selected container `onSurface` at 0.12 | same |
| Focus indicator | `secondary` | `secondary` |

**States & behavior**
- States: enabled, disabled, hovered, focused, pressed, dragged (elevation 8dp while dragged). Use ripple, not elevation, for press.
- Filter chip: tap selects; optional trailing icon opens a menu or removes. On compact windows the whole chip must open the menu.
- Input chip: trailing remove icon required; selected chip is editable; chips can move between fields and reorder. Backspace before a chip selects it; a second Backspace deletes it.
- Sets scroll horizontally or wrap to new rows; labels truncate if needed. Trailing icon mirrors in RTL.

**Guidelines**
- Do: use an optional leading checkmark on selected filter chips.
- Do: use elevated chips only over images or busy backgrounds; outlined on plain surfaces.
- Do: place many filter chips under a search field or in a side sheet.
- Don't: mix single- and multi-select chip sets on one page.

**Accessibility**
- Label = chip text; label extra actions (Remove) separately. Role: button; single-select chips: radio button.
- Keyboard: Tab to chip or set; arrows move between chips; Space/Enter toggle; Backspace/Delete remove an input chip.
- Label text needs 3:1 against the background. Signal interactivity with a group label ("Filter results"), a leading icon, or the `outline` role (not `outlineVariant`) for 3:1 strokes.
- Offer a "Show all" reflow or a menu so all chips are reachable without scrolling. Don't apply density by default.

Sources: https://m3.material.io/components/chips/overview · https://m3.material.io/components/chips/specs · https://m3.material.io/components/chips/guidelines · https://m3.material.io/components/chips/accessibility

## Checkbox

Status: M3 baseline; the checkbox pages list no M3E change · Compose: `Checkbox`, `TriStateCheckbox` (+ `CheckboxDefaults`) · Tokens: ../tokens/component-tokens-inputs.md#checkbox

**Use / avoid**
- Use to select one or more related options from a list, for parent/child selection, or to turn an item on/off on desktop.
- Use radio buttons for one choice; switches for standalone settings. Don't use switches for a list of options.

**Variants & configurations**

| Configuration | M3 | M3E |
|---|---|---|
| Unselected, selected, indeterminate; each with an error state | Available | Available |

**Anatomy:** 1 container · 2 icon (check or dash). Adjacent label uses `onSurface` in every state.

**Measurements**

| Part | Value |
|---|---|
| Container | 18dp, 2dp corners |
| Outline (unselected) | 2dp |
| Icon | 18dp, centered |
| State layer | 40dp, `shape.CornerFull` |
| Target | 48dp |

**Color**

| Part | Unselected | Selected / indeterminate | Error |
|---|---|---|---|
| Container | outline `onSurfaceVariant` (hover/focus/press `onSurface`) | `primary` | outline / container `error` |
| Icon | - | `onPrimary` | `onError` |
| Disabled | outline `onSurface` at 0.38 | container `onSurface` at 0.38, icon `surface` | - |
| Focus indicator | `secondary` | `secondary` | `secondary` |

- Compose `Checkbox` has no error parameter; apply the error roles through `CheckboxDefaults.colors(...)`.

**States & behavior**
- States: enabled, disabled, hovered, focused, pressed.
- Parent rules: parent checked = all children checked; some children checked = parent indeterminate; checking an indeterminate parent checks all children.
- On/off checkboxes take effect immediately.
- On expanded windows, group related checkboxes in a contained region such as a side sheet.

**Guidelines**
- Do: offer a parent checkbox for long lists.
- Don't: apply density by default; keep 48 x 48 targets.

**Accessibility**
- The label and the box both toggle. Accessibility label = visible label; screen readers read label, then role.

Sources: https://m3.material.io/components/checkbox/overview · https://m3.material.io/components/checkbox/specs · https://m3.material.io/components/checkbox/guidelines · https://m3.material.io/components/checkbox/accessibility

## Radio button

Status: M3 baseline; the radio pages list no M3E change · Compose: `RadioButton` (+ `RadioButtonDefaults`; group with `Modifier.selectableGroup()`) · Tokens: ../tokens/component-tokens-inputs.md#radiobutton

**Use / avoid**
- Use for one choice from a list of five or fewer options. Consider a menu when space is tight.
- Don't nest radio buttons or use them for multi-select.

**Variants & configurations**

| Configuration | M3 | M3E |
|---|---|---|
| Selected, unselected | Available | Available |

**Anatomy:** selected icon · unselected icon · adjacent label (required for each option, `onSurface`).

**Measurements:** icon 20dp · state layer 40dp · target 48dp.

**Color**

| Part | Role |
|---|---|
| Selected icon (all states) | `primary` |
| Unselected icon | `onSurfaceVariant` (hover/focus/press `onSurface`) |
| Disabled | `onSurface` at 0.38 |

**States & behavior**
- States: enabled, hovered, focused, pressed, disabled.
- Selecting one deselects the others; once selected, the group can't be cleared. Offer "None" or "Clear selection" if opt-out is needed.
- Pre-select one option. Apply immediately unless inside a dialog or form that saves.

**Guidelines**
- Do: list vertically.
- Don't: use horizontal radio lists (caution).

**Accessibility**
- Group role: radio group, labeled with the group title.
- Keyboard: Tab enters on the selected (or first) option; Shift+Tab enters on the selected (or last); arrows move and select, wrapping; Space selects.

Sources: https://m3.material.io/components/radio-button/overview · https://m3.material.io/components/radio-button/specs · https://m3.material.io/components/radio-button/guidelines · https://m3.material.io/components/radio-button/accessibility

## Switch

Status: M3 baseline; the switch pages list no M3E change · Compose: `Switch` (+ `SwitchDefaults`; `thumbContent` for the handle icon) · Tokens: ../tokens/component-tokens-inputs.md#switch

**Use / avoid**
- Use to turn a standalone option or setting on or off immediately.
- Don't use for opposing options (list vs map view): use a connected button group. Don't replace a button, and don't use for options that need saving (use checkboxes).

**Variants & configurations**

| Configuration | M3 | M3E |
|---|---|---|
| No icon; icon on selected handle; icons on both handles | Available | Available |

**Anatomy:** 1 track · 2 handle · 3 icon (optional).

**Measurements**

| Part | Value |
|---|---|
| Track | 52 x 32dp, `shape.CornerFull`, outline 2dp (unselected) |
| Handle unselected / with icon / selected / pressed | 16 / 24 / 24 / 28dp |
| Icon | 16dp |
| State layer | 40dp, `shape.CornerFull` |
| Target | 48dp |

**Color**

| Part | Unselected | Selected |
|---|---|---|
| Track | `surfaceContainerHighest`, outline `outline` | `primary` |
| Handle | `outline` (hover/focus/press `onSurfaceVariant`) | `onPrimary` (hover/focus/press `primaryContainer`) |
| Icon | `surfaceContainerHighest` | `onPrimaryContainer` |
| Disabled | track `surfaceContainerHighest` at 0.12, handle `onSurface` at 0.38 | track `onSurface` at 0.12, handle `surface` |

**States & behavior**
- States: enabled, hovered, focused, pressed, disabled. The handle grows when pressed or dragged; the on state uses the larger handle.
- Takes effect immediately.

**Guidelines**
- Do: pair with an inline label that says what the switch turns on.
- Do: use clear on/off icons (check, X). Don't use ambiguous icons (moon, edit) or text inside the switch.

**Accessibility**
- Tab focuses the handle; Space/Enter toggle.
- Label = adjacent text; make it more specific if the visible text is ambiguous ("Photo album access").

Sources: https://m3.material.io/components/switch/specs · https://m3.material.io/components/switch/guidelines · https://m3.material.io/components/switch/accessibility · https://developer.android.com/develop/ui/compose/components/switch

## Sliders

Status: M3E updated (May 2025): sizes, vertical orientation, inset icon; "continuous" renamed standard, "discrete" became stops · Compose: `Slider`, `RangeSlider`, `VerticalSlider` (+ `SliderState`, `RangeSliderState`, `SliderDefaults.Thumb`/`Track`/`CenteredTrack`; one `Thumb(interactionSource, sliderState, …)` overload is `@ExperimentalMaterial3ExpressiveApi`; value label via `Label` `@ExperimentalMaterial3Api`) · Tokens: ../tokens/component-tokens-inputs.md#slider

**Use / avoid**
- Use to pick a value from a range with immediate effect (volume, brightness, filter intensity).
- Standard: starts at zero. Centered: zero or default in the middle. Range: min and max.
- Don't use a range slider vertically. Reserve XL for hero moments where the slider is the main element.

**Variants & configurations**

| Category | Configuration | M3 | M3E |
|---|---|---|---|
| Variant | Standard | Available as "continuous" | Available |
| Variant | Centered | Available (web only) | Available |
| Variant | Range | Available | Available |
| Stops | No (default), yes | Available as "discrete" | Available |
| Value indicator | No (default), yes | Available | Available |
| Orientation | Horizontal | Available | Available |
| Orientation | Vertical | -- | Available |
| Inset icon | Yes (standard slider only) | -- | Available |
| Size | XS (default) | Available | Available |
| Size | S, M, L, XL | -- | MDC-Android presets; other platforms via size tokens only |

**Anatomy:** 1 value indicator (optional) · 2 stop indicators (optional) · 3 active track · 4 handle · 5 inactive track · 6 inset icon (optional).

**Measurements**

| Size | Track height | Track corner | Handle height | Inset icon |
|---|---|---|---|---|
| XS | 16dp | 8dp | 44dp | - |
| S | 24dp | 8dp | 44dp | - |
| M | 40dp | 12dp | 52dp | 24dp |
| L | 56dp | 16dp | 68dp | 24dp |
| XL | 96dp | 28dp | 108dp | 32dp |

- Handle width 4dp (2dp while pressed or focused); 6dp gap between handle and track.
- Stop indicator 4dp, `shape.CornerFull`, 6dp from the track end.
- Value indicator 48 x 44dp, 12dp above the handle; label `type.labelLarge`.
- Active and inactive tracks are always the same thickness. Compose ships XS only; other sizes come from swapping size tokens.

**Color**

| Part | Role |
|---|---|
| Active track, handle | `primary` |
| Inactive track | `secondaryContainer` |
| Stop indicator | on inactive track `primary`; on active track `secondaryContainer` (Compose `SliderDefaults.colors()`; token `StopIndicatorColor` = `secondaryContainer`) |
| Value indicator | container `inverseSurface`, text `inverseOnSurface` |
| Disabled | active track and handle `onSurface` at 0.38; inactive track `onSurface` at 0.12 |

**States & behavior**
- States: enabled, disabled, hovered, focused, pressed. Pressing narrows the handle and shows the value.
- Drag moves the handle smoothly; with stops it snaps to the nearest stop. Tapping the track jumps to that point (or nearest stop).
- Range sliders show one value at a time.
- Inset icon moves to the inactive track when the active track is too short; swap it at zero (volume -> mute).
- If the value shows in a separate text field, keep both in sync and let Tab reach the field right after the slider.

**Guidelines**
- Do: show the full range; keep the end of the inactive track visible with a stop or icons (3:1).
- Don't: use inset icons below 40dp track height (XS, S) or on centered/range sliders.
- Don't: add so many stops that the track looks crowded.

**Accessibility**
- Role: slider; label = adjacent text. Icon buttons beside it have the button role.
- Keyboard: Tab to handle; arrows change by one value/stop; Space+arrows by a larger interval; Home/End jump to min/max.

Sources: https://m3.material.io/components/sliders/overview · https://m3.material.io/components/sliders/specs · https://m3.material.io/components/sliders/guidelines · https://m3.material.io/components/sliders/accessibility

## Text fields

Status: M3E updated (June 2026: filled and outlined restyled; rounded corners, no active indicator, label inside on both); baseline styles still available, expressive recommended for new designs · Compose: `TextField`, `OutlinedTextField` + `roundedShape`, `tonalColors()` and `TextFieldLabelPosition.Inside()` (also `SecureTextField`, `OutlinedSecureTextField`; autocomplete: `ExposedDropdownMenuBox` + `ExposedDropdownMenu`) · Tokens: ../tokens/component-tokens-inputs.md#filledtextfield, #outlinedtextfield, #filledautocomplete, #outlinedautocomplete (baseline sets; M3E values are not in the table)

**Use / avoid**
- Use for text entry in forms and dialogs (contact, payment).
- Filled is the default. Use outlined only when the filled container is too close to the background. Don't mix them on one page.
- Single-line fields don't suit long answers: use multi-line or a fixed-height text area.

**Variants & configurations**

| Configuration | M3 | M3E |
|---|---|---|
| Filled, outlined | Available | Available (restyled) |
| Leading icon, trailing icon, both | Available | Available |
| Prefix, suffix | Available | Available |
| Supporting text, character counter, error text | Available | Available |
| Single-line, multi-line (grows), text area (fixed height; web) | Available | Available |
| Connected group (2-3 fields) | -- | Custom: not built into the component |

- Label: inside the field, moving to the top of the container when focused or filled. M3E outlined no longer cuts the label into the outline. Compose: `TextFieldLabelPosition.Inside` (filled default; set it for M3E outlined), `Cutout` (outlined default, baseline), `Above`.
- Autocomplete: a text field with a menu that filters or highlights matches (see [Menus](containment.md#menus)).

**Anatomy:** container (filled: fill; outlined: outline, no fill) · leading icon · label (empty / populated) · prefix · input text · suffix · caret · trailing icon · supporting text · counter. Baseline filled adds an active indicator line.

**Measurements**

| Part | M3E (both) | Baseline filled | Baseline outlined |
|---|---|---|---|
| Height, target | 56dp | 56dp | 56dp |
| Shape | 16dp (overview says "fully-round"; Compose `roundedShape` is `shape.CornerMedium`, 12dp) | `shape.CornerExtraSmallTop` (4dp top) | `shape.CornerExtraSmall` (4dp) |
| Indicator / outline | filled: none; outlined: 1dp (Compose: 2dp focused) | 1dp; 2dp focused | 1dp; 2dp focused |
| Side padding | 16dp, with or without icons | 16dp; 12dp with icons | same |
| Top/bottom padding | 8dp | 8dp | - |
| Icon to text | 16dp | 16dp | 16dp |
| Icons | 24dp | 24dp (autocomplete leading icon 20dp) | 24dp |
| Populated label padding in outline gap | - | - | 4dp each side |
| Supporting text / counter | 2dp top, 12dp high, 16dp inset, 16dp between them (Compose: 4dp top, 16dp high) | 4dp top, 16dp high; 16dp between them | same |
| Type | same as baseline in Compose | input and label `type.bodyLarge`; supporting `type.bodySmall` | same |
| Autocomplete menu | - | `surfaceContainer`, `shape.CornerExtraSmall`, Level2 (3dp) | same |

| M3E layout | Space between fields | Corners |
|---|---|---|
| Standard | 20dp minimum (room for supporting or error text) | 16dp |
| Connected | 2dp | 16dp on the outer corners of the group, 4dp on inner corners |

**Color (M3E)**

Values are Compose `tonalColors()`; page differences are inline.

| Part | Enabled | Focused | Error | Disabled |
|---|---|---|---|---|
| Container (filled) | `surfaceContainer` | same | `errorContainer` | `surfaceContainer` at 0.38 |
| Container (outlined) | `onPrimary` (page says no fill) | same | `errorContainer` (page shows no fill) | `onPrimary` at 0.38 |
| Outline (outlined) | `outlineVariant` (page says `outline`) | same | `error` | `outlineVariant` |
| Label | `onSurfaceVariant` | same | `error` | `onSurfaceVariant` at 0.38 |
| Input text | `onSurface` | `onBackground` | `onBackground` | `onSurface` at 0.38 |
| Caret | `primary` | `primary` | `error` | - |
| Leading icon | `onSurfaceVariant` | same | same | `onSurfaceVariant` at 0.38 |
| Trailing icon | `onSurfaceVariant` | same | `error` | `onSurfaceVariant` at 0.38 |
| Supporting text | `onBackground` (page says `onSurfaceVariant`) | same | `error` | `onBackground` at 0.38 |
| Placeholder | `onSurfaceVariant` | same | same | `onSurfaceVariant` at 0.38 |
| Prefix, suffix | `onSurfaceVariant` | `onBackground` | `onSurfaceVariant` | `onSurfaceVariant` at 0.38 |

**Color (baseline)**

| Part | Enabled | Focused | Error | Disabled |
|---|---|---|---|---|
| Container (filled) | `surfaceContainerHighest` | same | same | `onSurface` at 0.04 |
| Indicator / outline | `onSurfaceVariant` (outlined: `outline`) | `primary` | `error` (hover `onErrorContainer`) | `onSurface` at 0.38 (outline 0.12) |
| Label | `onSurfaceVariant` | `primary` | `error` | `onSurface` at 0.38 |
| Input text | `onSurface` | `onSurface` | `onSurface` | `onSurface` at 0.38 |
| Caret | `primary` | `primary` | `error` | - |
| Leading icon | `onSurfaceVariant` | `onSurfaceVariant` | `onSurfaceVariant` | `onSurface` at 0.38 |
| Trailing icon | `onSurfaceVariant` | `onSurfaceVariant` | `error` | `onSurface` at 0.38 |
| Supporting text | `onSurfaceVariant` | `onSurfaceVariant` | `error` | `onSurface` at 0.38 |
| Placeholder, prefix, suffix | `onSurfaceVariant` | same | same | - |

**States & behavior**
- States (empty and populated): enabled, hovered (state layer over the container), focused, disabled, error. Mark read-only fields as read-only in supporting text.
- M3E focus shows through the caret, the raised label and the clear icon; the outline keeps its color and there is no indicator.
- Multi-line fields grow and push content down; single-line text scrolls horizontally.
- Errors replace supporting text until fixed; add an error icon as a second cue. Say how to fix the most likely error. Long errors may wrap if the spacing between fields adjusts.
- Counter shows used / limit when there is a limit.
- Clear icon shows only with input; a dropdown icon marks a nested menu. Icons swap sides in RTL.
- Compact: fields may span the full width. Medium and larger: bound them with flexible margins, columns or panes.
- Connected fields: an error sits below its own field and pushes the next one down; the group reconnects once it is fixed.

**Guidelines**
- Do: give every field a short, always-visible, single-line label aligned with the input.
- Do: identify required fields with a note for the whole form, "Required"/"Optional" supporting text, or an explained `*`. If most fields are required, mark the optional ones.
- Do: use a microphone icon for voice input and a clear icon to clear. Images in a field are 24dp high.
- Do: connect at most three closely related fields.
- Don't: connect fields whose error text can need a second line; use standard spacing.
- Don't: show error text in addition to supporting text; swap them.
- Don't: truncate labels or apply density by default.

**Accessibility**
- Label = field label. Expose supporting text as the helper description, then error text. Error messages use the alert role.
- Label interactive icons by function ("Show password"); label the error icon "Error"; label prefix/suffix (currency name); the counter label gives current and allowed characters; required labels include the asterisk.
- Label and input text need 4.5:1 against the container and background; icons need 3:1.
- If the outline must identify the field, use `outline` (3:1). `outlineVariant`, the Compose `tonalColors()` value, does not guarantee it: see [color](../styles/color.md).
- Tab lands on the leading icon button if there is one, then the field. Disabled fields are skipped.

Sources: https://m3.material.io/components/text-fields/overview · https://m3.material.io/components/text-fields/specs · https://m3.material.io/components/text-fields/guidelines · https://m3.material.io/components/text-fields/accessibility

## Date pickers

Status: M3 baseline; the date picker pages list no M3E change · Compose: `DatePicker` (`DisplayMode.Picker`/`Input`), `DateRangePicker`, `DatePickerDialog` (+ `rememberDatePickerState`, `rememberDateRangePickerState`, `SelectableDates`; all stable); docked: no dedicated composable · Tokens: ../tokens/component-tokens-inputs.md#datepickermodal, #dateinputmodal

**Use / avoid**
- Use to pick one date or a range, past, present or future.
- Docked: medium/expanded windows and dates near or far; text input plus a dropdown calendar.
- Modal: compact windows (full-screen recommended). Don't use it for distant dates like birth dates: use modal input or docked.
- If no calendar is needed, a text field with a format hint or modal input can be the default.

**Variants & configurations**

| Variant | Configurations | M3 | M3E |
|---|---|---|---|
| Docked (was desktop) | Text field + calendar menu; month and year menus | Available | Available |
| Modal (was mobile) | Single date, date range, year selection; full-screen on compact | Available | Available |
| Modal input (was mobile input) | Single date, date range | Available | Available |

**Anatomy**
- Docked: 1 outlined text field · 2 menu buttons (month, year) · 3 calendar menu.
- Modal: headline, supporting text, container, mode icon button (edit), prev/next month buttons, weekday labels, today, unselected date, selected date, year menu button, divider, text buttons. Range adds in-range indicator and month subheads.
- Modal input: headline, supporting text, container, icon button, date text field(s), divider, text buttons.

**Measurements (Compose tokens)**

| Part | Modal picker | Modal input |
|---|---|---|
| Container | 360 x 568dp, `shape.CornerExtraLarge` (28dp), Level3 (6dp) | 328 x 512dp, same shape and elevation |
| Header | 120dp (range: 128dp) | 120dp |
| Date cell / state layer | 40 x 40dp, `shape.CornerFull` | - |
| Today outline | 1dp | - |
| Year cell | 72 x 36dp, `shape.CornerFull` | - |
| Range indicator height | 40dp | - |
| Type | headline `type.headlineLarge` (range `type.titleLarge`); supporting `type.labelLarge`; dates and weekdays `type.bodyLarge`; month subhead `type.titleSmall` | headline `type.headlineLarge` |

- Pickers don't scale with the window; don't enlarge them responsively. Targets are at least 48 x 48dp.

**Color**

| Part | Role |
|---|---|
| Container | `surfaceContainerHigh` (modal input token: `surface`) |
| Headline, supporting text | `onSurfaceVariant` |
| Weekday labels, unselected date | `onSurface` |
| Today | text `primary`, 1dp `primary` outline |
| Selected date / year | `primary` container, `onPrimary` text |
| Unselected year | `onSurfaceVariant` |
| In-range band | `secondaryContainer`, text `onSecondaryContainer` |
| Divider | `outlineVariant` |
| Action buttons | `primary` |

**States & behavior**
- Dates and years: enabled, disabled, hovered, focused, pressed.
- Docked: keyboard entry and calendar both available; calendar opens below the field; year menu replaces the calendar.
- Modal: swipe horizontally for months, tap the year to scroll years. Range: tap start and end; months scroll vertically.
- Modal input: type the date; the edit/calendar icon switches modes.
- Modal pickers use dialog enter/exit motion. OK confirms; Cancel or tapping outside dismisses. Full-screen adds close (X) and Save.

**Guidelines**
- Do: mark today and the selection clearly; show range ends as selected and in-between dates as a connected band.
- Do: format the date after Enter or blur; accept dashes, spaces, slashes, dots and leading zeros. Don't use input masks. Drop non-critical buttons (Clear) to cut tab stops.

**Accessibility**
- Two entry methods always: text input and picker. The calendar icon is the only way into the picker; each input is a tab stop.
- Field label states the purpose; helper text gives the format (default "MM/DD/YYYY").
- Screen readers announce full dates ("Monday, August 17"). Prev/next and month/year menus have the button role; weekdays are column headers; the month is a grid.
- Keyboard: Enter saves and closes; Page Up/Down same day next/prev month; Shift+Page Up/Down next/prev year; Home/End first day of month; Shift+M month menu; Shift+Y year menu.
- Dates need 4.5:1 contrast. Show shortcut keys in tooltips.

Sources: https://m3.material.io/components/date-pickers/specs · https://m3.material.io/components/date-pickers/guidelines · https://m3.material.io/components/date-pickers/accessibility

## Time pickers

Status: M3E updated: scroll time picker new; input and dial restyled ("vibrant" in Compose); baseline input and dial no longer recommended · Compose: `TimePicker` (dial), `TimeInput`, `TimeScroll` (M3E), `TimePickerDialog`, `VibrantTimePickerDialog` (+ `rememberTimePickerState`, `TimePickerDefaults.vibrantColors()`, `TimePickerShapes`, `TimePickerDialogDefaults.DisplayModeToggle`/`ScrollDisplayModeToggle`, `TimePickerDisplayMode.Picker`/`Input`/`Scroll`; all stable) · Tokens: ../tokens/component-tokens-inputs.md#timepicker, #timeinput (baseline sets; M3E vibrant values are not in the table)

**Use / avoid**
- Use only when any time down to the minute can be chosen (alarm, meeting, time range).
- Preset times: use a button group (some times unavailable) or a menu/combo box (limited range).
- Scroll: inline, compact, keeps surrounding content visible. Input: keyboard entry, inline or modal. Dial: modal only, most space.
- Prefer inline; use modals rarely. Don't use the dial for granular values (milliseconds).

**Variants & configurations**

| Category | Configuration | M3 | M3E |
|---|---|---|---|
| Variant | Scroll | -- | Available |
| Variant | Input | Available | Available |
| Variant | Dial | Available | Available |
| Behavior | Inline | Input only (specs text: baseline input is modal only) | Input and scroll |
| Behavior | Modal | Available | Available |
| Time length | 12-hour, 24-hour | Available | Available |
| Dial orientation | Vertical (mobile default), horizontal | Available | Available |

- M3E changes: higher-contrast hour/minute fields and dial selector; expressive AM/PM button shape, color and behavior; "Select time" label removed.
- 24-hour: no AM/PM; dial outer ring 0-11, inner ring 12-23 (00 on the outer ring). 12-hour dial uses the outer ring only.

**Anatomy:** scroll: scroll fields, separator, period selector, input-mode toggle. Dial/input: hour and minute fields, separator, period selector (AM/PM), container, clock dial, dial selector (handle, track, center), dial labels, mode toggle icon button, text buttons.

**Measurements (baseline tokens and page)**

| Part | Value |
|---|---|
| Container | dynamic size; 24dp padding; `shape.CornerExtraLarge` (28dp); Level3 (6dp) |
| Dial time selector field | 96 x 80dp (24h vertical: 114dp wide), `shape.CornerSmall` |
| Input time field | 96 x 72dp, `shape.CornerSmall` |
| Period selector | vertical 52 x 80dp (input: 52 x 72dp); horizontal 216 x 38dp; 1dp outline |
| Clock dial | 256dp, `shape.CornerFull` |
| Dial handle / center / track | 48dp / 8dp / 2dp |
| Type | headline `type.labelMedium`; time `type.displayLarge` (input `type.displayMedium`); period `type.titleMedium`; dial labels `type.bodyLarge` |

- M3E scroll and input pickers resize to the container; fields resize evenly. Scroll field defaults: see [Scroll fields](#scroll-fields).

**Color (baseline tokens; M3E vibrant roles per page include `surfaceContainerLowest`, `primaryContainer`/`onPrimaryContainer`, `outline`)**

| Part | Role |
|---|---|
| Container | `surfaceContainerHigh` |
| Headline | `onSurfaceVariant` |
| Selected time field | `primaryContainer`, text `onPrimaryContainer` |
| Unselected time field | `surfaceContainerHighest`, text `onSurface` |
| Period selected | `tertiaryContainer`, text `onTertiaryContainer`; unselected text `onSurfaceVariant`; outline `outline` |
| Clock dial | `surfaceContainerHighest`; labels `onSurface`, selected label `onPrimary` |
| Dial selector (handle, track, center) | `primary` |
| Input field focus | `primaryContainer`, 2dp `primary` outline |

**States & behavior**
- Scroll, input and AM/PM: enabled, hovered, focused, pressed, disabled, error. Dial: enabled, hovered, focused.
- Scroll: swipe; values snap on release; tap a neighbor value to move to it.
- Dial: hour is active first; picking an hour activates minutes; tapping a field reactivates its dial.
- Always offer an input toggle (keyboard icon; dial or swipe icon returns). Built in by default.
- Modal: dialog motion; OK confirms; Cancel or scrim tap discards. Errors show below the picker and highlight the invalid field.
- Adaptive: larger windows -> horizontal dial; less height (landscape) -> landscape dial; very little height or zoom -> scroll or input. Never cut off or scroll the dial.
- Touch devices without inline space: consider a scroll picker in a menu.

**Guidelines**
- Do: place pickers inline when possible.
- Don't: remove the built-in input toggle without another toggle nearby.
- Custom type: make scroll fields taller so neighbor values stay at least half visible.

**Accessibility**
- Text input is required in addition to dial and scroll.
- Targets: scroll fields and inactive values at least 48dp high; AM/PM, toggle and dial items at least 48 x 48dp.
- Initial focus: hour field. Tab/Shift+Tab move; arrows move between hour/minute, AM/PM, or scroll options; Space/Enter activate or confirm. On the dial, Right/Down go clockwise.
- Roles: input fields = text input; scroll fields = rotor; dial fields = toggle; AM/PM = radio group; mode toggle, OK, Cancel = button. Dial labels: "Hour 7 of 12", "Hour 23", "Minute 24 of 60".

Sources: https://m3.material.io/components/time-pickers/overview · https://m3.material.io/components/time-pickers/specs · https://m3.material.io/components/time-pickers/guidelines · https://m3.material.io/components/time-pickers/accessibility · https://developer.android.com/develop/ui/compose/components/time-pickers

## Scroll fields

Status: M3E new · Compose: `ScrollField` (+ `rememberScrollFieldState`, `ScrollFieldDefaults`; stable; also used by `TimeScroll`) · Tokens: none in the Compose token tables

**Use / avoid**
- Use to choose a number or unit value from a short list: distance, weight, temperature, camera settings. Lists can be finite or loop (Compose 1.5.0 `ScrollField` always loops).
- For time, use a time picker. For precise or long values (5+ consecutive digits), use a text field.

**Variants & configurations**

| Size | Digits | Min width | M3 | M3E |
|---|---|---|---|---|
| Small | 1-2 | 100dp | -- | Available |
| Medium | 3 | 144dp | -- | Available |
| Large | 4 | 186dp | -- | Available |

- Fields hug content down to the minimum size; on larger windows they can fill the container. Combine fields for multi-part values.

**Anatomy:** 1 container · 2 inactive value · 3 active value · 4 selected container (highlight) · 5 selected active value · 6 cursor (text input).

**Measurements**

| Part | Value |
|---|---|
| Corner radius | 16dp minimum |
| Inactive value target | 48dp high minimum (extends outside the container) |
| Compose default height | 120dp (`ScrollFieldDefaults.ScrollFieldHeight`) |

**Color:** page roles: `surfaceContainerLowest`, `outline`, `onSurface`, `primary` (x3); part mapping not stated. High-contrast mode uses a black-and-white palette.

**States & behavior**
- States for active and inactive values: enabled, hovered, focused, disabled.
- Swipe or tap a neighbor value; the centered item snaps; the active value is darker and larger.
- Text input swaps the focused field to a text field; strings auto-complete from the first character.
- Errors show below the fields and highlight the wrong value.
- Place inline when possible; else in a non-modal dialog; modal only when the UI is too cluttered (caution).

**Guidelines**
- Do: label each field when several track different values.
- Do: crop inactive values to show more are available; use intervals to shorten lists.
- Do: place a keyboard toggle next to the fields.

**Accessibility**
- Always provide keyboard text input (toggle or separate text field).
- Keyboard: Tab focuses the field; Space/Enter activate; Up/Down select the previous/next value.

Sources: https://m3.material.io/components/scroll-fields/overview · https://m3.material.io/components/scroll-fields/specs · https://m3.material.io/components/scroll-fields/guidelines · https://m3.material.io/components/scroll-fields/accessibility
