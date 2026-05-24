# Research: sources/gaming/wine/programs/extrac32/extrac32.manifest

Source group: `group-020359-ebcf1a0d766c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/extrac32/Makefile.in`
- **Purpose:** Build definition for Wine’s `extrac32.exe` utility (CAB display/extract/copy behavior implemented in `extrac32.c`).
- **Important configuration/symbols:**
  - `MODULE = extrac32.exe`
  - `IMPORTS = shell32 setupapi shlwapi user32 comctl32`
  - `EXTRADLLFLAGS = -mwindows -municode` (GUI-subsystem + Unicode entrypoint)
  - `SOURCES = extrac32.c extrac32.rc`
- **Dependencies:** Links against shell/path/UI/setup APIs required by the implementation.
- **Integration role:** Wires this program into Wine’s build graph as a standalone PE executable with resources.
- **Risks:** Import list is tightly coupled to API usage in `extrac32.c`; symbol drift can break linking.
- **Study notes:** `setupapi` is the key extraction backend (via `SetupIterateCabinetW`); `shlwapi/shell32` support path and directory handling.

### `sources/gaming/wine/programs/extrac32/extrac32.c`
- **Purpose:** Core implementation of an `extrac32`-compatible tool for CAB operations: list (`/D`), extract (`/E` default), and copy (`/C`).
- **Important symbols/configuration:**
  - Globals: `force_mode` (`/Y` overwrite), `show_content` (listing mode).
  - `create_target_directory()` ensures parent dirs exist for extracted files.
  - `ExtCabCallback()` handles `SPFILENOTIFY_FILEINCABINET` and `SPFILENOTIFY_FILEEXTRACTED`.
  - `extract()` wraps `SetupIterateCabinetW`.
  - `copy_file()` performs destination resolution + overwrite prompt.
  - `get_extrac_args()` custom parser intentionally not using `CommandLineToArgvW`; treats quotes as hard delimiters to match expected extrac32 behavior.
  - `wWinMain()` parses switches `/A /Y /L /C /E /D`, chooses mode, resolves paths, dispatches operation.
- **Dependencies:**
  - Win32/COMCTL/UI: `windows.h`, `commctrl.h`, `user32` (`MessageBoxW`), `InitCommonControls`.
  - CAB extraction: `setupapi` (`SetupIterateCabinetW`, callback structs).
  - Path/filesystem: `shlwapi`, `shell32` (`SHCreateDirectoryExW`), file APIs.
  - Wine diagnostics: `wine/debug.h`, `WINE_TRACE/WINE_ERR/WINE_FIXME`.
- **Integration role:** Provides CLI-compatible utility behavior expected by Windows/Wine environments when handling `.cab` archives.
- **Risks:**
  - Fixed-size buffers (`MAX_PATH`, local char buffers) create truncation/edge-case risk on long paths.
  - Argument parser behavior is intentionally nonstandard; compatibility-sensitive and easy to regress.
  - Some modes are incomplete (`/A` logs `FIXME` only).
  - Error handling is mostly “log and continue” in some paths (e.g., extraction failures are logged, not richly surfaced).
- **Study notes:**
  - Command defaulting is subtle: no explicit command => `E` if extra args remain, else `D`.
  - Listing mode formats DOS date/time and attributes manually, then skips extraction (`FILEOP_SKIP`).
  - Extraction mode prepends target dir and creates parent directories before `FILEOP_DOIT`.

### `sources/gaming/wine/programs/extrac32/extrac32.manifest`
- **Purpose:** Side-by-side assembly manifest for `Wine.Extrac32`.
- **Important configuration/symbols:**
  - `assemblyIdentity name="Wine.Extrac32" version="0.0.0.0"`
  - Dependency on `Microsoft.Windows.Common-Controls` `6.0.0.0`.
- **Dependencies:** Common Controls v6 activation context.
- **Integration role:** Enables modern common-controls binding for the executable resource set.
- **Risks:** Minimal runtime logic impact; malformed manifest would affect control theming/activation behavior.
- **Study notes:** Aligns with `InitCommonControls()` call in code and manifest embedding in `.rc`.

### `sources/gaming/wine/programs/extrac32/extrac32.rc`
- **Purpose:** Resource script that embeds the application manifest.
- **Important configuration/symbols:**
  - `1 RT_MANIFEST extrac32.manifest`
  - `/* @makedep: extrac32.manifest */` ensures build dependency tracking.
- **Dependencies:** `windef.h`, `winuser.h`, and the manifest file.
- **Integration role:** Connects manifest XML into final PE resources during build.
- **Risks:** If resource ID/type changes or manifest path breaks, side-by-side dependency may not load as intended.
- **Study notes:** No UI strings/icons/dialogs here; resource role is strictly manifest embedding.

