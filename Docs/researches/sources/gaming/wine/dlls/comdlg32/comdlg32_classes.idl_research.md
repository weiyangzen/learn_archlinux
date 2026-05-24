# Research: sources/gaming/wine/dlls/comdlg32/comdlg32_classes.idl

Source group: `group-018542-e6e8a25ccbd1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/comdlg32/Makefile.in`
- **Purpose:** Build definition for Wine’s `comdlg32.dll` module.
- **Important symbols/config:** `MODULE=comdlg32.dll`, `IMPORTLIB=comdlg32`, `EXTRADEFS=-D_COMDLG32_`, version metadata (`6,0,2900,5512`), source list including dialog implementations and print SVG assets.
- **Dependencies:** Static imports `uuid/shell32/shlwapi/comctl32/user32/gdi32/advapi32`; delayed imports `ole32/winspool`.
- **Integration role:** Declares the compilation/link unit boundaries for all common-dialog implementations (color/file/find/font/print).
- **Risks:** Delay-load failures can surface late at runtime (especially `winspool`/`ole32` paths). Source list completeness directly controls exported behavior availability.
- **Study notes:** Use this as the module map before diving into per-dialog logic.

### `sources/gaming/wine/dlls/comdlg32/cdlg.h`
- **Purpose:** Internal shared header for `comdlg32` implementation.
- **Important symbols/config:** Global module handles (`COMDLG32_hInstance`, `COMDLG32_hActCtx`), TLS error setter `COMDLG32_SetCommDlgExtendedError`, `COMDLG32_Atom`, numerous resource IDs (print status/errors, charset names, color/style strings), helper prototypes (`COMDLG32_GetCanonicalPath`, `COMDLG32_SplitFileNames`, `FILEDLG95_ValidatePathAction`, constructors for `FileOpenDialog`/`FileSaveDialog`).
- **Dependencies:** Core Win32 UI/GDI/shell headers (`winuser`, `commctrl`, `shlobj`, `shellapi`, etc.).
- **Integration role:** Contract layer binding C modules (`filedlg.c`, `cdlg32.c`, `colordlg.c`, others) to shared IDs and helper APIs.
- **Risks:** Resource ID mismatches against `.rc` cause wrong strings/UI labels; wide/ANSI duality needs strict consistency.
- **Study notes:** Keep open while reading other files; many “magic numbers” in code resolve here.

### `sources/gaming/wine/dlls/comdlg32/cdlg32.c`
- **Purpose:** Core DLL bootstrap + common error state + COM class factory entrypoints.
- **Important symbols/config:** `DllMain` creates activation context from manifest resource `123`; per-thread extended error via TLS (`COMDLG32_TlsIndex`); `CommDlgExtendedError`; `DllGetClassObject` serving `CLSID_FileOpenDialog` and `CLSID_FileSaveDialog` through static non-heap class factories.
- **Dependencies:** Win32 DLL lifecycle, activation context APIs, COM interfaces (`IClassFactory`), GUIDs from shell/common dialog interfaces.
- **Integration role:** Central runtime initialization and COM activation for modern shell dialog coclasses.
- **Risks:** TLS allocation is lazy and never synchronized (acceptable typical pattern but worth noting); activation context creation failure logs but does not hard-fail.
- **Study notes:** This is the bridge between resource manifest/theming and COM-based dialog construction.

### `sources/gaming/wine/dlls/comdlg32/cdrom.ico`
- **Purpose:** Icon asset for CD-ROM visual in classic dialogs.
- **Important symbols/config:** Binary `.ico` payload.
- **Dependencies:** Loaded via resource script (`CDROM ICON cdrom.ico`).
- **Integration role:** Used by legacy file dialog UI (`filedlg31.c`) drive rendering.
- **Risks:** Pure asset; risk is only resource-link mismatch or corruption.
- **Study notes:** No code path here; validate usage in `.rc` + `LoadImage` sites.

### `sources/gaming/wine/dlls/comdlg32/colordlg.c`
- **Purpose:** Implementation of `ChooseColorA/W` and full color-picker dialog behavior.
- **Important symbols/config:** Private state `CCPRIV`; RGB/HSL conversion helpers (`CC_HSLtoRGB`, `CC_RGBtoHSL`); paint and interaction handlers (`CC_Paint*`, `CC_MouseCheck*`, `CC_WM*`); hook dispatch support (`CC_HookCallChk`); template loading logic with `CC_ENABLETEMPLATE*` flags.
- **Dependencies:** Win32 dialog/windowing, GDI painting, resources (`CHOOSE_COLOR` template), common-dialog error API.
- **Integration role:** One of the classic common dialogs exposed via `comdlg32.spec` (`ChooseColorA/W`).
- **Risks:** File itself notes refresh bugs with multiple instances; many manual paint/DC operations and mouse-capture flows are fragile; ANSI wrapper allocates/converts manually and depends on struct correctness.
- **Study notes:** Message-driven state machine is dense; trace from `ColorDlgProc` -> `CC_WMInitDialog` -> `CC_WMCommand` for behavior.

### `sources/gaming/wine/dlls/comdlg32/comdlg32.manifest`
- **Purpose:** Side-by-side assembly manifest for `comdlg32`.
- **Important symbols/config:** Declares dependency on `Microsoft.Windows.Common-Controls` v6.
- **Dependencies:** Activated in `DllMain` via `CreateActCtxW` on resource id `123`.
- **Integration role:** Enables themed/common-controls-v6 behavior for dialog controls.
- **Risks:** If manifest binding fails, UI behavior/theme parity can diverge from native expectations.
- **Study notes:** Small file, high impact on visual/control class behavior.

