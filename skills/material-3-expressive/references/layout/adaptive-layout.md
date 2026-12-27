# Adaptive layout

Material 3 layout rules: terms, breakpoints, the layout scaffold (bars, rails, panes), canonical layouts, grids, spacing, density, foldables and RTL. Load it before you design or review any screen that must work at more than one window size.

Contents: Terms · Adaptive design principles · Breakpoints · Layout scaffold · Pane display and adaptation · Canonical layouts · Grids, rulers and spacing · Density · Foldables and postures · Bidirectionality (RTL)

For the Compose APIs, see [../compose/adaptive.md](../compose/adaptive.md). For desktop, watch and XR rules, see [form-factors.md](form-factors.md).

## Terms

M3 renamed "window size classes" to **breakpoints** and "responsive layout" to **adaptive design** (May 2026).

| Term | Meaning |
|---|---|
| Window | Frame that contains an app. Windows move, resize and adapt. Multi-window mode shows several apps at once. |
| Breakpoint | Opinionated window width where the layout changes to match space, device conventions and ergonomics. |
| Scaffold | Base structure of every adaptive layout: bars, rails, panes. |
| Bar | Frames the page: app bar (top) and navigation bar (bottom). Spans one pane or the full window. |
| Rail | Perimeter space around panes, or floating above them: navigation rail, toolbars, chat inputs, FABs, pane controls. |
| Pane | Layout container for content. All content must be in a pane. A layout has 1-3 visible panes. Fixed, flexible, floating or semi-permanent. |
| Margin | Space between the window edge and the elements inside it. |
| Spacer | Space between two panes. Also the space between two panes on a foldable. |
| Drag handle | Component that resizes panes. |
| Fold | Flexible area of the screen, or a hinge between two displays, on a foldable. |
| Rulers | Global alignment lines across all layers (margins, placement). Implemented in Compose. |
| Safety region | Zones reserved for system UI (status bar, gesture bar). No primary content here. |

Sources: https://m3.material.io/foundations/layout/layout-overview/overview, https://m3.material.io/foundations/layout/layout-overview/parts-of-layout

## Adaptive design principles

- Adapt to people (preferences), devices (watch to XR) and usage (resize, rotation, device switch); don't just scale one layout.
- Start with mobile, then scale up to desktop and spatial. Design for touch, pointer and physical keyboard input.
- Design for breakpoints, not devices: window space is dynamic (multi-window, unfolding, rotation).
- Panes are the building blocks; one pane is one destination (message list, conversation).
- Components adapt in three ways:

| Strategy | Example |
|---|---|
| Resizing | Buttons hug content or span the container. Cards and lists resize. |
| Showing and hiding | List items show more text on a tablet. |
| Presentation change | FAB becomes an extended FAB in a wider window (and back). Navigation rail auto-expands. |

Sources: https://m3.material.io/foundations/layout/layout-overview/adaptive-design

## Breakpoints

| Breakpoint | Width | Typical devices | Panes (recommended) | Margin | Spacer | Navigation |
|---|---|---|---|---|---|---|
| Compact | < 600dp | Phone portrait | 1 | 16dp | n/a | Navigation bar, or modal expanded navigation rail |
| Medium | 600-839dp | Tablet portrait, unfolded foldable portrait | 1 (2 only for low-density content) | 24dp | 24dp | 1 pane: navigation rail. 2 panes: navigation bar |
| Expanded | 840-1199dp | Phone/tablet/unfolded foldable landscape | 2 (1 for dense content such as video) | 24dp | 24dp | Navigation rail, collapsed or expanded |
| Large | 1200-1599dp | Desktop | 2 (1 for dense content or media) | 24dp | 24dp | Navigation rail, collapsed or expanded |
| Extra-large | ≥ 1600dp | Desktop, ultra-wide monitor | 2 (1 or 3 allowed) | 24dp | 24dp | Navigation rail, collapsed or expanded; expanded rail fits best |

- The breakpoints overview page says extra-large "1 to 3 (recommended)"; the panes page says 2 recommended, 1 or 3 allowed. Never use more than 3 panes.
- Large and extra-large matter most for laptop and desktop web; some products skip them.
- Height breakpoints (Android only): compact < 480dp, medium 480-899dp, expanded ≥ 900dp (values from developer.android.com). Rarely needed, because most layouts scroll vertically.
- Keep text at 40-60 characters per line at every breakpoint: adjust margins and type styles. Watch line length at large and extra-large.

