# Motion

M3E motion physics (springs, motion schemes, spatial vs effects, speeds), platform status, the web spring-to-curve table, the legacy easing and duration system, and transition patterns. Load it when you animate anything or choose a screen transition. Spring and legacy token values: `../tokens/sys-tokens.md` (Motion sections).

Contents: Motion physics system · Spring tokens · Platform status · Web: springs to curves · Customization levels · Legacy easing and duration · Transitions · Transition patterns · Applying transitions

## Motion physics system

M3E new (May 2025). Physics-based motion replaces the easing-and-duration system for components and in-screen motion.

- A **spring** has three attributes: stiffness, damping, initial velocity. One spring fits many uses (transitions, button effects, gestures). Springs handle gestures, interruptions and retargeting.
- Two preset **motion schemes**:

| Scheme | Feel | Use for |
|---|---|---|
| Expressive | Overshoots and bounces into place | Most products; hero moments and key interactions. Material's opinionated default. |
| Standard | Eases in, minimal bounce | Utilitarian products |

- Use one scheme for most of the product. Swap it only to emphasize key moments.
- The scheme is chosen at product level, not in the token name. Swapping schemes needs no token changes.
- Custom schemes are allowed and still use theming.

Sources: https://m3.material.io/styles/motion/overview/how-it-works

## Spring tokens

Each scheme has 6 tokens: 3 speeds x 2 types. Token example: `md.sys.motion.spring.fast.spatial`. Compose: `MaterialTheme.motionScheme.fastSpatialSpec()` etc.

| Type | Animates | Overshoot |
|---|---|---|
| Spatial | x/y position, rotation, size, rounded corners, shape morph | Yes in expressive (bounces into place) |
| Effects | color, opacity | Never |

| Speed | Spatial example | Effects example |
|---|---|---|
| Fast | small components: switches, buttons | switch handle color |
| Default (most motion) | partial-screen: bottom sheet, expanded nav rail | opacity of content in a nav rail |
| Slow | full-screen animations | full-screen content refresh |

- Rule: small elements fast, large elements slow, everything else default.
- Effects specs have damping 1 in both schemes; expressive spatial specs have damping below 1 (they bounce). Values: `../tokens/sys-tokens.md`.
- Never use a spatial spec for color or alpha.
- Speeds are relative per device: fast is always faster than default and slow, but exact values differ on watch, phone and tablet.
- All component motion is driven by two tokens: expressive fast spatial and expressive fast effects.

Sources: https://m3.material.io/styles/motion/overview/how-it-works · https://m3.material.io/styles/motion/overview/specs

## Platform status

| Platform | Status | How to apply |
|---|---|---|
| Jetpack Compose | Available | Built-in components (21 use physics by default) + spring tokens |
| Android Views (MDC-Android) | Available, not added to components | Spring tokens |
| Web | Compatible | Springs where possible; otherwise the curves below, for animations without interruptions or gestures |
| Flutter | Unavailable | - |

- Compose: `MaterialTheme` defaults to `MotionScheme.standard()`. `MaterialExpressiveTheme` defaults to `MotionScheme.expressive()`.

Sources: https://m3.material.io/styles/motion/overview/specs · https://m3.material.io/styles/motion/overview/how-it-works

## Web: springs to curves

Use as CSS `cubic-bezier(x1, y1, x2, y2)` with the given duration.

| Spring | Curve | Duration |
|---|---|---|
| Expressive fast spatial | 0.42, 1.67, 0.21, 0.90 | 350ms |
| Expressive default spatial | 0.38, 1.21, 0.22, 1.00 | 500ms |
| Expressive slow spatial | 0.39, 1.29, 0.35, 0.98 | 650ms |
| Expressive fast effects | 0.31, 0.94, 0.34, 1.00 | 150ms |
| Expressive default effects | 0.34, 0.80, 0.34, 1.00 | 200ms |
| Expressive slow effects | 0.34, 0.88, 0.34, 1.00 | 300ms |
| Standard fast spatial | 0.27, 1.06, 0.18, 1.00 | 350ms |
| Standard default spatial | 0.27, 1.06, 0.18, 1.00 | 500ms |
| Standard slow spatial | 0.27, 1.06, 0.18, 1.00 | 750ms |
| Standard fast effects | 0.31, 0.94, 0.34, 1.00 | 150ms |
| Standard default effects | 0.34, 0.80, 0.34, 1.00 | 200ms |
| Standard slow effects | 0.34, 0.88, 0.34, 1.00 | 300ms |

- y values above 1 produce the overshoot. Use curves only for animations without interruptions or gestures.

Sources: https://m3.material.io/styles/motion/overview/specs

## Customization levels

1. **Default scheme**: expressive or standard covers all needs. Compose components use the theme scheme.
2. **Custom scheme**: in Compose implement `MotionScheme` and return your own `AnimationSpec` for each of the six specs (e.g. extra-stiff or very soft FAB menu).
3. **Per-element swap**: keep one scheme for the product and use another for one composable, screen or element. In Compose wrap that subtree in `MaterialTheme(motionScheme = MotionScheme.standard())`.

Sources: https://m3.material.io/styles/motion/overview/how-it-works

## Legacy easing and duration

Status: no longer maintained. Products should migrate to springs. Still used for screen transitions and by teams not yet on M3E. The spring composite tokens replace them; the easing, duration and path tokens belong to the legacy system.

Suggested pairs:

| Easing | Duration | Transition |
|---|---|---|
| Emphasized | 500ms | begins and ends on screen |
| Emphasized decelerate | 400ms | enters the screen |
| Emphasized accelerate | 200ms | exits the screen |
| Standard | 300ms | begins and ends on screen |
| Standard decelerate | 250ms | enters the screen |
| Standard accelerate | 200ms | exits the screen |

