# Research: sources/gaming/wine/programs/uninstaller/uninstaller.manifest

Source group: `group-020436-565c24737377`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/programs/uninstaller/Makefile.in`
**Purpose**: Build definition for Wine’s `uninstaller.exe` program (GUI + CLI entrypoint).

**Important symbols/configuration**
- `MODULE = uninstaller.exe`
- `IMPORTS = advapi32` (registry/process APIs used directly)
- `DELAYIMPORTS = shlwapi shell32 user32 gdi32 comctl32` (lazy-load UI/shell helpers)
- `EXTRADLLFLAGS = -mwindows -municode` (Windows GUI subsystem, Unicode entrypoint)
- `SOURCES = main.c uninstaller.rc`

**Dependencies**
- Build-time Wine program make system.
- Runtime DLLs listed in `IMPORTS`/`DELAYIMPORTS`.

**Integration role**
- Wires core logic (`main.c`) and resources/manifest (`uninstaller.rc`) into one executable.

**Risks**
- Delay-import failures only surface at call sites.
- `-mwindows` means no console UI by default; messaging/logging behavior must be explicit.

**Study notes**
- Compare with other Wine control-panel style programs for consistent flags/import patterns.

---

### FILE: `sources/gaming/wine/programs/uninstaller/main.c`
**Purpose**: Implements Wine uninstaller behavior:
- CLI: `--help`, `--silent`, `--list`, `--remove {GUID}`
- GUI fallback: launch `appwiz.cpl` via `Control_RunDLL`
- Registry scan of uninstall entries and command execution.

**Important symbols/configuration**
- `uninst_entry { root, key, descr, command, active }` and globals `entries`, `numentries`, `sFilter`, `silent`.
- `PathUninstallW = Software\Microsoft\Windows\CurrentVersion\Uninstall`.
- `output_message()`: localized resource-driven output; forces en-US under `--silent`.
- `FetchFromRootKey()` / `FetchUninstallInformation()`: enumerate uninstall keys from HKLM/HKCU (+ HKLM 32-bit view on 64-bit builds).
- `UninstallProgram()`: `CreateProcessW` uninstall command, waits for completion; optional registry key deletion on failure.
- WOW64 relaunch logic in `wmain()`: tries restarting from system dir binary with file-system redirection temporarily disabled.

**Dependencies**
- Win32 APIs: registry (`advapi32`), process/thread/UI functions, locale.
- `shlwapi` for `StrStrIW`.
- Resource strings from `uninstaller.rc`/`resource.h`.
- Wine debug/log macros and `Control_RunDLL` exported helper.

**Integration role**
- Acts as bridge between Wine prefix registry uninstall metadata and either scripted CLI workflows or Control Panel GUI flow.

**Risks**
- Memory lifecycle: repeated `FetchUninstallInformation()` reallocates and duplicates strings without visible cleanup in this file.
- Filtering bug shape: when `sFilter` mismatch occurs, `numentries--` after allocation leaves unused allocated fields (logical drop, not freed).
- Error handling gaps: several registry/API calls ignore return values (e.g., `RegOpenKeyExW` in loop before use).
- Possible command construction oddity for MSI path: `"msiexec /x%s"` has no separating space before product code.
- Uninstall command execution trusts registry strings; malformed commands can fail or behave unexpectedly.
- GUI path returns `1` after `Control_RunDLL` call even for normal launch path.

**Study notes**
- Trace code paths for `--remove` with MSI vs non-MSI entries.
- Verify intended GUID formatting for `--list`/`--remove` messaging.
- Check neighboring Wine components for expected exit-code conventions and cleanup patterns.

---

### FILE: `sources/gaming/wine/programs/uninstaller/resource.h`
**Purpose**: Resource ID definitions shared by C code and RC script.

**Important symbols/configuration**
- UI IDs: `IDS_APPNAME`, `IDS_UNINSTALLFAILED`.
- CLI text IDs: `STRING_NO_APP_MATCH`, `STRING_PARAMETER_REQUIRED`, `STRING_INVALID_OPTION`, `STRING_HEADER`, `STRING_USAGE`.
- `MAX_STRING_LEN = 255`.

**Dependencies**
- Includes `<windef.h>` and `<winuser.h>` for resource-related types/macros.

**Integration role**
- Contract between `main.c` (`LoadStringW`, `MessageBoxW`) and `uninstaller.rc` string table entries.

**Risks**
- `MAX_STRING_LEN` can truncate long localized strings if reused too narrowly.
- ID drift between header and RC would break runtime messages.

**Study notes**
- Keep IDs stable for localization tooling and message lookup consistency.

---

### FILE: `sources/gaming/wine/programs/uninstaller/uninstaller.manifest`
**Purpose**: Application manifest for visual styles and DPI behavior.

**Important symbols/configuration**
- `assemblyIdentity`: `Wine.Uninstaller`, version `0.0.0.0`.
- Dependency on `Microsoft.Windows.Common-Controls` v6 (enables themed common controls).
- `<dpiAware>true</dpiAware>` under `asm.v3` windows settings.

**Dependencies**
- Windows side-by-side manifest processing and common controls assembly availability.

**Integration role**
- Embedded via RC as `RT_MANIFEST`; affects runtime UI appearance/scaling without code changes.

**Risks**
- `dpiAware=true` opts out of DPI virtualization; UI code must be DPI-correct.
- Manifest schema/compat differences across environments can alter control rendering.

**Study notes**
- Confirm whether this tool has substantial custom UI; if mostly delegating to `appwiz.cpl`, manifest impact is limited but still relevant for any dialogs.

---

### FILE: `sources/gaming/wine/programs/uninstaller/uninstaller.rc`
**Purpose**: Defines localized string resources and embeds manifest.

**Important symbols/configuration**
- `STRINGTABLE` entries for app name, CLI help/usage, and uninstall-failure prompt.
- `LANGUAGE LANG_ENGLISH, SUBLANG_DEFAULT`.
- `1 RT_MANIFEST uninstaller.manifest`.
- `#pragma makedep po` and `@makedep` hint integration with Wine localization/build dependency generation.

**Dependencies**
- `resource.h` ID mapping.
- Manifest file inclusion.
- Wine build localization pipeline (`po` extraction/makedep behavior).

**Integration role**
- Supplies all user-visible text consumed by `output_message()` and failure dialog flows in `main.c`.

**Risks**
- Format placeholders (`%s`, `%1`) must match `FormatMessageW` usage semantics in code.
- English-only base resources require translation layer for localization coverage.

**Study notes**
- Validate placeholder conventions against `FormatMessageW` (`%1` insert syntax vs printf-like `%s`) where both styles appear in this file.