Component swaps by breakpoint:

| Function | Compact | Medium | Expanded and larger |
|---|---|---|---|
| Navigation | Navigation bar or modal expanded rail | Collapsed rail or modal expanded rail | Collapsed rail, or standard (or modal) expanded rail |
| Communication | Basic or full-screen dialog | Basic dialog | Basic dialog |
| Supplemental selection / action | Bottom sheet | Menu | Menu |

- Swap only functionally equivalent components, and only for a functional or ergonomic reason. Don't swap a button for a chip or a menu. Be careful with list items and cards.
- Extra-large: collapse the expanded rail when content needs the space or on pages deeper in the hierarchy.
- Hide the navigation rail on secondary destinations only if a back button still reaches the primary destination (medium and larger).
- For sorting, filtering or secondary navigation at expanded and larger, use tabs or other components inside the pane.

Design one breakpoint, then ask five questions for the next:

1. Reveal: what hidden UI can show (for example, rail open by default, a second pane)?
2. Divide: how many panes? Compact and medium: 1. Expanded and large: 2. Extra-large: consider 3.
3. Resize: cards, feeds, lists, panes.
4. Reposition: move actions from the bottom (compact) to the leading edge (medium, expanded). Keep a button icon and label anchored together. Tabs can stay centered at compact and medium.
5. Swap: which equivalent components change (navigation bar to rail)?

Change the layout at runtime on fold/unfold, rotation, split-screen or multi-window entry, and free-form resize.

Reachability (medium, landscape tablets, unfolded foldables): the top 25% of the screen is hard to reach. Limit interactions there. Don't place essential controls too close to the bottom edge.

Sources: https://m3.material.io/foundations/layout/breakpoints/overview, https://m3.material.io/foundations/layout/breakpoints/compact, https://m3.material.io/foundations/layout/breakpoints/medium, https://m3.material.io/foundations/layout/breakpoints/expanded, https://m3.material.io/foundations/layout/breakpoints/large-extra-large, https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes

## Layout scaffold

Build order: grid columns, then bars and rails (regions nearest the edges), then panes.

Bars:
- App bar: top, outside the safety region. Title plus 1-2 essential actions (search, back).
- Navigation bar: bottom on mobile, above the safety region. Switches 3-5 primary views at compact or medium.
- A toolbar can sit above the navigation bar.

Rails:
- Compact: top and bottom rail regions hold toolbars, chat inputs, FABs, primary controls. A toolbar can float in the rail region.
- Larger windows: leading rail holds the navigation rail (collapsed or expanded). Trailing (companion) rail holds controls that modify the pane content, or a vertical toolbar.
- XR full space: rail components can become orbiters outside the content.

Panes:

| Layout | Panes | Rules |
|---|---|---|
| Single-pane | 1 flexible | Any breakpoint; recommended for compact and medium. Use for immersive focus (games, video, calls, creative tools). |
| Split-pane | 2 flexible | Spacer visually centered. Best for foldables and dynamic layouts. Each pane 50% by default. A navigation rail or drawer shrinks only the leading pane, so navigation + first pane = 50%. |
| Fixed-and-flexible | 1 fixed + 1 flexible | Expanded, large, extra-large. Fixed pane 360dp (expanded) or 412dp (large, extra-large) by default. Panes in any order. Fixed pane is often temporary (side sheet, low-density list). |
| Three-pane | 2 + standard side sheet | Extra-large only. Side sheet max width 400dp (fixed panes still 412dp). The rail can stay, collapse or hide. |

- Every layout needs at least one flexible pane.
- Panes are permanent or temporary. Temporary panes appear and dismiss and resize the other panes.
- Medium two-pane: 50% each, no custom widths; use a navigation bar, not a rail, so panes get the full width.

Drag handle and resizing:
- Split-pane: drag freely or snap to set widths. Fixed-and-flexible: drag fully collapses or expands the fixed pane (single-pane <-> two-pane).
- Tap, double tap or long press on the handle toggles between layout sizes.
- At expanded and larger, snap widths are 360dp and 412dp.
- Persistent resizing (default for most layouts): remember the width across app restarts and breakpoint changes. A pane collapsed to one stays collapsed.
- Temporary resizing (mostly supporting pane): reset to the default layout when the pane or app reopens.

