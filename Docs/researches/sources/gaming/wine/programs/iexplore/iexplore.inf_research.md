# Research: sources/gaming/wine/programs/iexplore/iexplore.inf

Source group: `group-020372-7ce65c5d4542`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/programs/iexplore/Makefile.in`
- **Purpose:** Build recipe for Wine’s `iexplore.exe` wrapper module.
- **Important symbols/config:** `MODULE=iexplore.exe`; `IMPORTS=ieframe`; `DELAYIMPORTS=advpack version user32`; `EXTRADLLFLAGS=-mwindows -municode -Wl,--large-address-aware`; version metadata (`VER_*`); `SOURCES` includes `main.c`, `iexplore.rc`, `iexplore.svg`.
- **Dependencies:** Hard link-time dependency on `ieframe`; delayed runtime dependency on registration/version/UI helpers (`advpack`, `version`, `user32`).
- **Integration role:** Defines binary identity, PE flags, and resource/code inputs used by Wine’s build system.
- **Risks:** Delay-import failures surface at runtime; metadata/version values can drift from registry-facing version values in `iexplore.inf`.

## FILE: `sources/gaming/wine/programs/iexplore/iexplore.ico`
- **Purpose:** ICO resource used as the executable icon.
- **Important symbols/config:** Multi-image ICO payload (multiple sizes/bit depths; dump also shows embedded PNG-formatted image data).
- **Dependencies:** Consumed by `iexplore.rc` (`1 ICON iexplore.ico`).
- **Integration role:** Provides shell/UI icon representation for `iexplore.exe`.
- **Risks:** Binary asset is hard to diff/review; possible mismatch with `iexplore.svg` source-of-truth if regenerated inconsistently.
- **Study notes:** Treat as generated/binary resource; validate via resource inspection tools rather than text diff.

## FILE: `sources/gaming/wine/programs/iexplore/iexplore.inf`
- **Purpose:** Registry installation script used by `RegInstallA` for register/unregister operations.
- **Important symbols/config:** Sections `RegisterIE`/`UnregisterIE`; keys under `HKCR/HKCU/HKLM`; COM CLSIDs (`CLSID_InternetExplorer`, `CLSID_Internet`, `CLSID_InternetExplorerManager`); app path `%16422%\Internet Explorer\iexplore.exe`; default pages (`winehq.org`, `google.com`); IE version strings (`Version`, `svcVersion`, etc.).
- **Dependencies:** Invoked through ADVPack `RegInstallA`; embedded through RC `REGINST`.
- **Integration role:** Establishes COM class registration, shell open command, app path lookup, and IE-identifying registry footprint.
- **Risks:** Unregister path (`DelReg`) includes settings/classes entries, so removal scope must be reviewed; version strings here differ from PE version metadata in `Makefile.in` (possible compatibility shim, but easy drift point).
- **Study notes:** `%16422%` is a shell-folder substitution used for install path expansion during registration.

## FILE: `sources/gaming/wine/programs/iexplore/iexplore.rc`
- **Purpose:** Resource script binding icon and registration INF into the executable.
- **Important symbols/config:** `1 ICON iexplore.ico`; `REGINST REGINST iexplore.inf`; `@makedep` directives for build dependency tracking.
- **Dependencies:** Consumes `iexplore.ico` and `iexplore.inf`.
- **Integration role:** Makes registration script available as module resource and defines the executable icon.
- **Risks:** Resource IDs/types must match loader expectations (`RegInstallA` path depends on `REGINST` presence).

## FILE: `sources/gaming/wine/programs/iexplore/iexplore.svg`
- **Purpose:** Source artwork sheet for IE icon assets (vector + embedded raster variants).
- **Important symbols/config:** Inkscape-authored document; extensive gradient/filter defs; embedded PNG data URLs for multiple icon variants (`icon:16-*`, `icon:32-*`, `icon:48-*`, `icon:256-*`).
- **Dependencies:** Listed in build sources; likely an asset source/reference for icon generation/maintenance.
- **Integration role:** Maintains high-fidelity editable icon source corresponding to shipped ICO resource.
- **Risks:** Very large, definition-heavy SVG with many duplicated gradient IDs is brittle for manual edits and review noise.
- **Study notes:** Prefer editing in vector tooling and regenerating downstream assets deterministically.

## FILE: `sources/gaming/wine/programs/iexplore/main.c`
- **Purpose:** Entry-point wrapper for `iexplore.exe`: registration handling plus delegation to `IEWinMain`.
- **Important symbols/config:**  
  - `extern DWORD WINAPI IEWinMain(const WCHAR*, int);`  
  - `check_native_ie()` inspects `browseui.dll` version `FileDescription` for `"Wine"`.  
  - `register_iexplore(BOOL)` calls `RegInstallA(..., "RegisterIE"/"UnregisterIE", ...)`.  
  - `wWinMain()` sets `DPI_AWARENESS_CONTEXT_SYSTEM_AWARE`, parses `/regserver` and `/unregserver`.
- **Dependencies:** Win32 (`windows.h`), ADVPack (`advpub.h`), OLE/RPC headers, Wine debug macros; runtime version APIs (`GetFileVersionInfo*`, `VerQueryValueW`).
- **Integration role:** Protects against registering when a native IE is detected, performs INF-driven reg/unreg, otherwise launches browser logic via `IEWinMain` (from `ieframe` side).
- **Risks:** Detection is conservative (`check_native_ie` defaults to “native” on failures/missing metadata), which can suppress registration unexpectedly; command-line handling is strict (only leading `-`/`/` + exact token).
- **Study notes:** Registration flow is: `wWinMain` arg parse -> `register_iexplore` -> `RegInstallA` sections in embedded `iexplore.inf`; launch flow is direct passthrough to `IEWinMain`.

