import datetime, re, sys, pathlib, subprocess
sys.path.insert(0, str(pathlib.Path(__file__).parent))
src, out, version = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
txt = subprocess.run([sys.executable, "-I", str(pathlib.Path(__file__).parent / "tokens.py"), str(src)], capture_output=True, text=True, check=True).stdout
sets = {}
for block in txt.strip().split("\n### "):
    name, _, body = block.lstrip("# ").partition("\n")
    sets[name.strip()] = body.strip()
families = {
 "actions": r"^(Button|BaselineButton|Filled(Button|TonalButton)$|TonalButton|OutlinedButton|ElevatedButton|TextButton|ConnectedButtonGroup|ButtonGroup|IconButton|(XSmall|Small|Medium|Large|XLarge)IconButton|FilledIconButton|FilledTonalIconButton|OutlinedIconButton|SplitButton|Fab|ExtendedFab)",
 "navigation": r"^(AppBar|BottomAppBar|DockedToolbar|FloatingToolbar|NavigationBar|NavigationRail|NavigationDrawer|PrimaryNavigationTab|SecondaryNavigationTab|SearchBar|SearchView|OutlinedSegmentedButton)",
 "containment": r"^(ElevatedCard|FilledCard|OutlinedCard|Dialog|Divider|DragHandle|SheetBottom|Scrim|List|ExpandedList|ReorderList|RevealList|Menu|StandardMenu|SegmentedMenu|VibrantMenu)",
 "communication": r"^(Badge|Snackbar|PlainTooltip|RichTooltip|ProgressIndicator|CircularProgressIndicator|LinearProgressIndicator|LoadingIndicator)",
 "inputs": r"^(Checkbox|RadioButton|Switch|Slider|FilledTextField|OutlinedTextField|FilledAutocomplete|OutlinedAutocomplete|AssistChip|Chips|FilterChip|InputChip|SuggestionChip|DatePickerModal|DateInputModal|TimePicker|TimeInput)",
}
skip = {"ColorSchemeKey","MotionSchemeKey","ShapeKey","TypographyKey","Typography"}
sysnames = {"Palette","ColorLight","ColorDark","TypeScale","Typeface","Shape","Elevation","State","Motion","ExpressiveMotion","StandardMotion"}
used = set(skip) | sysnames
HEAD = (f"Generated from `androidx.compose.material3:material3-android:{version}` sources (`tokens/*Tokens.kt`, Google Maven, checked {datetime.date.today().isoformat()}). "
        "These are the values Compose ships; m3.material.io token tables use the same names with the `md.comp.*` prefix.\n\n"
        "Legend: `colorScheme role` (lowerCamel = `MaterialTheme.colorScheme.*`), `shape.Corner*` = shape scale, `type.*` = type scale style, `LevelN(dp)` = elevation, opacities are 0..1.\n")
groups = {}
for fam, rx in families.items():
    groups[fam] = sorted(n for n in sets if re.match(rx, n) and n not in used)
    used.update(groups[fam])
left = sorted(set(sets) - used)
if left:
    sys.exit(f"token sets with no family, add them to `families` in {__file__}: {', '.join(left)}")
for fam, names in groups.items():
    with open(out / f"component-tokens-{fam}.md", "w") as f:
        f.write(f"# Component tokens: {fam}\n\n{HEAD}\nSets: {', '.join(names)}\n")
        for n in names:
            f.write(f"\n## {n}\n{sets[n]}\n")
