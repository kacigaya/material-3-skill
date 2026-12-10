#!/usr/bin/env bash
set -euo pipefail
version="${1:?usage: regenerate_tokens.sh <material3-version>}"
root="$(cd "$(dirname "$0")/.." && pwd)"
out="$root/skills/material-3-expressive/references/tokens"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
curl -fsSL -o "$work/m3.jar" "https://dl.google.com/android/maven2/androidx/compose/material3/material3-android/$version/material3-android-$version-sources.jar"
mkdir "$work/src" && (cd "$work/src" && unzip -q ../m3.jar)
tokens="$work/src/commonMain/androidx/compose/material3/tokens"
python3 -I "$root/tools/gen_tokens.py" "$tokens" "$out" "$version"
python3 -I "$root/tools/gen_sys.py" "$tokens" > "$work/sys.md"
python3 -I - "$out/sys-tokens.md" "$work/sys.md" "$version" <<'PY'
import datetime, re, sys
path, body, version = sys.argv[1], open(sys.argv[2]).read(), sys.argv[3]
head = open(path).read().split("\n## ", 1)[0]
head = re.sub(r"material3-android:[^`]+`", f"material3-android:{version}`", head)
head = re.sub(r"checked \d{4}-\d{2}-\d{2}", f"checked {datetime.date.today().isoformat()}", head)
open(path, "w").write(head.rstrip("\n") + "\n\n" + body)
PY
echo "tokens regenerated from material3 $version; check the 'Spec vs Compose' note in sys-tokens.md"
