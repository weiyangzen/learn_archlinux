# Research: sources/gaming/wine/dlls/shdocvw/tests/Makefile.in

Source group: `group-019435-10a33039c702`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/shdocvw/tests/Makefile.in`

**Purpose**
- Declares Wine test module build inputs for `shdocvw` tests.

**Important symbols/configuration**
- `TESTDLL = shdocvw.dll`: associates this test with the `shdocvw` DLL test target.
- `IMPORTS = shell32 ole32 oleaut32 advapi32`: links required Win32/COM/runtime dependencies.
- `SOURCES = shortcut.c`: only one test source in this unit.

**Dependencies**
- Build/runtime coupling to Shell APIs (`shell32`), COM/OLE (`ole32`, `oleaut32`), and registry/security APIs (`advapi32`).

**Integration role**
- Registers this test in Wine’s test harness so `shortcut.c` is compiled and run in the `shdocvw` test suite.

**Risks**
- Narrow coverage: only one source file, so feature area is lightly tested.
- Import list must stay aligned with API usage in `shortcut.c`; drift can cause link/runtime issues.

**Study notes**
- Treat as wiring metadata; behavioral intent is almost entirely in `shortcut.c`.


### FILE: `sources/gaming/wine/dlls/shdocvw/tests/shortcut.c`

**Purpose**
- Documents and tests Windows “Shell Instance Objects” / `FolderShortcut` behavior through registry-based shell namespace registration and COM shell folder binding.

**Important symbols/configuration**
- Data models:
  - `struct registry_value`, `struct registry_key` encode hierarchical registry schema for test setup/teardown.
  - `REG_VALUE_ADDR` / `REG_VALUE_SIZE` macros pick binary/text payload layout for `RegSetValueExA`.
- Registry payload under `HKEY_CLASSES_ROOT\CLSID\{9B352EBF-...}`:
  - `DefaultIcon = shell32.dll,8`
  - `InProcServer32 = shdocvw.dll`, `ThreadingModel=Apartment`
  - `Instance\CLSID = {0AFACED1-E828-11D1-9187-B532F1E9575D}`
  - `Instance\InitPropertyBag`: `Attributes=0x15`, `Target=C:\`
  - `ShellFolder`: `WantsFORPARSING`, `Attributes=0xF8000100`
- Core routines:
  - `register_keys(...)`: recursive key/value creation.
  - `unregister_keys(...)`: recursive cleanup.
  - `test_ShortcutFolder()`: end-to-end test flow.
- Test constants:
  - Custom class ID `CLSID_WineTest` and parse name `L"::{9B352EBF-...}"`.

**Dependencies**
- Win32 registry APIs: `RegCreateKeyExA`, `RegSetValueExA`, `RegOpenKeyExA`, `RegDeleteKeyA`.
- Shell/COM APIs: `SHGetDesktopFolder`, `IShellFolder_ParseDisplayName`, `BindToObject`, `IPersistFolder3` methods, `ILFree`.
- COM init lifecycle: `OleInitialize` / `OleUninitialize`.
- Wine test framework: `ok`, `todo_wine`, `START_TEST`.

**Integration role**
- Acts as executable specification for Wine’s missing/incomplete `shdocvw` shell-instance-object support.
- Validates expected Windows semantics (CLSID resolution, PIDL structure, current-folder identity) once parsing/binding works.

**Risks**
- Test is partially non-executing by design: expects `ParseDisplayName` failure in `todo_wine`; later assertions are effectively skipped today.
- Setup failure is weakly checked: `register_keys(...)` return value is ignored.
- Writes to `HKEY_CLASSES_ROOT`; although cleaned up, interrupted runs can leave residue.
- Hardcoded PIDL shape checks (`cb == 20`) are brittle and implementation-sensitive.
- Historical docs URL in comments may be stale; intent depends on external behavior not guaranteed by this file alone.

**Study notes**
- This file is both test and reverse-engineering artifact; comments capture motivation for mapping virtual filesystem objects into shell namespace.
- Key implementation gap signaled explicitly: “isn’t implemented in wine yet.”
- If extending coverage, first make parse/bind path run reliably, then split PIDL/CLSID expectations into smaller assertions for diagnosability.

