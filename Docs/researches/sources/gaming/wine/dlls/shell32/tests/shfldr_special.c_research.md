# Research: sources/gaming/wine/dlls/shell32/tests/shfldr_special.c

Source group: `group-019465-72e2e57849e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/shell32/tests/shelllink.c`
- **Purpose:** Broad conformance/regression tests for `IShellLink` behavior plus related shell icon/image APIs (`SHDefExtractIcon`, `SHExtractIconsW`, `SHGetStockIconInfo`, `ExtractIcon`, `ExtractAssociatedIcon`, `SHGetImageList`).
- **Important symbols/config:** `path_to_pidl()` compatibility helper; `test_get_set()`, `test_load_save()`, `create_lnk_()/check_lnk_()` (using `lnk_desc_t` from `shell32_test.h`), `test_datalink()`, `test_Path/GetIconLocation` flows; many `todo_wine` / `broken()` version guards.
- **Dependencies:** COM (`CoCreateInstance`, `IPersistFile`, `IPropertyStore`), `shell32.dll` exports (some by ordinal), `user32` DPI awareness API, filesystem temp files, PIDL helpers (`ILFree`, `ILIsEqual`), registry read for icon-size behavior.
- **Integration role:** Defines expected Windows semantics for Shell Link state transitions, serialization (`.lnk` load/save + sharing modes), and icon extraction edge cases; acts as a behavior contract for Wine shell32 implementation.
- **Risks:** Highly OS-version-sensitive HRESULT expectations; hardcoded executable assumptions (`regedit.exe`, `notepad.exe`, `shell32.dll`); test fragility around DPI/system icon lists and legacy platform differences.
- **Study notes:** Good reference for nuanced `IShellLink` rules (empty vs null path/args, quoted paths, PIDL/path interaction, `GetCurFile` lifecycle, struct-size strictness for `SHSTOCKICONINFO`).

### FILE: `sources/gaming/wine/dlls/shell32/tests/shellole.c`
- **Purpose:** Tests shell OLE-facing helpers: property storage wrappers, autoplay cancel moniker creation, drop-file APIs, session-key helper, and drag-drop helper COM class.
- **Important symbols/config:** Expectation macros (`DEFINE_EXPECT`, `SET_EXPECT`, `CHECK_CALLED`); mock `IPropertyStorage`/`IPropertySetStorage` vtables; `test_SHPropStg_functions()`, `test_SHCreateQueryCancelAutoPlayMoniker()`, `test_DragQueryFile()`, `test_SHCreateSessionKey()`.
- **Dependencies:** Dynamic shell32 exports (`SHPropStg*`, `SHCreateQueryCancelAutoPlayMoniker`, ordinal `723` for `SHCreateSessionKey`), COM moniker/class activator interfaces, Win32 window thread/message loop for `WM_DROPFILES`.
- **Integration role:** Verifies wrapper call ordering/translation behavior around property sets and validates shell drag/drop parsing and session-scoped registry key plumbing.
- **Risks:** Timing sensitivity in threaded message tests; codepage-dependent filename case (`932`) can skip; partial behavior differences across Windows versions captured via `todo_wine`.
- **Study notes:** Useful for understanding how shell helpers orchestrate lower-level COM calls (open/create/delete/stat/read-codepage/write) rather than just final return codes.

### FILE: `sources/gaming/wine/dlls/shell32/tests/shellpath.c`
- **Purpose:** Exhaustive test suite for CSIDL/Known Folder APIs, PIDL typing, path resolution, environment substitution, folder registration/redirection, and special-folder consistency.
- **Important symbols/config:** Massive `known_folders[]` definition table (`KNOWN_FOLDER` macro + expected metadata), `required/optional/undefined` CSIDL type tables, `check_known_folder()`, `test_knownFolders()`, `test_SHGetFolderPathEx()`, `test_PathResolve()`, `test_DoEnvironmentSubst()`.
- **Dependencies:** `shell32`, `shlwapi`, Known Folder COM (`IKnownFolderManager`/`IKnownFolder`), registry (`User Shell Folders`), subprocess spawning for cache-sensitive tests, filesystem setup/cleanup, environment variables.
- **Integration role:** Serves as a canonical compatibility matrix for Wine’s folder namespace/path behavior across legacy CSIDL and modern KNOWNFOLDERID surfaces.
- **Risks:** Environment/OS-dependent outputs (version-specific parsing names, attributes, optional folders); mutates registry path for Favorites in child-process flow; permission-sensitive folder registration/redirection tests.
- **Study notes:** Central artifact for mapping CSIDL↔KNOWNFOLDERID semantics and for flag-specific behavior (`KF_FLAG_*`, `PRF_*`, `CSIDL_FLAG_CREATE`) with explicit edge-case assertions.

### FILE: `sources/gaming/wine/dlls/shell32/tests/shfldr_special.c`
- **Purpose:** Focused tests for special shell namespace folders (My Computer, Network, Control Panel, Printers, Desktop display names/parsing).
- **Important symbols/config:** `test_parse_for_my_computer()`, `test_parse_for_entire_network()`, `test_parse_for_control_panel()`, `test_printers_folder()`, `test_desktop_displaynameof()`; `SHELL_OsIsUnicode()` gate for legacy behavior.
- **Dependencies:** Desktop/special-folder PIDL APIs (`SHGetDesktopFolder`, `SHGetSpecialFolderLocation`), shell folder COM interfaces (`IShellFolder`, `IShellFolder2`, `IPersistFolder2`), GUID-based parsing names, drive/network availability.
- **Integration role:** Validates namespace parsing and attribute flags for virtual folders, plus printer-folder column metadata and desktop display-name formatting modes.
- **Risks:** Network-dependent `EntireNetwork` behavior can legitimately fail/skip; some XP/legacy crash cases intentionally disabled; attribute bitmasks differ materially by OS generation.
- **Study notes:** Strong reference for `ParseDisplayName` and `GetDisplayNameOf` behavior differences between in-folder names and parsing names (GUID-path vs friendly display name).

