# Interaction

Interaction states, state layers and their opacities, focus indicators, gestures, external inputs, and selection. Load it when you style a custom interactive element, review state handling, or support mouse, keyboard, or stylus.

Contents: States · State layers · Applying states · Focus indicators · Gestures · Inputs · Selection

## States

States are visual indicators of a component's status. Apply them the same way across components.

| State | Meaning | Emphasis |
|---|---|---|
| Enabled | Interactive; default styling | n/a |
| Disabled | Not operable; color change and reduced elevation | n/a |
| Hover | Cursor rests over the element | Low |
| Focused | Highlighted by keyboard or voice | High |
| Pressed | Tap or click (cursor, keyboard, voice) | High; ripple |
| Dragged | Pressed and moved | Low |
| Selected / activated | Chosen item or current destination | See Selection |

- Each state has two visual indicators, for accessibility.
- States combine: hover, focus, and pressed can sit on a selected or activated element.
- Only one hover, one focus, one pressed, and one dragged state can exist in a layout at a time.

Sources: https://m3.material.io/foundations/interaction/states/overview · https://m3.material.io/foundations/interaction/states/applying-states

## State layers

A state layer is a semi-transparent overlay in the content color. Only one state layer shows at a time.

| State | Token (`md.sys.state.*`) | Opacity |
|---|---|---|
| Hover | hover state layer opacity | 0.08 |
| Focus | focus state layer opacity | 0.10 |
| Pressed | pressed state layer opacity | 0.10 |
| Dragged | dragged state layer opacity | 0.16 |
| Disabled | disabled state layer opacity | 0.38 |

- Layer order: container, then state layer, then content.
- Color: the content color (the `on` role of the container). Example: `secondaryContainer` container uses an `onSecondaryContainer` layer; a `surface` container with `primary` content uses a `primary` layer.
- Size: a 40dp state layer inside a 48dp interactive target for icon-sized controls.
- Shape: the whole component, an element inside it, or a circle over part of it.
- Disabled styling (component tokens): content at 0.38 opacity, containers at 0.12, usually of `onSurface`. Values per component: `../tokens/`.
- Disabled elements don't need to meet contrast minimums.

Sources: https://m3.material.io/foundations/interaction/states/state-layers · https://m3.material.io/foundations/interaction/states/applying-states

## Applying states

| State | Applies to | Doesn't apply to |
|---|---|---|
| Disabled | Buttons (including icon and segmented), cards, checkboxes, chips, list items, radio buttons, switches, text fields | App bars, badges, dialogs, FABs, menus, navigation bar/drawer/rail, sheets, tabs, tooltips |
| Hover | Buttons (including icon and segmented), FABs, cards, checkbox, chips, date/time pickers, list items, slider, switch, text fields | App bars, badges, dialogs, menus, navigation bar/drawer/rail, sheets, tabs |
| Focus | All interactive elements: buttons (including icon and segmented), FABs, cards, chips, pickers, list items, selection controls, text fields | Containers: app bars, badges, banners, dialogs, navigation bar/drawer/rail, sheets |
| Pressed | Buttons (including icon and segmented), FABs, cards, checkbox, chips, list items, text fields | App bars, badges, bottom navigation, dialogs, menus, sheets, tabs |
| Dragged | Cards, chips, list items, sliders | App bars, badges, buttons, dialogs, menus, navigation |

- For containers in the right column, the actionable items inside them take the state, not the container.
- If a FAB action is unavailable, hide the FAB. Don't show a disabled FAB.
- Disabled elements can't be focused, pressed, or dragged, and show no hover layer. Exception: disabled menu items can take focus.
- Hover fades in and out with a low-emphasis animation.
- Pressed can add elevation (buttons, cards). Dragged can add elevation (cards, chips, list items).
- Don't make fixed elements like app bars draggable.

Sources: https://m3.material.io/foundations/interaction/states/applying-states · https://m3.material.io/components/menus/accessibility

## Focus indicators

- When an element receives focus by Tab, show a ring-like keyboard focus indicator. The element can then be acted on with the keyboard.
- Every interactive element needs a visible focus indicator. Component token: `FocusIndicatorColor` = `secondary`.
- Compose Material 3 1.5.0 offers two focus styles, set by `LocalRippleThemeConfiguration`:

