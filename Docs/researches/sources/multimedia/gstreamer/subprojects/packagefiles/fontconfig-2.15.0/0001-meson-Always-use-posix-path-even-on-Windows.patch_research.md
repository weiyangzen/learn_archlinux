# Research: sources/multimedia/gstreamer/subprojects/packagefiles/fontconfig-2.15.0/0001-meson-Always-use-posix-path-even-on-Windows.patch

Source group: `group-025317-e1accac2a3f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/packagefiles/fontconfig-2.15.0/0001-meson-Always-use-posix-path-even-on-Windows.patch`

### Purpose
Patch adjusts Fontconfig’s Meson test build definitions so path macros passed via `c_args` are normalized to POSIX form (`/`) even on Windows. This prevents C compiler string-literal escape parsing failures when Windows backslashes appear in `-D...="C:\Users\..."`.

### Important symbols / configuration touched
- `fsmod = import('fs')`
- `fsmod.as_posix(...)`
- `meson.current_source_dir()`
- `join_paths(...)`
- Macro args changed:
  - `-DSRCDIR="..."`
  - `-DFONTFILE="..."`
- File edited in patch payload: `test/meson.build`

### Dependencies
- Meson `fs` module support for `as_posix`.
- Existing test source files that consume `SRCDIR` / `FONTFILE` macros:
  - `test-bz89617.c`
  - `test-bz106632.c`
- Build environment where path quoting/escaping matters (notably MSYS2/MinGW on Windows).

### Integration role in repo
This is a downstream packagefile patch in GStreamer’s vendored Fontconfig area. It hardens cross-platform test compilation in subproject builds, specifically fixing CI/local builds that place sources under Windows-style paths (e.g., `C:\Users\...`).

### Risks / edge cases
- Assumes POSIX-style paths are accepted by toolchain/runtime on Windows in this context (generally true for MSYS2/MinGW, but less certain for non-MSYS native environments).
- Scope is limited to two macro definitions in test targets; other path macro uses elsewhere could still carry backslash-escape risk.
- Patch is tied to Meson behavior/APIs present at this package version; upstream drift could make hunk offsets stale during rebases.

### Study notes
- Root failure mode is C escape interpretation (`\U`, `\A`, etc.) inside macro-expanded string literals.
- The change is minimal and targeted: path normalization at build-definition time instead of modifying C test code.
- Commit metadata indicates it was created to fix MSYS2 builds under user-home paths on Windows (`C:\Users\...`).

