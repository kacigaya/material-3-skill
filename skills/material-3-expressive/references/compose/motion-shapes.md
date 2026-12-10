# Compose motion and shapes

How to use `MaterialTheme.motionScheme` springs in your own animations, `MaterialShapes`, and shape morphing in Compose `material3` 1.5.0. Load it when you animate anything that is not a stock component, or clip or morph an abstract shape. Spring values: [../tokens/sys-tokens.md](../tokens/sys-tokens.md). Motion design rules: [../styles/motion.md](../styles/motion.md).

Contents: MotionScheme in custom animations · AnimatedVisibility and list items · Shared elements · MaterialShapes · Shape morph · Predictive back · Reduced motion

## MotionScheme in custom animations

`MotionScheme` has six specs; each is a generic `FiniteAnimationSpec<T>` (a spring), so it fits `animate*AsState`, `Animatable.animateTo`, `updateTransition`, `AnimatedVisibility` and `animateItem`.

| Spec | Use for |
|---|---|
| `fastSpatialSpec()` / `defaultSpatialSpec()` / `slowSpatialSpec()` | Position, size, rotation, corner radius, morph progress. Overshoots in `MotionScheme.expressive()`. |
| `fastEffectsSpec()` / `defaultEffectsSpec()` / `slowEffectsSpec()` | Color and alpha. Never overshoots (damping 1.0 in both schemes). |

- Pick speed by distance and size: fast for small parts (icons, thumbs, chips), default for most changes, slow for full-screen or large containers.
- Never use a spatial spec for color or alpha: an overshooting color looks broken.
- Material components already use the scheme. Stock component motion is driven by the fast spatial and fast effects tokens.
- Springs have no fixed duration and retarget smoothly when interrupted. Do not replace them with `tween()` inside a screen. Screen-to-screen transitions can still use duration and easing ([../styles/motion.md](../styles/motion.md)).
- `MotionScheme` is an interface: implement it to return your own specs, or wrap one subtree in `MaterialTheme(motionScheme = MotionScheme.standard())` to calm it.

<!-- snippet: compose-m-selectable-tile -->
```kotlin
@Composable
fun SelectableTile(selected: Boolean, modifier: Modifier = Modifier) {
    val motion = MaterialTheme.motionScheme
    val size by animateDpAsState(if (selected) 120.dp else 96.dp, motion.defaultSpatialSpec(), label = "size")
    val corner by animateDpAsState(if (selected) 48.dp else 16.dp, motion.fastSpatialSpec(), label = "corner")
    val color by animateColorAsState(
        targetValue = if (selected) MaterialTheme.colorScheme.primaryContainer else MaterialTheme.colorScheme.surfaceContainerHigh,
        animationSpec = motion.defaultEffectsSpec(),
        label = "color",
    )
    Box(modifier.size(size).background(color, RoundedCornerShape(corner)))
}
```

Sources: https://m3.material.io/styles/motion/overview/how-it-works · https://m3.material.io/styles/motion/overview/specs · https://developer.android.com/jetpack/androidx/releases/compose-material3

## AnimatedVisibility and list items

Enter and exit: effects spec for the fade, spatial spec for the size change. List items: `Modifier.animateItem` inside `LazyColumn` items, with a key per item.

<!-- snippet: compose-m-visibility-and-items -->
```kotlin
@Composable
fun ExpandableDetails(visible: Boolean, content: @Composable () -> Unit) {
    val motion = MaterialTheme.motionScheme
    AnimatedVisibility(
        visible = visible,
        enter = fadeIn(motion.defaultEffectsSpec()) + expandVertically(motion.defaultSpatialSpec()),
        exit = fadeOut(motion.fastEffectsSpec()) + shrinkVertically(motion.fastSpatialSpec()),
    ) {
        content()
    }
}

@Composable
fun AnimatedTaskList(tasks: List<String>) {
    val motion = MaterialTheme.motionScheme
    androidx.compose.foundation.lazy.LazyColumn {
        items(count = tasks.size, key = { tasks[it] }) { index ->
            ListItem(
                modifier = Modifier.animateItem(
                    fadeInSpec = motion.defaultEffectsSpec(),
                    placementSpec = motion.defaultSpatialSpec(),
                    fadeOutSpec = motion.fastEffectsSpec(),
                ),
            ) { Text(tasks[index]) }
        }
    }
}
```

Sources: https://developer.android.com/develop/ui/compose/animation/shared-elements · https://m3.material.io/styles/motion/overview/how-it-works

## Shared elements

- Wrap the states in `SharedTransitionLayout` and an `AnimatedContent` (or `AnimatedVisibility`, `NavHost`). Mark matching content with `Modifier.sharedElement(rememberSharedContentState(key), animatedVisibilityScope)`.
- Same content in both states (hero image): `sharedElement`. Visually different content in the same area (container transform, text with style changes): `sharedBounds`.
- Use a data class key, not a string. Keep the modifier order the same on both sides; put size modifiers after the shared element modifier.
- Not supported: content inside `Dialog` or `ModalBottomSheet` (View interop), automatic `ContentScale` animation, automatic shape-clip animation. For a shape change use `sharedBounds` with `clipInOverlayDuringTransition = OverlayClip(shape)`.
- To make the bounds follow the theme springs, pass `boundsTransform`:

```kotlin-fragment
val motion = MaterialTheme.motionScheme
Modifier.sharedElement(
    sharedContentState = rememberSharedContentState(key = PhotoKey(id)),
    animatedVisibilityScope = animatedVisibilityScope,
    boundsTransform = BoundsTransform { _, _ -> motion.defaultSpatialSpec() },
)
```

Sources: https://developer.android.com/develop/ui/compose/animation/shared-elements

