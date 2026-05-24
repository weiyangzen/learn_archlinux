# Research: sources/base-system/zstd/contrib/cleanTabs

Source group: `group-009552-f2f038c6aa9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/zstd/contrib/cleanTabs`

**Purpose**
- Small maintenance script to normalize indentation by replacing tab characters with four spaces across selected Zstd source trees (`lib`, `programs`, `tests`, local contrib C++ files, `examples`, `zlibWrapper`).

**Important symbols / configuration**
- Shebang: `#!/bin/sh`
- Core command:  
  `sed -i '' $'s/\t/    /g' ...`
- Key behavior:
  - `s/\t/    /g`: global tab-to-spaces replacement.
  - `-i ''`: in-place edit with no backup suffix (BSD/macOS `sed` style).
  - Target set defined by glob patterns over `*.h`, `*.c`, `*.cpp`.

**Dependencies**
- Requires `sed` supporting BSD-style `-i ''`.
- Uses shell features that may not be POSIX-`sh` portable (`$'...'`, `**`, `{}` brace expansion), depending on actual `/bin/sh` implementation and shell options (e.g., globstar).

**Integration role**
- Developer tooling only; not part of runtime or library logic.
- Likely intended as a manual cleanup helper in contrib workflows before commits/formatting passes.

**Risks**
- Portability mismatch:
  - GNU `sed` typically expects `-i''`/`-i` differently.
  - `/bin/sh` may not expand `$'...'`, `**`, or braces.
- Broad in-place rewrite can create large diffs and potentially alter intended tab usage in edge cases.
- Silent no-op or partial application if globs do not expand as expected.

**Study notes**
- If reused in Linux CI/dev environments, verify shell and `sed` compatibility first.
- Consider safer/portable variants (explicit `bash` shebang, portable `sed` flags, controlled file lists via `find`) if this script becomes part of automated tooling.