Curves:

| Token | Android | CSS |
|---|---|---|
| emphasized | `pathInterpolator(M 0,0 C 0.05, 0, 0.133333, 0.06, 0.166666, 0.4 C 0.208333, 0.82, 0.25, 1, 1, 1)` | none; use standard |
| emphasized.decelerate | (0.05, 0.7, 0.1, 1) | `cubic-bezier(0.05, 0.7, 0.1, 1)` |
| emphasized.accelerate | (0.3, 0, 0.8, 0.15) | `cubic-bezier(0.3, 0, 0.8, 0.15)` |
| standard | (0.2, 0, 0, 1) | `cubic-bezier(0.2, 0, 0, 1)` |
| standard.decelerate | (0, 0, 0, 1) | `cubic-bezier(0, 0, 0, 1)` |
| standard.accelerate | (0.3, 0, 1, 1) | `cubic-bezier(0.3, 0, 1, 1)` |

- Compose's internal `MotionTokens.EasingEmphasizedCubicBezier` is (0.2, 0, 0, 1), the same as standard. iOS also has no emphasized curve.
- Durations: short1-4 = 50-200ms, medium1-4 = 250-400ms, long1-4 = 450-600ms, extra-long1-4 = 700-1000ms (50ms or 100ms steps; full list in token file).

Choosing:
- Easing set: emphasized for most transitions; standard for small, quick utility transitions and as the fallback where emphasized is unsupported (iOS, web).
- Easing type: begin and end on screen = emphasized; enter = emphasized decelerate; exit permanently = emphasized accelerate; exit temporarily (can come back, e.g. drawer) = emphasized.
- Duration: scale with the area covered (small 200ms, large 500ms). Exits and collapses are shorter than enters.
- Examples: selection controls 200ms standard; FAB to sheet 400ms emphasized; card to full screen 500ms emphasized; ambient carousel auto-advance 1000ms emphasized. Durations above 600ms are rare and for ambient motion without user input.

Sources: https://m3.material.io/styles/motion/easing-and-duration/applying-easing-duration · https://m3.material.io/styles/motion/easing-and-duration/tokens-specs

## Transitions

Short animations that connect elements or full-screen views. They are the top priority of a motion implementation. M3 transitions still use the legacy easing and duration system; they will move to physics later.

Qualities of a good transition:
- **Follows accessibility settings**: with reduced motion on, use subtle fades instead of slides or scales, and disable parallax and shape morphing.
- **Consistent**: same pattern for the same navigation everywhere.
- **Stable layout**: use skeleton loaders; content must not pop in or shift.
- **No jump cuts** by default. Exception: pure efficiency moments (opening a menu in a productivity app).
- **Coherent spatial model**: keep axes consistent (don't switch carousel orientation between states).
- **Unified direction**: group elements on one primary axis; keep only key elements (hero image) persistent.
- **Clean fades**: fully fade out before fading in. If a cross-fade is needed, keep it short and in the fastest part. Don't slowly fade components over content (don't fade a bottom sheet).
- **Simple style**: no bouncy springs on common transitions.

Sources: https://m3.material.io/styles/motion/transitions/applying-transitions

## Transition patterns

| Pattern | Use for | Commonly with | Motion |
|---|---|---|---|
| Container transform | Element expands to show detail; hero moments; shallow hierarchies | cards, lists, image galleries, search boxes, sheets, FABs, chips | Persistent container (or hero image) morphs from start to end; strongest relationship, most expressive |
| Forward and backward | Consecutive hierarchy levels (inbox -> thread) | lists, cards, buttons, links | Platform default. Android: slide + fade. iOS: parallax slide |
| Lateral | Peers at the same level (tabs, photo album) | tabs, carousels, image galleries | Grouped elements slide in unison, no fade or parallax; hints at swipe |
| Top level | Top-level destinations | navigation bar, rail, drawer | Exiting screen fades out quickly, then entering fades in; no shared elements |
| Enter and exit, within screen | Introduce or remove a component in context | FABs, dialogs, menus, snackbars, time pickers, tooltips | Android: expand/collapse along x or y, away from the nearest edge (top menu grows down, bottom snackbar grows up); avoid scale and z-axis. iOS: scale in, fade out |
| Enter and exit, beyond bounds | Components that slide on/off screen | app bars, banners, nav bar, nav rail, nav drawer, sheets | Android: expand/collapse along an axis while sliding. iOS: slide without shape change. May follow scroll (app bar, nav bar hide) |
| Skeleton loaders | Loading state to loaded UI | any loading content | Subtle pulse from top-left to bottom-right; content fades in quickly on top |

Sources: https://m3.material.io/styles/motion/transitions/transition-patterns

## Applying transitions

- Use container transform for hero moments, not forward/backward (e.g. opening a photo memory).
- Don't use container transform in deep hierarchies or utility navigation; it needs custom implementation and feels excessive when frequent.
- Use platform defaults for forward and backward navigation on Android and iOS.
- Don't use lateral for hierarchical navigation; full-width slides are excessive and imply peers. Don't fade lateral content as it slides.
- Don't use lateral between top-level destinations; the swipe conflicts with carousels and swipeable list items. Use top level.
- Don't use enter and exit for hierarchical screens.
- Enter direction follows location: notifications from the top, nav drawer from the left, sheets and keyboard from the bottom.
- Coplanar side sheets enter at content elevation and shrink the content area.

Sources: https://m3.material.io/styles/motion/transitions/applying-transitions · https://m3.material.io/styles/motion/transitions/transition-patterns
