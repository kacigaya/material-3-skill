# System tokens

Generated from `androidx.compose.material3:material3-android:1.5.0` sources (`tokens/*Tokens.kt`, Google Maven, checked 2026-12-10). Spec meaning of each token: `../styles/`. Web token names: `md.sys.<group>.<name>` -> CSS `--md-sys-<group>-<name>`.

Spec vs Compose 1.5.0: the M3 type scale spec uses tracking -0.25 for displayLarge and displayLargeEmphasized, 0.15 for titleMedium, 0.25 for bodyMedium and 0.5 for bodyLargeEmphasized. Compose 1.5.0 ships the values in the table below; 1.6.0-alpha02 changes them to the spec values (https://developer.android.com/jetpack/androidx/releases/compose-material3#1.6.0-alpha02). For web and design files use the spec values.

## Type scale (`md.sys.typescale.*`, `MaterialTheme.typography.*`)

Brand and Plain typefaces are both `FontFamily.SansSerif` (Roboto on Android) in Compose; on the web the spec uses Roboto / Roboto Flex. Emphasized styles keep size, line height and tracking of the baseline style unless the Emphasized column says otherwise.

| Style | Face | Size/Line (sp) | Tracking (sp) | Weight | Emphasized weight |
|---|---|---|---|---|---|
| displayLarge | Brand | 57/64 | -0.2 | 400 | 500 (Tracking 0sp) |
| displayMedium | Brand | 45/52 | 0 | 400 | 500 |
| displaySmall | Brand | 36/44 | 0 | 400 | 500 |
| headlineLarge | Brand | 32/40 | 0 | 400 | 500 |
| headlineMedium | Brand | 28/36 | 0 | 400 | 500 |
| headlineSmall | Brand | 24/32 | 0 | 400 | 500 |
| titleLarge | Brand | 22/28 | 0 | 400 | 500 |
| titleMedium | Plain | 16/24 | 0.2 | 500 | 700 (Tracking 0.15sp) |
| titleSmall | Plain | 14/20 | 0.1 | 500 | 700 |
| bodyLarge | Plain | 16/24 | 0.5 | 400 | 500 (Tracking 0.15sp) |
| bodyMedium | Plain | 14/20 | 0.2 | 400 | 500 (Tracking 0.25sp) |
| bodySmall | Plain | 12/16 | 0.4 | 400 | 500 |
| labelLarge | Plain | 14/20 | 0.1 | 500 | 700 |
| labelMedium | Plain | 12/16 | 0.5 | 500 | 700 |
| labelSmall | Plain | 11/16 | 0.5 | 500 | 700 |

## Color scheme: baseline roles to tones (`ColorLightTokens` / `ColorDarkTokens`)

Tone values come from the baseline palette below (seed #6750A4). The same role-to-tone mapping is what dynamic and custom schemes use (standard contrast).

| Role | Light tone | Light hex | Dark tone | Dark hex |
|---|---|---|---|---|
| background | Neutral98 | #FEF7FF | Neutral6 | #141218 |
| error | Error40 | #B3261E | Error80 | #F2B8B5 |
| errorContainer | Error90 | #F9DEDC | Error30 | #8C1D18 |
| inverseOnSurface | Neutral95 | #F5EFF7 | Neutral20 | #322F35 |
| inversePrimary | Primary80 | #D0BCFF | Primary40 | #6750A4 |
| inverseSurface | Neutral20 | #322F35 | Neutral90 | #E6E0E9 |
| onBackground | Neutral10 | #1D1B20 | Neutral90 | #E6E0E9 |
| onError | Error100 | #FFFFFF | Error20 | #601410 |
| onErrorContainer | Error10 | #410E0B | Error90 | #F9DEDC |
| onPrimary | Primary100 | #FFFFFF | Primary20 | #381E72 |
| onPrimaryContainer | Primary10 | #21005D | Primary90 | #EADDFF |
| onPrimaryFixed | Primary10 | #21005D | Primary10 | #21005D |
| onPrimaryFixedVariant | Primary30 | #4F378B | Primary30 | #4F378B |
| onSecondary | Secondary100 | #FFFFFF | Secondary20 | #332D41 |
| onSecondaryContainer | Secondary10 | #1D192B | Secondary90 | #E8DEF8 |
| onSecondaryFixed | Secondary10 | #1D192B | Secondary10 | #1D192B |
| onSecondaryFixedVariant | Secondary30 | #4A4458 | Secondary30 | #4A4458 |
| onSurface | Neutral10 | #1D1B20 | Neutral90 | #E6E0E9 |
| onSurfaceVariant | NeutralVariant30 | #49454F | NeutralVariant80 | #CAC4D0 |
| onTertiary | Tertiary100 | #FFFFFF | Tertiary20 | #492532 |
| onTertiaryContainer | Tertiary10 | #31111D | Tertiary90 | #FFD8E4 |
| onTertiaryFixed | Tertiary10 | #31111D | Tertiary10 | #31111D |
| onTertiaryFixedVariant | Tertiary30 | #633B48 | Tertiary30 | #633B48 |
| outline | NeutralVariant50 | #79747E | NeutralVariant60 | #938F99 |
| outlineVariant | NeutralVariant80 | #CAC4D0 | NeutralVariant30 | #49454F |
| primary | Primary40 | #6750A4 | Primary80 | #D0BCFF |
| primaryContainer | Primary90 | #EADDFF | Primary30 | #4F378B |
| primaryFixed | Primary90 | #EADDFF | Primary90 | #EADDFF |
| primaryFixedDim | Primary80 | #D0BCFF | Primary80 | #D0BCFF |
| scrim | Neutral0 | #000000 | Neutral0 | #000000 |
| secondary | Secondary40 | #625B71 | Secondary80 | #CCC2DC |
| secondaryContainer | Secondary90 | #E8DEF8 | Secondary30 | #4A4458 |
| secondaryFixed | Secondary90 | #E8DEF8 | Secondary90 | #E8DEF8 |
| secondaryFixedDim | Secondary80 | #CCC2DC | Secondary80 | #CCC2DC |
| surface | Neutral98 | #FEF7FF | Neutral6 | #141218 |
| surfaceBright | Neutral98 | #FEF7FF | Neutral24 | #3B383E |
| surfaceContainer | Neutral94 | #F3EDF7 | Neutral12 | #211F26 |
| surfaceContainerHigh | Neutral92 | #ECE6F0 | Neutral17 | #2B2930 |
| surfaceContainerHighest | Neutral90 | #E6E0E9 | Neutral22 | #36343B |
| surfaceContainerLow | Neutral96 | #F7F2FA | Neutral10 | #1D1B20 |
| surfaceContainerLowest | Neutral100 | #FFFFFF | Neutral4 | #0F0D13 |
| surfaceDim | Neutral87 | #DED8E1 | Neutral6 | #141218 |
| surfaceTint | Primary | Primary | Primary | Primary |
| surfaceVariant | NeutralVariant90 | #E7E0EC | NeutralVariant30 | #49454F |
| tertiary | Tertiary40 | #7D5260 | Tertiary80 | #EFB8C8 |
| tertiaryContainer | Tertiary90 | #FFD8E4 | Tertiary30 | #633B48 |
| tertiaryFixed | Tertiary90 | #FFD8E4 | Tertiary90 | #FFD8E4 |
| tertiaryFixedDim | Tertiary80 | #EFB8C8 | Tertiary80 | #EFB8C8 |

## Baseline tonal palettes (`PaletteTokens`)

- **Error**: 0 #000000, 10 #410E0B, 20 #601410, 30 #8C1D18, 40 #B3261E, 50 #DC362E, 60 #E46962, 70 #EC928E, 80 #F2B8B5, 90 #F9DEDC, 95 #FCEEEE, 99 #FFFBF9, 100 #FFFFFF
- **Neutral**: 0 #000000, 4 #0F0D13, 6 #141218, 10 #1D1B20, 12 #211F26, 17 #2B2930, 20 #322F35, 22 #36343B, 24 #3B383E, 30 #48464C, 40 #605D64, 50 #79767D, 60 #938F96, 70 #AEA9B1, 80 #CAC5CD, 87 #DED8E1, 90 #E6E0E9, 92 #ECE6F0, 94 #F3EDF7, 95 #F5EFF7, 96 #F7F2FA, 98 #FEF7FF, 99 #FFFBFF, 100 #FFFFFF
- **NeutralVariant**: 0 #000000, 10 #1D1A22, 20 #322F37, 30 #49454F, 40 #605D66, 50 #79747E, 60 #938F99, 70 #AEA9B4, 80 #CAC4D0, 90 #E7E0EC, 95 #F5EEFA, 99 #FFFBFE, 100 #FFFFFF
- **Primary**: 0 #000000, 10 #21005D, 20 #381E72, 30 #4F378B, 40 #6750A4, 50 #7F67BE, 60 #9A82DB, 70 #B69DF8, 80 #D0BCFF, 90 #EADDFF, 95 #F6EDFF, 99 #FFFBFE, 100 #FFFFFF
- **Secondary**: 0 #000000, 10 #1D192B, 20 #332D41, 30 #4A4458, 40 #625B71, 50 #7A7289, 60 #958DA5, 70 #B0A7C0, 80 #CCC2DC, 90 #E8DEF8, 95 #F6EDFF, 99 #FFFBFE, 100 #FFFFFF
- **Tertiary**: 0 #000000, 10 #31111D, 20 #492532, 30 #633B48, 40 #7D5260, 50 #986977, 60 #B58392, 70 #D29DAC, 80 #EFB8C8, 90 #FFD8E4, 95 #FFECF1, 99 #FFFBFA, 100 #FFFFFF

## Shape scale (`md.sys.shape.corner.*`, `MaterialTheme.shapes.*`)

ExtraExtraLarge Rounded(48dp); ExtraLarge Rounded(28dp); ExtraLargeIncreased Rounded(32dp); ExtraLargeTop Rounded( topStart = 28dp, topEnd = 28dp, bottomEnd = 0dp, bottomStart = 0dp, ); ExtraSmall Rounded(4dp); ExtraSmallTop Rounded( topStart = 4dp, topEnd = 4dp, bottomEnd = 0dp, bottomStart = 0dp, ); Full CircleShape; Large Rounded(16dp); LargeEnd Rounded( topStart = 0dp, topEnd = 16dp, bottomEnd = 16dp, bottomStart = 0dp, ); LargeIncreased Rounded(20dp); LargeStart Rounded( topStart = 16dp, topEnd = 0dp, bottomEnd = 0dp, bottomStart = 16dp, ); LargeTop Rounded( topStart = 16dp, topEnd = 16dp, bottomEnd = 0dp, bottomStart = 0dp, ); Medium Rounded(12dp); None RectangleShape; Small Rounded(8dp)

## Elevation (`md.sys.elevation.level*`)

Level0 0dp; Level1 1dp; Level2 3dp; Level3 6dp; Level4 8dp; Level5 12dp

## State layer opacity (`md.sys.state.*`)

DraggedStateLayerOpacity 0.16; FocusStateLayerOpacity 0.1; HoverStateLayerOpacity 0.08; PressedStateLayerOpacity 0.1. Disabled content uses 0.38 opacity, disabled containers 0.12 (component tokens `Disabled*Opacity`).

## Motion: springs (`md.sys.motion.spring.*`, `MaterialTheme.motionScheme.*Spec()`)

| Spec | Expressive damping / stiffness | Standard damping / stiffness |
|---|---|---|
| fastSpatialSpec | 0.6 / 800 | 0.9 / 1400 |
| fastEffectsSpec | 1 / 3800 | 1 / 3800 |
| defaultSpatialSpec | 0.8 / 380 | 0.9 / 700 |
| defaultEffectsSpec | 1 / 1600 | 1 / 1600 |
| slowSpatialSpec | 0.8 / 200 | 0.9 / 300 |
| slowEffectsSpec | 1 / 800 | 1 / 800 |

## Motion: legacy easing and duration (`md.sys.motion.easing.*`, `md.sys.motion.duration.*`)

Durations (ms): ExtraLong1 700; ExtraLong2 800; ExtraLong3 900; ExtraLong4 1000; Long1 450; Long2 500; Long3 550; Long4 600; Medium1 250; Medium2 300; Medium3 350; Medium4 400; Short1 50; Short2 100; Short3 150; Short4 200

Easing (cubic-bezier): Emphasized (0.2, 0, 0, 1); EmphasizedAccelerate (0.3, 0, 0.8, 0.15); EmphasizedDecelerate (0.05, 0.7, 0.1, 1); Legacy (0.4, 0, 0.2, 1); LegacyAccelerate (0.4, 0, 1, 1); LegacyDecelerate (0, 0, 0.2, 1); Linear (0, 0, 1, 1); Standard (0.2, 0, 0, 1); StandardAccelerate (0.3, 0, 1, 1); StandardDecelerate (0, 0, 0, 1)
