# Form factors: desktop, watches, XR

Rules that change on desktop (pointer and keyboard), Wear OS watches and Android XR. Load it when the target is a laptop/desktop window, a round watch screen or a spatial (XR) app. Breakpoints and panes are in [adaptive-layout.md](adaptive-layout.md).

Contents: Desktop · Watches (Wear OS) · XR (Android XR)

## Desktop

Applies to Chromebooks and Googlebooks, tablets docked to a keyboard folio, and phones on an external monitor. Desktop apps usually open at medium or large and can grow to extra-large. The quality bar is higher: people expect more information density. Don't ship a stretched mobile app.

Layout:
- Use multi-column or multi-pane layouts at medium, large and extra-large. Start from the canonical layouts: feed, list-detail, supporting pane.
- If you keep a single pane, cap and center the content width.
- Use denser layouts that show more at once; don't scale elements up to fill space.
- Allow in-app panels and multi-window views for multitasking.
- Motion: small elements over short distances can move faster; slow down or simplify large elements over long distances.

Component adaptations:

| Mobile | Desktop |
|---|---|
| Navigation bar | Navigation rail at medium and up; consider an expanded rail by default at extra-large |
| Full-width buttons and text fields | Default component widths and padding; don't stretch to fill the pane |
| Bottom sheet from press-and-hold or overflow | Right-click context menu |
| Bottom sheet with tools or configuration | Side sheet with no scrim |
| Modal bottom sheet that needs a decision | Dialog (attention is higher on the screen) |
| Any remaining bottom sheet | Detach it from the bottom window edge |
| Carousel | Show next/previous on hover or focus (only hero carousels have them built in); add "Show all"; hero and full-screen carousels can show pagination dots |

Pointer and keyboard interaction:
- Support pointer and keyboard for every task. Show clear hover and focus states.
- Hover can reveal secondary actions. Never make hover the only way to reach an action.
- Context menus open by secondary click, long press or an overflow icon button.
- Multi-select: Ctrl/Cmd + click (one by one), Shift + click (range), click and drag (group), Ctrl/Cmd + A (all).
- Refresh: Ctrl/Cmd + R, plus a visible refresh button.
- Zoom: zoom-first content (maps) zooms on scroll; pan-first content (canvas) zooms with Ctrl/Cmd + scroll; touchpad pinch. Add + and - buttons.
- Pan: click and drag when zoomed; scroll vertically, Shift + scroll horizontally; two-finger swipe on a touchpad.
- Carousels: mouse wheel scrolls vertical hero carousels; Shift + wheel scrolls horizontal ones.
- Drag and drop: pointer drag starts instantly (no long press). Apply the dragged state and elevation at drag start; make the item translucent; highlight valid targets with a border or insertion point; show a prohibitive cursor over invalid targets; on failure, return the item or dissolve it.
- Single-pointer alternatives are required for drag and drop (for example, a + button with a menu), carousel scrolling, zoom and refresh.

Sources: https://m3.material.io/foundations/desktop/overview, https://m3.material.io/foundations/desktop/layout, https://m3.material.io/foundations/desktop/components, https://m3.material.io/foundations/desktop/interaction

## Watches (Wear OS)

Design for short, glanceable interactions that save battery. Focus on one or two tasks. Test while moving. Don't build complex views such as a calendar grid; show at-a-glance views (next events) instead.

Screen sizes:
- Design for the smallest common screen first: a 192dp watch.
- Show more content on screens larger than 225dp (more buttons, text lines, data visualizations).
- Set margins and padding in percentages, not fixed values, to avoid clipping and keep content centered.
- Test all font sizes and bold text.

M3 Expressive on Wear OS:

| Area | Rule |
|---|---|
| Shape | New shape system with edge-hugging containers and buttons for round screens |
| Shape morphing | Containers change corner radius to show interaction; selected buttons change shape |
| Motion | Physics-based springs; transitions show state and hierarchy changes |
| Color | Dynamic color and deep tonal palettes in color roles; build from a black background (not tinted) to save battery; tokens tuned for dark (low light) and light (daylight) themes |
| Type | Baseline type scale for round screens, plus Numeral (Numeral Large) and Arc (Arc Large) styles |

- Arc text follows a curve at the top or bottom of a round screen: page titles, confirmation overlays, calls to action.
- Numeral text shows a few digits and can take more expressive properties at large sizes.
- Color pairings: put on primary on primary, and on primary container on primary container. Don't put primary dim on primary or on primary container (illegible when contrast changes).
- Use primary dim to highlight important elements and tertiary for standout feedback (tap responses). If the main action is unclear, use tertiary and primary for main actions and secondary container for complementary ones. Use secondary and primary container for two equal options.

Layout:
- Principles: most important content at the top; few choices; shallow navigation with content and navigation inline.
- Standard layouts show the time on most screens, use edge-hugging buttons on round screens, and show a scroll indicator when more content exists. Parts: time text, page title, scroll indicator, action button.
- Non-scrolling layouts: focused single-screen tasks (media player, pickers, fitness tracking, confirmation, timer).
- Scrolling layouts: lists and dialogs (message threads, contacts, menus).
- Tiles: glanceable, fixed height, no scroll; opened by swiping from the watch face.
- Notifications: expandable with actions (reply, map, play). Templates exist for messaging and calendar events.
- Watch face: time, complications, ongoing activities (timers, media, workouts).

