import pathlib, re, sys
root = pathlib.Path(sys.argv[1])
out = pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
for old in out.glob("*.kt"):
    old.unlink()
header = """@file:Suppress("unused", "UNUSED_PARAMETER", "UNUSED_VARIABLE")
package snippets.{pkg}

import androidx.compose.animation.*
import androidx.compose.animation.core.*
import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.*
import androidx.compose.foundation.shape.*
import androidx.compose.foundation.text.input.*
import androidx.compose.material.icons.*
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.*
import androidx.compose.ui.draw.*
import androidx.compose.ui.geometry.*
import androidx.compose.ui.graphics.*
import androidx.compose.ui.graphics.vector.*
import androidx.compose.ui.platform.*
import androidx.compose.ui.semantics.*
import androidx.compose.ui.text.*
import androidx.compose.ui.text.font.*
import androidx.compose.ui.text.style.*
import androidx.compose.runtime.saveable.*
import androidx.compose.ui.unit.*

"""
pat = re.compile(r"<!-- snippet: ([a-z0-9-]+) -->\s*\n```kotlin\n(.*?)```", re.S)
names = set()
count = 0
for md in sorted(root.rglob("*.md")):
    for name, code in pat.findall(md.read_text()):
        if name in names:
            sys.exit(f"duplicate snippet name {name} in {md}")
        names.add(name)
        pkg = name.replace("-", "_")
        imports = [l for l in code.splitlines() if l.startswith("import ")]
        body = "\n".join(l for l in code.splitlines() if not l.startswith("import "))
        text = header.format(pkg=pkg) + "\n".join(imports) + "\n\n" + body + "\n"
        (out / f"{pkg}.kt").write_text(text)
        count += 1
print(f"{count} snippets from {root}")