## MaterialShapes

`MaterialShapes` (35 normalized `RoundedPolygon`s), `RoundedPolygon.toShape(startAngle = 0)` (a remembered `Shape`, `@Composable`), `RoundedPolygon.toPath()` and `Morph.toPath(progress)` are still `@ExperimentalMaterial3ExpressiveApi` in 1.5.0. Opt in per function or with `@file:OptIn(ExperimentalMaterial3ExpressiveApi::class)`.

`Circle` `Square` `Slanted` `Arch` `Fan` `Arrow` `SemiCircle` `Oval` `Pill` `Triangle` `Diamond` `ClamShell` `Pentagon` `Gem` `Sunny` `VerySunny` `Cookie4Sided` `Cookie6Sided` `Cookie7Sided` `Cookie9Sided` `Cookie12Sided` `Ghostish` `Clover4Leaf` `Clover8Leaf` `Burst` `SoftBurst` `Boom` `SoftBoom` `Flower` `Puffy` `PuffyDiamond` `PixelCircle` `PixelTriangle` `Bun` `Heart`. No other names exist.

- Use abstract shapes sparingly: imagery, avatars, decorative UI, selection indicators. A shape without clear meaning adds clutter.
- Do not put abstract shapes on text-heavy containers. Do not use large or full corners on information-dense components such as cards.
- Nested corners: inner radius = outer radius - padding.
- A custom polygon (`RoundedPolygon(numVertices, rounding = CornerRounding(…))` from graphics-shapes) is yours, not a Material shape.

<!-- snippet: compose-m-material-shapes -->
```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun CookieAvatar(photo: androidx.compose.ui.graphics.painter.Painter, description: String?) {
    val cookie = MaterialShapes.Cookie9Sided.toShape()
    Image(
        painter = photo,
        contentDescription = description,
        contentScale = androidx.compose.ui.layout.ContentScale.Crop,
        modifier = Modifier.size(72.dp).graphicsLayer {
            shape = cookie
            clip = true
        },
    )
}
```

`Modifier.clip(cookie)` (from `androidx.compose.ui.draw`) does the same.

Sources: https://m3.material.io/styles/shape/overview-principles · https://developer.android.com/jetpack/androidx/releases/compose-material3

## Shape morph

- Morph to communicate a change: a selection, an action in progress, a state change. Morphs should respond to interaction (tap, swipe, scroll, release, long press).
- Built-in morphs: button and icon button press shapes, standard button groups, toggle buttons, `LoadingIndicator`, the FAB menu toggle. Prefer them to custom morphs.
- Custom morph: build `androidx.graphics.shapes.Morph(start, end)` once with `remember`, animate a 0..1 progress with a spatial spec, and draw `Morph.toPath(progress)` scaled to the layout. Similar shapes (Circle and Cookie9Sided, Square and Cookie4Sided) morph most smoothly.
- `graphics-shapes`: `material3` 1.5.0 brings 1.0.1; the latest is 1.1.0 ([setup-theme.md](setup-theme.md#gradle-and-version-check)).

<!-- snippet: compose-m-morph -->
```kotlin
class MorphShape(private val morph: androidx.graphics.shapes.Morph, private val progress: Float) : Shape {
    @OptIn(ExperimentalMaterial3ExpressiveApi::class)
    override fun createOutline(
        size: androidx.compose.ui.geometry.Size,
        layoutDirection: LayoutDirection,
        density: Density,
    ): Outline {
        val path = morph.toPath(progress = progress, path = Path())
        path.transform(Matrix().apply { scale(x = size.width, y = size.height) })
        return Outline.Generic(path)
    }
}

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun MorphOnTap() {
    var selected by remember { mutableStateOf(false) }
    val morph = remember { androidx.graphics.shapes.Morph(MaterialShapes.Circle, MaterialShapes.Cookie9Sided) }
    val progress by animateFloatAsState(
        targetValue = if (selected) 1f else 0f,
        animationSpec = MaterialTheme.motionScheme.defaultSpatialSpec(),
        label = "morph",
    )
    Box(
        Modifier
            .size(96.dp)
            .background(MaterialTheme.colorScheme.primary, MorphShape(morph, progress))
            .clickable { selected = !selected },
    )
}
```

For a continuous spin and morph (like `LoadingIndicator`), animate progress with `rememberInfiniteTransition` and rotate with `graphicsLayer { rotationZ = … }`. A spatial spring can push progress slightly past 0 or 1 (the bounce); clamp with `coerceIn(0f, 1f)` if the shape must not overshoot.

Sources: https://m3.material.io/styles/shape/shape-morph · https://m3.material.io/styles/shape/overview-principles

## Predictive back

- Built in (1.5.0): `ModalBottomSheet`, `ModalWideNavigationRail` (with `hideOnCollapse = true`), the `ModalDrawerSheet(drawerState)` overload (back handling on all versions, predictive animation on Android 14+), and the expanded search bars. The `ModalDrawerSheet` overload without `drawerState` does not handle back.
- Screen transitions: 1.6.0-alpha01 adds `HorizontalSharedAxisNavigationTransitions` and `FadeThroughNavigationTransitions` with predictive back. They are not in 1.5.0.

Sources: https://developer.android.com/develop/ui/compose/components/navigation-rail · https://developer.android.com/jetpack/androidx/releases/compose-material3

## Reduced motion

- When the user turns on reduced motion, use subtle fades instead of large slides or scales, and turn off decorative effects such as parallax and shape morphing.
- Never show state by motion alone; pair it with color, shape or text.

Sources: https://m3.material.io/styles/motion/transitions/applying-transitions · https://m3.material.io/styles/shape/shape-morph