Interaction:
- Rotating side button: scroll lists or change volume. Multifunction buttons: app actions. System buttons: not customizable.
- Haptics: use system patterns and tokens; sync with motion and sound; strong for key moments (payment confirmation), subtle for precision (list scrolling).
- Always-on display: limit lit pixels for ongoing experiences.
- Work offline; show network state with an offline icon or a dialog. Complement the phone; choose actions that suit each device.

Sources: https://m3.material.io/foundations/watches/overview, https://m3.material.io/foundations/watches/foundations, https://m3.material.io/foundations/watches/styles, https://m3.material.io/foundations/watches/layout

## XR (Android XR)

XR pages are mostly for designers; check the design kit for what is in code.

Modes:
- Home space: regular mobile and large-screen layouts; no spatial components. Use the 2D component on the same plane as the content.
- Full space: spatial panels, orbiters and spatial dialogs. These exist only in full space.
- When people switch from full space to home space, panels usually keep their position.

Spatial panels (a pane in XR):

| Property | Value |
|---|---|
| Launch size | 1024x720dp at 1.75 m |
| Size limits | No minimum in full space; maximum 2560x1800dp |
| Corners | 32dp |
| Depth limits | 0.75 m to 5 m |
| Vertical center | 5° below eye level |
| Primary content | Center 41° of the field of view |

- Panels need explicit containment (container color) to stand out from passthrough or virtual space; content inside can then use implicit grouping. Use contrast between panels and background for depth.
- Group panels flat (compare side by side), curved (immersive media, wide dashboards) or arbitrary (multitasking).
- Anchor world-locked or use lazy follow. Avoid head-locked panels.
- Panels scale with distance; M3 components reflow to stay legible.

Orbiters (rail and bar components outside a panel):
- Offset 20dp from the panel, or inset (overlap) it by 12dp. App bar and toolbar orbiters never overlap a panel by more than 12dp.
- Global context: centered on the app edge (app bar top, navigation bar and toolbar bottom, navigation rail side). Local context: centered on one panel; only for actions on that panel.

| Component | XR adaptation |
|---|---|
| App bar | One orbiter in global context, like a small app bar (center or left aligned). Fit it to the field of view; don't make it wider than the adjacent panel. Multiple app bars only in rare cases. |
| Navigation bar | Orbiter at the bottom, in the immediate field of view. Offset for global actions, inset for local. Overlap at most half its height. Never at the top of a panel. |
| Navigation rail | Global context only; never between panels. Variants: contained FAB rail (subtle) and spatialized FAB rail (emphasis; FAB 20dp from the rail, within panel height). Overlap at most half its width. For more than two panels, consider a navigation bar orbiter. |
| Toolbar | Usually local context. Like a floating toolbar, horizontal or vertical. Over five items: expand/collapse within the panel bounds, or split. No vertical toolbar between panels. |
| Dialog | Basic dialogs only; no full-screen dialogs. Center in the field of view with lazy follow (or in the app if it can't follow the head). Use a scrim. |

Depth, color and elevation:
- A spatial dialog rises to the highest resting level on the Z-axis, then returns; it scales and fades in and out. The scrim stays at content level and only fades.
- The dialog must have the highest color elevation: surface container high or highest. If the dialog uses surface container high, use surface container highest nowhere else.
- App bar, navigation bar and toolbar orbiters use surface container, high or highest (navigation bar and toolbar can also use tertiary container).
- Navigation rail pairs: surface container + tertiary FAB; surface container high or highest + tertiary fixed dim FAB; tertiary container + primary FAB.
- Use standard surface roles (they dim automatically in passthrough). No custom background colors. Use bright, high-contrast UI. Support light and dark themes.
- Spatial dialog color and elevation are not in Jetpack Compose yet; customize them manually.

Input and comfort:
- Targets: at least 56x56dp, visual affordance at least 48x48dp, 4dp offset. Icon buttons: 56dp target, 4dp offset. Don't overlap targets. Targets and icons scale with their container or label.
- Body text: at least 14dp.
- Inputs: gaze (hover state), hand ray with pinch, direct touch/grab/push, voice, keyboard and mouse, 6DoF controllers. Every action must work with one hand, voice or eyes; no two-handed gestures; no large repetitive arm movements.
- Show hover, focus and selected states with spatial elevation or highlight, plus audio and haptic feedback (let people turn controller vibration off).
- Avoid continuous motion: use teleport or instant jumps, keep the horizon stable, use tunnel vision or vignetting while moving. Use standard easing and long-duration motion tokens.
- Work with system accessibility features: TalkBack, voice to text, live captions, dwell control, magnification, color inversion and correction.
- Support seated, standing and reclined use. Let people recenter and pull UI closer. Keep the system navigation menu (back, launcher, recents) one simple gesture away.

Sources: https://m3.material.io/foundations/xr/design/overview, https://m3.material.io/foundations/xr/design/layout, https://m3.material.io/foundations/xr/design/interaction, https://m3.material.io/foundations/xr/design/accessibility, https://m3.material.io/foundations/xr/components/overview, https://m3.material.io/foundations/xr/components/app-bars, https://m3.material.io/foundations/xr/components/dialogs, https://m3.material.io/foundations/xr/components/nav-bar, https://m3.material.io/foundations/xr/components/nav-rail, https://m3.material.io/foundations/xr/components/toolbars, https://m3.material.io/foundations/layout/scaffold/panes
