# Accessibility

Cross-component accessibility rules and Compose semantics APIs. Load it when you design or review any screen; component files add only component-specific rules.

Contents: Principles · Assistive technology · Color contrast · Target sizes · Structure and reading order · Focus and keyboard · Labels and screen readers · Text resizing · Motion sensitivity · Cross-component rules · Compose APIs

## Principles

- Components build in the standards; your layout, labels, and colors can still break them.
- Include low vision, blindness, hearing, cognitive, motor, and situational disabilities (a broken arm).
- Honor individuals: offer customization, because one default rarely fits everyone.
- Learn before, not after: research diverse needs before you define solutions. Co-design with users, including overlooked communities.
- Treat WCAG minimums as a starting point.
- In research, testing and marketing, consider dimensions of experience: age, culture, disability, education and literacy, ethnicity, gender, geography and global relevance, physical attributes, race, religion, sexual orientation, socioeconomic status, technology proficiency (the page calls the list evolving).

Sources: https://m3.material.io/foundations/overview/principles · https://m3.material.io/foundations/building-for-all/co-design · https://m3.material.io/foundations/building-for-all/user-needs

## Assistive technology

| Technology | What it does | Design for it |
|---|---|---|
| Screen reader (TalkBack, VoiceOver, JAWS) | Reads text aloud or to a braille display, including hidden labels | Labels, reading order, headings, announcements |
| Keyboard, D-pad, trackball | Moves focus from item to item in a line | Focus order, visible focus, key support |
| Switch Access | Scans items one by one until the user selects | Logical order, few stops |
| Magnifier, voice input, tracking input | Enlarges or replaces touch | Scalable text, labels that match visible text |

Sources: https://m3.material.io/foundations/overview/assistive-technology

## Color contrast

| Element | Minimum ratio |
|---|---|
| Small text | 4.5:1 against background |
| Large text (14pt bold / 18pt regular and up) and graphics | 3:1 |
| Non-text UI in a cluster (button containers in a group, chips) | 3:1 between each element and the background |
| Icon on icon button, icon on FAB container | 3:1 |
| Progress, loading, slider track ends | 3:1 against the surface they sit on |
| Disabled elements, decorative elements, dividers | No minimum |
| Standalone prominent elements (FAB container vs background) | No minimum |

- Tone difference in HCT: 40 tones guarantees 3:1; 50 tones guarantees 4.5:1. Material color roles use these gaps, so pair `X` with `onX`. See `../styles/color.md`.
- Measure buttons from the container for elevated, filled, and tonal styles; from the label text for outlined and text styles.
- Chips: use the `outline` role, not `outlineVariant`, to keep 3:1.
- Don't rely on color alone for selection or state. Add a shape, icon, or text change.
- If you map custom roles to badges, search bars, or app bars, check 3:1 yourself.

Sources: https://m3.material.io/foundations/designing/color-contrast · https://m3.material.io/foundations/glossary · https://m3.material.io/components/buttons/accessibility · https://m3.material.io/components/chips/accessibility · https://m3.material.io/components/progress-indicators/accessibility · https://m3.material.io/components/lists/accessibility

## Target sizes

- Touch target: at least 48 x 48dp (about 9mm). Recommended physical size 7-10mm. Larger targets help more people.
- The target extends beyond the visual element: a 24dp icon sits in a 48dp target.
- Pointer target (mouse, stylus): at least 44 x 44dp. iOS recommends 44 x 44dp touch targets.
- Space targets 8dp or more apart in most cases.
- Keep 48dp for each item in groups: icon buttons nested in bars, buttons in a group, split button halves, menu items, dial and scroll field values.
- If a component is shorter than 48dp (extra small and small buttons), extend the target area outside the container.
- Don't apply density by default to icon buttons, chips, checkboxes, radio buttons, switches, or tabs. Offer density as a user choice, and keep the controls that change density at 48 x 48dp.

Sources: https://m3.material.io/foundations/designing/structure · https://m3.material.io/components/icon-buttons/accessibility · https://m3.material.io/components/split-button/accessibility · https://m3.material.io/components/chips/accessibility

## Structure and reading order

- Make reading order match visual order. Screen readers follow code order, not layout.
- Put important actions at the top or bottom of the screen. Place related items of similar importance together.
- Web landmarks: navigation, search, main, banner, complementary, contentinfo, region, form. Use one main, one banner, one contentinfo. Label repeated landmarks. Don't repeat the role in the label.
- Headings follow information hierarchy, not visual style. Don't skip levels. Use one H1 for the page title.

Sources: https://m3.material.io/foundations/designing/structure

## Focus and keyboard

- Every goal must be reachable without touch or mouse: Tab, arrow keys, Enter, Space, Escape.
- Default focus order: left to right, top to bottom. Change it only for custom patterns.
- Set initial focus on screen load and in multi-element components to the element for the most common goal.
- Dialogs: focus moves into the dialog (first interactive element). On close, focus returns to the element that opened it. Tab cycles inside; Escape closes.
- Snackbars: announce, but don't move or trap focus.
- Group a complex widget as one Tab stop. Move inside it with arrow keys.
- Show a visible focus indicator on every interactive element. Details: `interaction.md#focus-indicators`.
- Keyboard shortcuts use two or more keys. Document custom shortcuts. If a shortcut uses one key, prefer (in order): add a non-printable modifier; activate only when the related component has focus; let users turn it off.

| Keys | Common action |
|---|---|
| Tab / Shift+Tab | Next / previous interactive element |
| Arrow keys | Move within a component: tabs, menus, lists, radio groups, button groups, segmented buttons, chips |
| Space or Enter | Activate the focused button, tab, switch, or menu item |
| Escape | Close menus, dialogs, sheets; dismiss a focused snackbar |
| Home / End | Slider to min / max; date picker to first / last day |
| Letters | Jump to the next menu item that starts with that letter |

