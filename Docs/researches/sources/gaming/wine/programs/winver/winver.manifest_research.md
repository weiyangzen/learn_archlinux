# Research: sources/gaming/wine/programs/winver/winver.manifest

Source group: `group-020464-7479983549b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/winver/Makefile.in`
- **Purpose:** Build definition for Wine’s `winver.exe` program (the Windows version/about utility).
- **Important symbols/config:**
  - `MODULE = winver.exe` defines output binary.
  - `IMPORTS = shell32 comctl32` links against shell/UI support DLLs.
  - `EXTRADLLFLAGS = -mwindows` builds as GUI subsystem (no console).
  - Version metadata: `VER_FILEDESCRIPTION_STR`, `VER_PRODUCTVERSION = 5,1,2600,0`.
  - `SOURCES = winver.c winver.rc`.
- **Dependencies:** Wine build system conventions + imported Windows API DLLs (`shell32`, `comctl32`).
- **Integration role:** Registers a minimal GUI utility in Wine’s `programs/` tree with version/resource data embedded at build time.
- **Risks:** Hardcoded product version may intentionally emulate legacy Windows; changing it can affect compatibility expectations/tests.
- **Study notes:** Small, canonical example of Wine program packaging (C entrypoint + `.rc` + manifest via resource script).

## `sources/gaming/wine/programs/winver/winver.c`
- **Purpose:** Runtime entrypoint that opens an About dialog showing Wine version.
- **Important symbols/config:**
  - `WinMain(...)` is the GUI entrypoint.
  - `InitCommonControls()` initializes common controls.
  - Dynamically resolves `wine_get_version` from `ntdll.dll` via `GetProcAddress(GetModuleHandleA(...))`.
  - Builds caption string `name[128] = "Wine "`, appends version with `strcat`, then calls `ShellAboutA`.
  - Return value `!ShellAboutA(...)` converts success/non-success to process code.
- **Dependencies:** `windows.h`, `commctrl.h`, `shellapi.h`; runtime use of `ntdll` export `wine_get_version`; `ShellAboutA` from shell APIs.
- **Integration role:** Provides user-visible “Wine <version>” identity in a standard Windows-style About dialog.
- **Risks:**
  - Fixed 128-byte buffer + `strcat` could overflow if version string were unexpectedly long (likely low risk in practice).
  - If `wine_get_version` missing, falls back to `"Wine "` (graceful degradation).
- **Study notes:** Demonstrates Wine-specific dynamic symbol probing while keeping binary callable like a normal Win32 GUI app.

## `sources/gaming/wine/programs/winver/winver.manifest`
- **Purpose:** Side-by-side manifest configuring visual styles and DPI behavior.
- **Important symbols/config:**
  - Assembly identity: `name="Wine.Winver"`, `version="0.0.0.0"`.
  - Dependency on `Microsoft.Windows.Common-Controls` `6.0.0.0` (enables themed controls).
  - `<dpiAware>true</dpiAware>` for DPI-aware rendering.
- **Dependencies:** Windows SxS manifest schema (`asm.v1`, `asm.v3`) and common-controls assembly policy.
- **Integration role:** Loaded as `RT_MANIFEST` resource to influence process UI style/runtime behavior without code changes.
- **Risks:** DPI-aware setting can expose layout/scaling issues in old dialogs; manifest/schema errors would silently drop intended behavior.
- **Study notes:** This is the standard Win32 manifest pattern Wine uses to mimic modern control theming and DPI handling.

## `sources/gaming/wine/programs/winver/winver.rc`
- **Purpose:** Resource script embedding the application manifest into executable resources.
- **Important symbols/config:**
  - `/* @makedep: winver.manifest */` ties build dependency tracking to manifest file changes.
  - `1 RT_MANIFEST winver.manifest` defines manifest resource ID/type.
- **Dependencies:** Resource compiler inputs (`windef.h`, `winuser.h`) and `winver.manifest`.
- **Integration role:** Bridges build/runtime: ensures manifest is compiled into `winver.exe` so OS/Wine loader applies manifest settings.
- **Risks:** Incorrect resource ID/type or missing makedep could cause stale or absent manifest in output binary.
- **Study notes:** Minimal `.rc` focused purely on manifest embedding; no icons/dialog templates here.