Sources: https://m3.material.io/foundations/layout/scaffold/overview, https://m3.material.io/foundations/layout/scaffold/bars, https://m3.material.io/foundations/layout/scaffold/rails, https://m3.material.io/foundations/layout/scaffold/panes, https://m3.material.io/foundations/layout/breakpoints/medium

## Pane display and adaptation

Display modes:

| Mode | Description | Use for |
|---|---|---|
| Co-planar | Panes side by side | Persistent utilities such as tool panels |
| Floating | Small pane above other panes, like a dialog | Temporary tasks; stay floating at every breakpoint |
| Docked | Pinned to a window edge, one edge beyond the screen, like a bottom sheet | Extra actions |

Adapt strategies when the window changes:
- Show and hide: panes enter, exit or appear side by side.
- Levitate: a pane becomes floating or docked, near its trigger. Floating is the default on large screens; the scrim is optional there. Docked panes can become floating or co-planar at medium and expanded. On large screens, prefer co-planar over docked.
- Reflow: panes reorganize. In portrait, the supporting pane moves below the primary pane. Without enough width, panes stack vertically.

Accessibility:
- Co-planar and docked panes: focus order matches the visual order.
- Modal floating pane: content behind is inert. Focus moves to the first element; on close it returns to the trigger (or the next logical element if opened automatically). Interacting behind it dismisses it.
- Non-modal floating pane: focus can move in and out; the pane sits in logical reading order.
- If a floating pane can move or resize, give accessible controls for it.
- Containment: panes usually blend with the background (implicit grouping). Use color or outlines for explicit grouping. In multi-pane layouts, use color for emphasis and close spacing to group.

Sources: https://m3.material.io/foundations/layout/scaffold/panes

## Canonical layouts

Start every screen from one of these, then customize or layer scaffold elements. All three mirror in RTL.

List-detail (inbox + email, files + folder, settings + category):

| Breakpoint | Visible panes |
|---|---|
| Compact | 1 (list or detail) |
| Medium | 1 recommended; 2 to browse and switch items quickly (use a navigation bar or modal rail) |
| Expanded, large, extra-large | 2 |

- Show the selection state only in two-pane. Show the back button only in single-pane.
- No selection: single-pane shows the list; two-pane shows placeholder or empty-state content in the detail pane.
- Single to two panes: show both; the detail shows the selected item. Two to one: show the detail (with app bar), unless the app supports selection without deep navigation (multi-select), then keep the list with the selection.
- Return to the view (list or detail) the person last saw in single-pane. With multi-select, keep the most recently used pane.
- Save state per detail view (read/unread, scroll position).
- Use a drag handle to resize panes.

Supporting pane (document + comments, video + related, editor + tools):
- Use only when the secondary content is meaningful relative to the primary content. For parent-child data, use list-detail.
- Primary area is about two-thirds of the window.

| Breakpoint | Supporting pane position | Width |
|---|---|---|
| Compact | Below the focus pane, or in a bottom sheet | Flexible |
| Medium | Below the focus pane | Flexible |
| Expanded | Leading or trailing side | Fixed 360dp |

- developer.android.com says: medium splits space equally beside the main content; expanded uses 70% main / 30% supporting. The m3 page is the design rule above.

Feed (news, photos, social):
- Cards and lists in a configurable grid. Compact: one column, items fill the pane width. Medium: can split into columns with mixed widths. Expanded and larger: more columns; column width can grow.
- Items reflow when space changes; position sets order. Use size and position to show relationships.

Layering: use the levitate strategy to put a pane above content for a focused task (shopping basket, comment reply, new calendar event).

Sources: https://m3.material.io/foundations/layout/canonical-examples/overview, https://m3.material.io/foundations/layout/canonical-examples/list-detail, https://m3.material.io/foundations/layout/canonical-examples/supporting-pane, https://m3.material.io/foundations/layout/canonical-examples/feed, https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts

## Grids, rulers and spacing

- Column count, width and spacing change per breakpoint. Use fewer columns at compact for focus, more at expanded and up. The current pages give no fixed column counts or gutter values.
- Rulers (recommended alignment lines):
  1. Margin ruler: shift it to tighten or loosen content.
  2. Bar and safety rulers: reserve system UI space; keep app bars uncovered.
  3. Title ruler: aligns app bar content with the screen title.
  4. Content rulers: first ruler for major blocks (hero, headline); secondary rulers for supplementary text and actions.