- Disabled menu items can take focus but can't be selected. Dividers and gaps never take focus.

Sources: https://m3.material.io/foundations/designing/flow · https://m3.material.io/components/dialogs/accessibility · https://m3.material.io/components/menus/accessibility · https://m3.material.io/components/sliders/accessibility · https://m3.material.io/components/snackbar/accessibility

## Labels and screen readers

Label these:
- Icon-only buttons and controls without enough text (pencil = "Edit").
- Interactive images, meaningful icons (status), meaningful images.
- Visual cues such as progress bars and error states.
- Generic links ("Learn more") and repeated generic buttons ("Save").

Don't label: non-interactive text (read automatically) and buttons with clear text ("Download image").

- Describe purpose, not appearance: "Voice search", not "Microphone".
- Don't put the role in the label. The role adds it ("Got it button button").
- Button labels match the visible text. Icon button labels name the action ("Add to favorites").
- An extended FAB's icon and label are one focus stop. It needs no tooltip.
- Mark decorative images and icons as decorative so readers skip them.
- Use standard platform components. Custom widgets need extra assistive-tech testing.
- Announce dynamic changes politely: snackbars, search results, autocomplete.
- Alt text rules: `content-writing.md#alt-text`.

Sources: https://m3.material.io/foundations/designing/elements · https://m3.material.io/components/icon-buttons/accessibility · https://m3.material.io/components/extended-fab/accessibility · https://m3.material.io/components/search/accessibility

## Text resizing

- Support at least 200% text size.
- Scale text and line height. Keep padding and gaps at 1x. Don't scale components without text (checkboxes, radios, progress).
- Fix overflow with, in order: bigger containers, reflow (stack side-by-side items), vertical scrolling, touch-and-hold tooltips (top app bar, navigation bar, navigation rail, fixed tabs).
- At 200%: button labels fit in two lines; dialog headlines fit in four lines. If text truncates, give one-tap access to the full text.
- Details and truncation rules: `content-writing.md#text-resizing-and-truncation`.

Sources: https://m3.material.io/foundations/writing/text-resizing · https://m3.material.io/components/buttons/accessibility · https://m3.material.io/components/dialogs/accessibility

## Motion sensitivity

- If the reduced motion (remove animations) setting is on:
  - Use subtle fades instead of large slides or scales.
  - Turn off decorative effects: parallax, shape morphing.
  - Carousels: drop parallax; all items keep one size; items reach the window edges.
- Use motion sparingly even when the setting is off.
- Web: for rapid repeated clicks, use a modified motion curve so animations don't stack.

Sources: https://m3.material.io/styles/motion/transitions/applying-transitions · https://m3.material.io/components/carousel/accessibility · https://m3.material.io/components/buttons/accessibility

## Cross-component rules

- Timeouts: snackbars with actions never auto-dismiss. Others auto-dismiss after 4-10 seconds (common range). On web, also show the message inline near its trigger (for example, "Save" becomes "Saved").
- Live regions: use polite announcements, not assertive, for snackbars on Android and web.
- Dialogs: use only for critical information. Their label is the title. On web, basic dialogs use the `alertdialog` role.
- Tooltips: show on hover and focus; never hide crucial information in them. On web, icon buttons show a tooltip with the label.
- Hover-only actions need another way in (context menu, overflow button). Drag and drop needs a single-click alternative.
- Badges are read after their destination. Non-counting badges announce "New notification".
- Navigation rail: use at most two colors for destinations; use a filled icon for the selected one.

Sources: https://m3.material.io/components/snackbar/accessibility · https://m3.material.io/components/dialogs/accessibility · https://m3.material.io/components/tooltips/accessibility · https://m3.material.io/foundations/desktop/interaction · https://m3.material.io/components/badges/accessibility · https://m3.material.io/components/navigation-rail/accessibility

## Compose APIs

Material components set roles, states, and minimum sizes for you. Use these for custom UI.

| Need | Compose API |
|---|---|
| 48dp minimum layout space | `Modifier.minimumInteractiveComponentSize()`; size from `LocalMinimumInteractiveComponentSize` (48.dp default) |
| Label | `Icon(contentDescription = "...")`; `Modifier.semantics { contentDescription = "..." }` |
| Decorative | `contentDescription = null` |
| Custom state text | `Modifier.semantics { stateDescription = "..." }` |
| One focus stop for a row | `Modifier.semantics(mergeDescendants = true) {}` |
| Replace child semantics | `Modifier.clearAndSetSemantics { ... }` |
| Heading | `Modifier.semantics { heading() }` |
| Announce changes | `Modifier.semantics { liveRegion = LiveRegionMode.Polite }` |
| Reading order | `Modifier.semantics { isTraversalGroup = true }`, `traversalIndex = ...` |
| Role on a custom clickable | `Modifier.clickable(role = Role.Button) { }` |
| Radio-like group | `Modifier.selectableGroup()` |

- `minimumInteractiveComponentSize()` only reserves layout space; the system expands the touch area. Put it before size modifiers.
- `clickable`, `toggleable`, and `selectable` already merge child semantics into one focus stop.
- `SnackbarHost` scales Short (4s) and Long (10s) durations with the platform's recommended accessibility timeout.

```kotlin-fragment
Row(
    Modifier
        .minimumInteractiveComponentSize()
        .toggleable(value = checked, role = Role.Checkbox, onValueChange = onChange)
) {
    Checkbox(checked = checked, onCheckedChange = null)
    Text("Email updates")
}
```

Sources: https://developer.android.com/develop/ui/compose/accessibility · https://m3.material.io/foundations/designing/structure
