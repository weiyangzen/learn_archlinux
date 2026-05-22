# Group Research Trace: group-000624-0ac41e5ba63e

## Scope
Worker slot `41` reviewed four source files under `sources/base-system/attr/tools/`:
- build wiring (`Makemodule.am`)
- legacy `attr` CLI implementation (`attr.c`)
- Linux EA read/dump CLI (`getfattr.c`)
- Linux EA set/remove/restore CLI (`setfattr.c`)

## Group Summary
This group defines and implements the userland command-line surface for the `attr` package tools. `Makemodule.am` declares three binaries and shared link inputs (`libattr`, `libmisc`, i18n). `attr.c` provides single-path set/get/remove/list operations through libattr’s attribute API with namespace and symlink flags. `getfattr.c` and `setfattr.c` provide the richer Linux extended-attribute workflow: recursive traversal, regex filtering, deterministic listing order, explicit encoding/decoding conventions (`text`, `0x` hex, `0s` base64), and dump/restore compatibility. Across tools, localization hooks and shared helper utilities from `misc.h` are central integration points.

## Noted Cross-File Risks
- Multiple tools depend on static reusable buffers in helpers, making implementations intentionally non-reentrant.
- Defaults (e.g., `getfattr` matching only `^user\.`) can surprise operators unless overridden.
- Restore/dump round-trip is powerful but can be sensitive to encoding correctness and limited error context in malformed streams.
- Deprecated API usage in `attr.c` suggests potential long-term maintenance pressure.

## Per-File Research Docs
- `Docs/researches/sources/base-system/attr/tools/Makemodule.am_research.md`
- `Docs/researches/sources/base-system/attr/tools/attr.c_research.md`
- `Docs/researches/sources/base-system/attr/tools/getfattr.c_research.md`
- `Docs/researches/sources/base-system/attr/tools/setfattr.c_research.md`
