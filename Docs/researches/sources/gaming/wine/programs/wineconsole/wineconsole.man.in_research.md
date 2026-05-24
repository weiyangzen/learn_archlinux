# Research: sources/gaming/wine/programs/wineconsole/wineconsole.man.in

Source group: `group-020447-d7b565056658`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/programs/wineconsole/Makefile.in`
- **Purpose:** Build definition for `wineconsole.exe` (Wine’s console launcher/manager program).
- **Important config/symbols:**
  - `MODULE = wineconsole.exe`
  - `IMPORTS = advapi32`
  - `DELAYIMPORTS = comctl32 user32 gdi32` (lazy-load GUI-related DLLs)
  - `EXTRADLLFLAGS = -mwindows -municode` (Windows subsystem + Unicode entrypoint)
  - `SOURCES`: `wineconsole.c`, `wineconsole.man.in`, `wineconsole.rc`
- **Dependencies:** Wine build system + Win32 import libraries listed above.
- **Integration role:** Wires code, resources, and manpage into one program artifact.
- **Risks/notes:** Delay-import failures surface at runtime, not load-time; Unicode/GUI subsystem choice means behavior depends on WinMain-style startup path.
- **Study notes:** Good anchor for understanding why this binary has no standard console `main()` and why resources/manpage ship together.

### `sources/gaming/wine/programs/wineconsole/wineconsole.c`
- **Purpose:** Creates/retargets a console, launches a requested command in that console, and returns child exit code.
- **Important symbols/flow:**
  - `lookup_executable()`:
    - duplicates command line, truncates at first space/tab, `SearchPathW(..., L".exe", ...)`
    - returns full executable path for title/config targeting.
  - `setup_target_console()`:
    - `FreeConsole()`, clears std handles (`SetStdHandle(..., NULL)`), then `AllocConsole()`.
    - temporary PEB `ProcessParameters->WindowTitle` override via `RtlGetCurrentPeb()` + `RtlInitUnicodeString()` to bias conhost config toward target executable.
  - `wWinMain()`:
    - default command `L"cmd"` when empty.
    - allocates console, `CreateProcessW`, error-path message via resource string, success-path waits child and propagates exit code.
- **Dependencies:** Win32 console/process APIs (`FreeConsole`, `AllocConsole`, `CreateProcessW`, std handles), NTDLL internals (`RtlGetCurrentPeb`), Wine debug channel (`WINE_DEFAULT_DEBUG_CHANNEL(console)`).
- **Integration role:** Core runtime logic behind `wineconsole.exe`; consumes resource ID from `wineconsole_res.h` / `.rc`.
- **Risks:**
  - Uses internal PEB mutation (fragile/internal contract).
  - `lookup_executable()` is whitespace-split, not quote-aware for paths with spaces.
  - Error path writes/reads via `startup.hStdOutput` / `startup.hStdInput` even though those fields are not explicitly initialized to std handles.
  - `lookup_executable(cmdline)` uses original `cmdline`, while launch may use fallback `default_cmd`; title/config targeting may diverge when input is empty.
- **Study notes:** This file is the functional center; examine alongside Wine console host behavior to understand title-based config selection.

### `sources/gaming/wine/programs/wineconsole/wineconsole.man.in`
- **Purpose:** Unix manpage template for `wineconsole`.
- **Important content/config:** Declares synopsis `wineconsole [command]`; describes it as launching console apps in a newly created window; includes WineHQ bug/support links.
- **Dependencies:** Processed by build/install docs pipeline (`@PACKAGE_STRING@` substitution).
- **Integration role:** User-facing CLI documentation packaged with Wine tools.
- **Risks/notes:** Dated header (`November 2010`) may lag current behavior; text is high-level and omits implementation nuances.
- **Study notes:** Useful for intended UX contract, not for low-level semantics.

### `sources/gaming/wine/programs/wineconsole/wineconsole.rc`
- **Purpose:** Resource script containing localizable strings for runtime errors.
- **Important symbols/config:**
  - Includes `wineconsole_res.h`
  - `STRINGTABLE` entry:
    - `IDS_CMD_LAUNCH_FAILED "wineconsole: Starting program %s failed.\nThe command is invalid.\n"`
  - `#pragma makedep po` indicates translation/dependency handling in Wine build.
- **Dependencies:** Resource compiler, translation tooling, matching ID definition in header.
- **Integration role:** Supplies message text loaded by `LoadStringW()` in `wineconsole.c`.
- **Risks/notes:** Message wording is specific (“command is invalid”) though `CreateProcessW` can fail for many reasons.
- **Study notes:** Track this when auditing localization or error UX.

### `sources/gaming/wine/programs/wineconsole/wineconsole_res.h`
- **Purpose:** Shared resource ID definitions and required Windows headers for resource-related compilation units.
- **Important symbols/config:** `#define IDS_CMD_LAUNCH_FAILED 0x304`.
- **Dependencies:** `windef.h`, `winuser.h`, `commctrl.h`.
- **Integration role:** Contract between `.rc` and C code (`LoadStringW(..., IDS_CMD_LAUNCH_FAILED, ...)`).
- **Risks/notes:** ID collisions are possible if not coordinated globally, but this file keeps the local mapping explicit.
- **Study notes:** Minimal but critical glue; check this first when resource load returns empty/incorrect strings.