- Rulers let elements use different margins (full-width photo grid, search with wider margins).
- Grouping: implicit (proximity, open space) or explicit (outlines, dividers, shadows; also signals interactivity).
- Principles: rhythm (consistent spacing), similarity (same size and spacing for related items), proximity (buttons next to the content they affect), continuity (a chip row reads as one control).
- Desktop can use more generous spacing than mobile.

Sources: https://m3.material.io/foundations/layout/grids-spacing/overview, https://m3.material.io/foundations/layout/grids-spacing/grids, https://m3.material.io/foundations/layout/grids-spacing/spacing

## Density

- Scale: 0 (default), -1, -2, -3. Each step usually removes 4dp of top and bottom padding or height.
- Don't apply component density by default; people opt in (for example, in settings). Don't change density automatically with breakpoint or orientation.
- Use higher density for lists, tables, long forms and data-heavy views (news, finance, dashboards).
- Don't increase density for focused tasks (menus) or alerts (snackbars, dialogs).
- Keep targets at least 48x48dp even if the visual element is smaller (the page also says 48x48 CSS px). Settings controls keep default target sizes so density can be reverted.

Sources: https://m3.material.io/foundations/layout/grids-spacing/density

## Foldables and postures

- Give folded and unfolded states separate layouts: folded is like a phone (single column, navigation bar); unfolded landscape is like a tablet (two panes, navigation rail).
- Unfolded inner displays: square (1:1) is medium or expanded in both orientations; wide (4:3) reaches expanded in landscape.
- Prefer the split-pane layout (centered spacer) on foldables.
- Folding feature: state FLAT or HALF_OPENED; `occlusionType` NONE or FULL (a hinge hides content); orientation HORIZONTAL or VERTICAL. HALF_OPENED with a horizontal fold is tabletop posture; with a vertical fold it is book posture.
- Don't put important content, text or controls on the fold or hinge; use it as a separator. On dual-screen devices, use tabletop and book layouts even when the state is FLAT.
- Keep dialogs and menus off the fold. Keep important content visible when half opened.
- Tabletop: content on top, controls below (media, video calls, camera viewfinder over the hinge).
- Book: split left and right (e-books as two pages, photography).
- List-detail on fold/unfold: unfold with no selection shows an empty detail; unfold with a selection shows that item; fold with a selection shows the detail.
- Trifolds don't support tabletop or HALF_OPENED.

Sources: https://m3.material.io/foundations/layout/canonical-examples/list-detail, https://developer.android.com/develop/ui/compose/layouts/adaptive/foldables/learn-about-foldables, https://developer.android.com/develop/ui/compose/layouts/adaptive/foldables/make-your-app-fold-aware, https://developer.android.com/develop/ui/compose/layouts/adaptive/foldables/trifolds-and-landscape-foldables

## Bidirectionality (RTL)

Material components use "leading" and "trailing" names, so most mirror automatically. Mirroring flips the layout horizontally; reading starts top right.

Mirror:
- Layout order and alignment, canonical layouts, app bars, toolbars (tool order; the FAB moves left), badge position.
- Navigation rail and expanded rail: always on the leading edge (right in RTL), with mirrored icons.
- Directional icons: back, forward, arrows, send. Help icons in some languages (Urdu, Persian).
- Text field and chip icons: trailing icon is always at the end (left in RTL).
- Linear progress indicators fill from the right (except Hebrew, which stays LTR).
- Linear representations of time; swipe gestures (swipe-to-reveal comes from the opposite side); predictive back.

Don't mirror:
- Media playback controls and media progress: always LTR.
- Circular time: clocks, circular refresh icons, clockwise progress. Clocks turn clockwise; mirror only their buttons and AM/PM placement.
- Circular progress indicators (still clockwise).
- Graphs and charts in Persian and Urdu stay LTR. Hebrew timelines and media controls stay LTR.
- Email addresses: the domain stays right of the username.

Text:
- RTL content needs both RTL alignment and RTL directionality; LTR direction scrambles word order.
- Test text entry, cursor position, punctuation, phone numbers and URLs.

Sources: https://m3.material.io/foundations/layout/bidirectionality-rtl