| Style | Value | Look |
|---|---|---|
| Opacity (default) | `RippleDefaults.OpacityFocusThemeConfiguration` | 0.10 focus state layer |
| Inset ring | `RippleDefaults.InsetFocusRingThemeConfiguration` | Two strokes: outer 2dp (inset 0dp), inner 3dp (inset 1dp) |

- Pass `ripple(focusRingShape = shape)` in custom components so the ring follows the component shape.
- Override ring colors per use site with `LocalRippleConfiguration` and `RippleConfiguration(focus = RippleConfiguration.Focus.InsetRing(outerStrokeColor, innerStrokeColor))`.
- Deprecated in 1.5.0: `RippleDefaults.RippleAlpha` and the `RippleConfiguration(color, rippleAlpha)` constructor.

```kotlin-fragment
CompositionLocalProvider(
    LocalRippleThemeConfiguration provides RippleDefaults.InsetFocusRingThemeConfiguration
) { content() }
```

Sources: https://m3.material.io/foundations/interaction/states/applying-states · https://developer.android.com/jetpack/androidx/releases/compose-material3

## Gestures

| Gesture | Use |
|---|---|
| Tap | Open or activate |
| Double tap | Zoom in and out |
| Long press | Extra functions, start selection |
| Scroll and pan | Move through content |
| Swipe | Switch peer views (tabs); reveal or complete item actions |
| Drag | Move elements; slide surfaces in and out |
| Pick up and move | Long press and drag to reorder |
| Pinch | Scale content, open full screen |
| Compound | Pan and pinch together (maps) |

- Respond to gestures in real time.
- Predictive back (Android): swiping back previews the previous destination; the user can continue or cancel. Supported by bottom sheet, navigation bar, navigation rail, search bar, side sheet.
- Give every gesture a visible alternative: a button for refresh, zoom (+/-), and drag-and-drop.

Sources: https://m3.material.io/foundations/interaction/gestures · https://m3.material.io/foundations/desktop/interaction

## Inputs

| Input action | Expected behavior |
|---|---|
| Mouse or trackpad movement | Show a cursor on any device type |
| Primary click | Treat differently from touch; where mouse isn't recognized, it maps to touch and shows the same ripple |
| Secondary click | Open a context menu |
| Hover | Show hover state; show tooltips where they apply |
| Wheel or two-finger drag | Scroll the pane under the cursor, vertically or horizontally |
| Trackpad pinch | Zoom |
| Physical keyboard attached | Hide the on-screen keyboard; show it again on detach |

- Cursors: pointer by default; hand for links and linked images; resize arrows on resizable edges; I-beam over text. Stylus: no cursor unless it shows tool size or shape.
- Text with mouse, trackpad, or stylus: single-color highlight, I-beam, right-click menu, no touch handles. With touch: always show touch handles.
- Text clicks: single click places the cursor, double click selects a word, triple click selects a paragraph.
- Keyboard: support everything the virtual keyboard does. Enter sends; Space plays and pauses media; enable media keys.
- Escape: dismiss modals (menus, dialogs, sheets), remove focus indicators and reset focus order, remove the text cursor but keep typed text.
- Desktop: pointer drag starts at once (no long press). Show a prohibited cursor over invalid drop targets. Don't make hover the only way to reach an action. Keyboard and focus rules: `accessibility.md#focus-and-keyboard`.

Sources: https://m3.material.io/foundations/interaction/inputs · https://m3.material.io/foundations/desktop/interaction

## Selection

- Show selection with a surface color change, a check mark, a checkbox, or a combination. Don't use color alone.
- Selected states: segmented buttons, chips, list items, checkboxes, radio buttons, switches, sliders, cards, icon buttons, menu items.
- Active indicator (one item at a time): navigation bar, drawer, rail, and tabs.

| Input | Enter selection | Add items | Exit |
|---|---|---|---|
| Touch | Long press, or a shortcut such as tapping the avatar | Tap each item; long press and drag for a batch (not where long press drag moves items) | Deselect all, or tap a toolbar action |
| Pointer | Hover reveals a checkbox; click it | After the first selection, all checkboxes show | |
| Desktop keys | Ctrl/Cmd+click one by one; Shift+click range; click+drag group; Ctrl/Cmd+A all | | |

- If selection is the primary task, keep checkboxes always visible.

Sources: https://m3.material.io/foundations/interaction/selection · https://m3.material.io/foundations/desktop/interaction
