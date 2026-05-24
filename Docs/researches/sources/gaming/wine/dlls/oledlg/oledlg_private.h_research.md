# Research: sources/gaming/wine/dlls/oledlg/oledlg_private.h

Source group: `group-019311-bc3662fc7a90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/oledlg/Makefile.in`
- **Purpose:** Build definition for `oledlg.dll` in Wine.
- **Important symbols/config:** `MODULE=oledlg.dll`, `IMPORTLIB=oledlg`, `IMPORTS=ole32 comdlg32 user32 advapi32`, sources are `insobjdlg.c`, `oledlg.rc`, `oledlg_main.c`, `pastespl.c`.
- **Dependencies:** Links against OLE core, common dialogs, user32 UI, and registry/security APIs.
- **Integration role:** Declares the implementation surface and required system DLL imports for OLE UI dialogs.
- **Risks:** No explicit risk here beyond runtime behavior of listed sources.
- **Study notes:** Use this file first to map code ownership and external DLL coupling.

### `sources/gaming/wine/dlls/oledlg/insobjdlg.c`
- **Purpose:** Implements ANSI `OleUIInsertObjectA` dialog behavior (`Insert Object` flow).
- **Important symbols/config:** `InsertObjectDlgInfo`, `UIInsertObjectDlgProc`, `UIINSERTOBJECTDLG_*` helpers, property key `OleUIInsertObjectInfoStr`.
- **Dependencies:** Win32 dialog/control APIs, registry (`HKEY_CLASSES_ROOT\\CLSID` enumeration), COM/OLE creation (`OleCreate`, `OleCreateFromFile`, `GetClassFile`), common file dialog (`GetOpenFileNameA`), resource strings.
- **Integration role:** Provides the main implemented insert-object UI path; bridges user selection to `LPOLEUIINSERTOBJECTA` output fields and optional object creation.
- **Risks:** Registry handles are opened without matching `RegCloseKey`, object-list repopulation frees stored CLSID pointers but does not reset listbox items (possible dangling item data/duplication), only ANSI entrypoint implemented (W version is stub elsewhere), and heavy A/W mixing on control messaging can cause compatibility edge cases.
- **Study notes:** Trace lifecycle: init dialog -> mode selection -> populate CLSIDs -> `IDOK` path mutates caller struct and optionally instantiates object.

### `sources/gaming/wine/dlls/oledlg/oledlg.rc`
- **Purpose:** Resource script containing strings and dialog templates for Insert Object and Paste Special.
- **Important symbols/config:** `UIINSERTOBJECT` dialog, `IDD_PASTESPECIAL4` dialog, verb-menu strings, paste-special explanation strings.
- **Dependencies:** `resource.h` IDs; consumed by `insobjdlg.c`, `pastespl.c`, `oledlg_main.c`.
- **Integration role:** Defines UI layout/copy used by runtime dialog logic and menu text formatting.
- **Risks:** English-only resource block here; behavior depends on code correctly honoring hidden/visible controls and string placeholders.
- **Study notes:** Dialog control IDs directly map to message handlers in C files; useful for event-flow tracing.

### `sources/gaming/wine/dlls/oledlg/oledlg.spec`
- **Purpose:** Export table for `oledlg.dll` APIs and ordinals.
- **Important symbols/config:** Ordinals 1–23 for A/W OleUI functions; varargs for `OleUIPromptUserA/W`.
- **Dependencies:** Must align with implemented C symbols/signatures.
- **Integration role:** ABI contract for callers expecting Windows-compatible `oledlg` exports.
- **Risks:** Many exports are currently stubs in `oledlg_main.c`, so ABI exists but functionality is partial.
- **Study notes:** Cross-check spec ordinals against implementation status to identify missing coverage.

### `sources/gaming/wine/dlls/oledlg/oledlg_main.c`
- **Purpose:** DLL entry/init plus top-level OleUI APIs; real implementations for `OleUIAddVerbMenuA/W`, many others stubbed.
- **Important symbols/config:** `DllMain`, global `OLEDLG_hInstance`, clipboard format globals (`cf_*`), registered messages (`oleui_msg_help`, `oleui_msg_enddialog`), `OleUIAddVerbMenuW` verb enumeration/menu construction logic.
- **Dependencies:** COM interfaces (`IOleObject`, `IEnumOLEVERB`), user32 menu APIs, resource strings, clipboard format registration.
- **Integration role:** Central module state and exported API surface; supports verb menu construction and provides shared globals used by Paste Special.
- **Risks:** Large stub surface (`OleUIInsertObjectW`, edit links, convert, busy, etc.) limits app compatibility; `OleUIAddVerbMenuW` hard-fails if `ret_submenu` is null (potential behavioral mismatch vs callers expecting optional out-param).
- **Study notes:** Treat this file as capability map: implemented path is mainly verb menu + initialization; most other APIs return `OLEUI_FALSE`/`ERROR_CALL_NOT_IMPLEMENTED`.

### `sources/gaming/wine/dlls/oledlg/oledlg_private.h`
- **Purpose:** Internal shared declarations across oledlg source files.
- **Important symbols/config:** `extern` globals for instance handle, clipboard format IDs, and registered window message IDs.
- **Dependencies:** Backed by definitions in `oledlg_main.c`.
- **Integration role:** Lightweight internal contract enabling `pastespl.c` and others to use initialized globals.
- **Risks:** Global mutable state assumes `DllMain` initialization occurred correctly before API use.
- **Study notes:** Good entry for understanding cross-file coupling and initialization dependencies.

### `sources/gaming/wine/dlls/oledlg/pastespl.c`
- **Purpose:** Implements `OleUIPasteSpecialA/W` dialog and selection logic.
- **Important symbols/config:** `ps_struct_t`, `ps_dlg_proc`, `init_pastelist`, `init_linklist`, `update_structure`, A->W conversion helper `strdupAtoW`.
- **Dependencies:** `IDataObject`/`IEnumFORMATETC`, clipboard format globals from `oledlg_private.h`, dialog resources (`IDD_PASTESPECIAL4` and `IDC_PS_*`), OLE descriptor parsing (`OBJECTDESCRIPTOR`).
- **Integration role:** Main implemented Paste Special feature in this DLL; reads available data formats, presents paste/link choices, and writes results back to caller struct.
- **Risks:** Multiple explicit `FIXME`s (no real “Display As Icon” handling, limited `%s` substitution behavior), and descriptor/media cleanup is manual and potentially fragile compared with centralized `ReleaseStgMedium` patterns.
- **Study notes:** Core control flow is robust: normalize flags -> enumerate source formats -> build UI lists -> on end-dialog write back `dwFlags`, `fLink`, `nSelectedIndex`.

### `sources/gaming/wine/dlls/oledlg/resource.h`
- **Purpose:** Numeric ID definitions for oledlg resources.
- **Important symbols/config:** Insert Object IDs (`UIINSERTOBJECT`, `IDC_*` controls), verb menu string IDs, Paste Special string IDs.
- **Dependencies:** Included by `.rc` and C implementation files.
- **Integration role:** Single source of truth for resource/control/string constants across module.
- **Risks:** ID collisions would break message routing and string lookups; currently organized by feature blocks.
- **Study notes:** Keep open while reading handlers to decode control/message paths quickly.