### `sources/gaming/wine/dlls/comdlg32/comdlg32.rc`
- **Purpose:** Central resource script for strings, dialog templates, icons/bitmaps, and manifest embedding.
- **Important symbols/config:** Extensive `STRINGTABLE` (file/print/color/font texts), classic + explorer-style dialog templates (`OPEN_FILE`, `NEWFILEOPEN*`, `CHOOSE_COLOR`, `PRINT32`, etc.), icon/bitmap resources, `123 RT_MANIFEST comdlg32.manifest`.
- **Dependencies:** IDs from `cdlg.h`, `colordlg.h`, `filedlgbrowser.h`.
- **Integration role:** UI contract consumed by `colordlg.c`, `filedlg.c`, `filedlg31.c`, print/font/find modules.
- **Risks:** Template size/layout comments indicate compatibility sensitivity; changing control IDs/layout can break message handlers expecting exact IDs.
- **Study notes:** Pair each runtime control ID use with this file to understand geometry and control existence.

### `sources/gaming/wine/dlls/comdlg32/comdlg32.spec`
- **Purpose:** Export table definition for `comdlg32.dll`.
- **Important symbols/config:** Exports ANSI/Wide dialog APIs, `CommDlgExtendedError`, COM registration/class factory internals marked `-private`; stubs (`LoadAlterBitmap`, `WantArrows`, etc.).
- **Dependencies:** Requires corresponding implementations across source files.
- **Integration role:** ABI surface for applications linking to `comdlg32`.
- **Risks:** Stubbed exports can cause partial behavior/app compatibility gaps.
- **Study notes:** Quick inventory of implemented vs placeholder API coverage.

### `sources/gaming/wine/dlls/comdlg32/comdlg32_classes.idl`
- **Purpose:** COM coclass declarations for shell-style file dialogs.
- **Important symbols/config:** `FileOpenDialog` (`dc1c5a9c-e88a-4dde-a5a1-60f82a20aef7`) and `FileSaveDialog` (`c0b4e2f3-ba21-4773-8dba-335ec946eb8b`), apartment threading, interfaces `IFileOpenDialog`/`IFileSaveDialog`.
- **Dependencies:** COM registration/build pipeline (`#pragma makedep register`), class factory in `cdlg32.c`.
- **Integration role:** Defines CLSIDs that `DllGetClassObject` serves.
- **Risks:** IDL/implementation drift breaks COM activation.
- **Study notes:** CLSIDs should match lookup logic in `cdlg32.c`.

### `sources/gaming/wine/dlls/comdlg32/filedlg.c`
- **Purpose:** Main Win95+/Explorer-style open/save dialog implementation (`GetOpenFileName*`, `GetSaveFileName*`, `GetFileTitle*`).
- **Important symbols/config:** Massive `FileOpenDlgProc95` message loop; init/cleanup pipeline (`init_filedlg_info*`, `GetFileDialog95`, `FILEDLG95_*` subsystems); shell integration (`IShellBrowser`, PIDLs, places bar policy/registry); path normalization/validation (`COMDLG32_GetCanonicalPath`, `FILEDLG95_ValidatePathAction`); hook/notification handling (`CDN_*`, `CDM_*`, FILEOK/LBSELCH); MRU logic under `Explorer\ComDlg32\LastVisitedMRU`.
- **Dependencies:** shell32/shlwapi/comctl32/ole/registry APIs; shared constants from `cdlg.h`; resource templates from `.rc`.
- **Integration role:** Core compatibility layer for legacy app-facing open/save APIs with both ANSI/Wide behavior.
- **Risks:** File itself lists multiple `FIXME`s (unicode architecture, hook semantics, unimplemented flags/messages); very stateful code with many allocations and ownership paths; strong dependence on exact template control IDs.
- **Study notes:** Best studied by subsystems: init/template -> shell view -> look-in/filetype widgets -> open/validate flow -> cleanup. Trace flag-driven branches (`OFN_*`) carefully.

### `sources/gaming/wine/dlls/comdlg32/filedlg31.c`
- **Purpose:** Legacy Win 3.1-style file dialog implementation used when non-Explorer/compat flags require it.
- **Important symbols/config:** `FD31_DATA` private state; ANSI->Unicode mapping helpers (`FD31_MapOfnStructA`, `FD31_FreeOfnW`); owner-draw list/combo handling; hook dispatch wrapper; validation/open flow (`FD31_Validate`, `FD31_TestPath`, `FD31_ScanDir`); entry points `GetFileName31A/W`.
- **Dependencies:** Resource templates/icons (`OPEN_FILE`, `SAVE_FILE`, drive/folder icons), old-style dialog controls (`lst1/lst2/cmb1/cmb2`), Win32 file APIs.
- **Integration role:** Backward-compatible path selected from `filedlg.c` when `is_win16_looks(flags)` is true.
- **Risks:** Legacy path handling is brittle and feature-limited; manual conversion/copying between A/W structs is error-prone; some logic has noted FIXME-style rough edges.
- **Study notes:** Understand as compatibility fallback, not primary modern path; compare behavior triggers in `filedlg.c` API wrappers.

