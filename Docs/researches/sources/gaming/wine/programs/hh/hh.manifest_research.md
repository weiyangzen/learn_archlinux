# Research: sources/gaming/wine/programs/hh/hh.manifest

Source group: `group-020368-dc7b082ddb00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/hh/Makefile.in`
- **Purpose:** Build script fragment for Wine’s `hh.exe` program.
- **Important symbols/config:**
  - `MODULE = hh.exe` defines output module name.
  - `EXTRADLLFLAGS = -mwindows` selects Windows GUI subsystem (no console entrypoint behavior).
  - `SOURCES` includes `hh.rc`, `main.c`, `winhelp.svg`.
- **Dependencies:** Wine build system rules; resource and C compilation toolchain.
- **Integration role:** Registers `hh` as a tiny executable in Wine’s `programs/hh` tree.
- **Risks:** `winhelp.svg` is listed but conversion steps are implicit (not visible here), so icon-generation behavior depends on external build rules.
- **Study notes:** Trace global Wine make rules to confirm how `winhelp.svg` becomes `winhelp.ico`.

## `sources/gaming/wine/programs/hh/hh.manifest`
- **Purpose:** Embedded application manifest for `hh.exe`.
- **Important symbols/config:**
  - `assemblyIdentity name="Wine.HelpViewer" version="0.0.0.0"`.
  - `<dpiAware>true</dpiAware>` (legacy DPI-awareness declaration).
- **Dependencies:** Windows manifest loader/runtime behavior.
- **Integration role:** Injected as RT_MANIFEST resource (via `hh.rc`) to control process DPI behavior.
- **Risks:** Uses older DPI schema (`dpiAware`) rather than newer per-monitor-v2 declarations.
- **Study notes:** Compare with other Wine executables for consistency of DPI policy.

## `sources/gaming/wine/programs/hh/hh.rc`
- **Purpose:** Resource script for `hh.exe`.
- **Important symbols/config:**
  - `101 ICON winhelp.ico` sets app icon resource.
  - `1 RT_MANIFEST hh.manifest` embeds app manifest.
  - `@makedep` comments declare build-time dependency tracking for icon/manifest files.
- **Dependencies:** `winuser.h`, resource compiler, `winhelp.ico`, `hh.manifest`.
- **Integration role:** Binds visual identity + runtime manifest into final PE resources.
- **Risks:** If `winhelp.ico` generation drifts from `winhelp.svg`, resource can become stale.
- **Study notes:** Resource IDs (`101`, `1`) should be checked against any hardcoded loader assumptions.

## `sources/gaming/wine/programs/hh/main.c`
- **Purpose:** Thin launcher that forwards execution to `hhctrl.ocx`.
- **Important symbols/config:**
  - `typedef int WINAPI DOWINMAIN(HMODULE hMod, LPSTR cmdline);`
  - `WinMain(...)` loads `"hhctrl.ocx"`, resolves `"doWinMain"`, then calls it.
- **Dependencies:** `windows.h`, runtime availability of `hhctrl.ocx` export `doWinMain`.
- **Integration role:** Keeps `hh.exe` minimal; actual help-viewer behavior lives in the OCX module.
- **Risks:**
  - No null checks on `LoadLibraryA` or `GetProcAddress` -> potential crash on failure.
  - No fallback/error reporting path.
  - Signature/export contract is fragile if `hhctrl.ocx` changes.
- **Study notes:** Next critical file is `hhctrl.ocx` implementation/export definition to validate calling contract and error handling expectations.

## `sources/gaming/wine/programs/hh/winhelp.ico`
- **Purpose:** Binary icon bundle used by `hh.rc`.
- **Important symbols/config:** Multi-image ICO payload (appears to include multiple sizes/bit depths; embedded PNG data is present in the blob).
- **Dependencies:** Windows icon resource format consumers; resource compiler.
- **Integration role:** Provides runtime app icon for shell/taskbar/resource metadata.
- **Risks:**
  - Binary asset is hard to diff/review.
  - Easy for source-of-truth drift versus `winhelp.svg`.
- **Study notes:** Prefer regenerating from SVG in a reproducible pipeline when updating visuals.

## `sources/gaming/wine/programs/hh/winhelp.svg`
- **Purpose:** Vector/source artwork for Help Viewer icon family.
- **Important symbols/config:**
  - Inkscape-authored SVG with extensive `defs` (gradients, filters).
  - Contains embedded raster layers (`<image ... data:image/png;base64,...>`) for specific size/depth variants.
  - Includes grouped vector compositions and placeholder rects with IDs like `icon:16-8`, `icon:48-32`, `icon:256-32`.
- **Dependencies:** SVG tooling (likely Inkscape or project-specific conversion scripts) for generating ICO assets.
- **Integration role:** Design-time icon source feeding packaged icon resources.
- **Risks:**
  - Large, duplicated definitions increase maintenance complexity.
  - Embedded base64 rasters reduce editability and can hinder deterministic output across tool versions.
- **Study notes:** Identify canonical generation command/tool version used by Wine to avoid accidental visual regressions.

