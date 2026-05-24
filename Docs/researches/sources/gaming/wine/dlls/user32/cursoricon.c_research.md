# Research: sources/gaming/wine/dlls/user32/cursoricon.c

Source group: `group-019541-1504ac92a658`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/user32/Makefile.in`
- **Purpose:** Build definition for `user32.dll` in Wine, including control implementations, resource assets, and core window/user APIs.
- **Important symbols/configuration:** `MODULE=user32.dll`, `IMPORTLIB=user32`, `EXTRADEFS=-D_USER32_`, `VER_PRODUCTVERSION=5,1,2600,2180`.
- **Dependencies:** Imports `gdi32`, `sechost`, `advapi32`, `kernelbase`, `win32u`, `uuid`, plus PNG-related libs via `$(PNG_PE_LIBS)` / `$(PNG_PE_CFLAGS)`; delay-loads `imm32` and `combase`.
- **Integration role:** Central aggregation point wiring many control/window subsystems (`button.c`, `combo.c`, `class.c`, `clipboard.c`, `cursoricon.c`, etc.) and cursor/icon SVG resources into one DLL.
- **Risks:** Build/link behavior depends on correct PNG and win32u integration; delay-import failures can surface late at runtime.
- **Study notes:** Use this file as an index of user32 surface area and to quickly map source files to runtime features.

### `sources/gaming/wine/dlls/user32/button.c`
- **Purpose:** Implements button-class control behavior (push, check, radio, group, ownerdraw/userbutton) and painting/state transitions.
- **Important symbols/configuration:** `ButtonWndProc_common`, per-type painters (`PB_Paint`, `CB_Paint`, `GB_Paint`, `UB_Paint`, `OB_Paint`), state bits (`BST_*`, `BUTTON_BTNPRESSED`), extra-window offsets (`STATE_GWL_OFFSET`, `HFONT_GWL_OFFSET`, `HIMAGE_GWL_OFFSET`), `maxCheckState[]`, `btnPaintFunc[]`.
- **Dependencies:** Heavy USER/GDI message and drawing APIs; parent notifications via `WM_COMMAND` (`BN_*`); internal `NtUser*` calls; shared helpers from `controls.h` (`set_control_clipping`).
- **Integration role:** Core implementation behind standard `BUTTON` class semantics expected by Win32 apps.
- **Risks:** Many compatibility edge cases noted in TODOs (incomplete message/notification parity); behavior is highly message-order sensitive (capture/focus/keyboard paths).
- **Study notes:** Start from `ButtonWndProc_common` switch flow, then trace `BM_*` handlers and per-style paint functions.

### `sources/gaming/wine/dlls/user32/class.c`
- **Purpose:** Implements window class registration/query/unregistration and ANSI/Unicode wrappers.
- **Important symbols/configuration:** `RegisterClassExA/W`, `GetClassInfoExA/W`, `UnregisterClassW`, class-name initialization helpers, menu-name marshalling helpers (`alloc_menu_nameA/W`, `set_menu_nameA/W`), activation-context class redirection via `get_class_version`.
- **Dependencies:** `NtUser*Class*` syscalls, atom/name conversion APIs, activation context APIs, optional comctl/uxtheme loading.
- **Integration role:** Front door for class metadata lifecycle and class redirection/versioning behavior.
- **Risks:** Menu-name memory ownership is subtle; activation-context redirection and module-loading paths can diverge from native if edge cases are missed.
- **Study notes:** Focus on the `get_class_version()` path to understand side-by-side/class redirection behavior.

### `sources/gaming/wine/dlls/user32/clipboard.c`
- **Purpose:** Clipboard data handling plus drag-and-drop data-object plumbing (including synthesized formats and marshaling across process boundaries).
- **Important symbols/configuration:** `marshal_data`, `unmarshal_data`, `render_synthesized_format`, `GetClipboardData`, `SetClipboardData`, global `clipboard_cs`, `dnd_data_object`; COM types `IDataObject` and `IEnumFORMATETC` implementations.
- **Dependencies:** USER clipboard syscalls (`NtUser*Clipboard*`), GDI metafile/bitmap APIs, NLS codepage APIs, OLE/COM (`IDataObject`, `IDropTarget`, `IStream`, unmarshaling).
- **Integration role:** Bridges Win32 clipboard semantics with Wine server transport and X/desktop drag-drop paths.
- **Risks:** Complex ownership/lifetime of `HGLOBAL`/GDI objects; partial COM implementation (`E_NOTIMPL`/advises not supported); format synthesis correctness depends on locale/codepage and data validity checks.
- **Study notes:** Follow data lifecycle in order: set→marshal→server, get→server→unmarshal/cache, then synthesized format generation.

### `sources/gaming/wine/dlls/user32/combo.c`
- **Purpose:** Implements combobox control logic, including embedded edit/listbox management, drawing, dropdown behavior, and message dispatch.
- **Important symbols/configuration:** `ComboWndProc_common`, `HEADCOMBO`, geometry helpers (`CBCalcPlacement`, `CBResetPos`), dropdown handlers (`CBDropDown`, `CBRollUp`), state flags (`CBF_*`), child IDs (`ID_CB_LISTBOX`, `ID_CB_EDIT`).
- **Dependencies:** Relies on child `Edit`/`ComboLBox` windows, owner notifications (`CBN_*`, owner-draw `WM_DRAWITEM`/`WM_MEASUREITEM`), and `NtUser*` windowing calls.
- **Integration role:** Composite control orchestration layer translating Win32 combo messages (`CB_*`) into edit/listbox operations.
- **Risks:** Many state transitions (capture/focus/dropdown/edit sync) can regress easily; owner-draw sizing and dropped-rect resizing logic is sensitive.
- **Study notes:** Track `wState` mutations first, then map each `CB_*` message to listbox/edit side effects.

### `sources/gaming/wine/dlls/user32/controls.h`
- **Purpose:** Shared internal header for user32 controls and control-related cross-module contracts.
- **Important symbols/configuration:** Common wndproc declarations (`ButtonWndProc_common`, `ComboWndProc_common`, etc.), WOW handler ABI structs (`wow_handlers16`, `wow_handlers32`), combo internal flags and `HEADCOMBO`, dialog info `DIALOGINFO`.
- **Dependencies:** Includes `ntuser.h`; consumed by multiple user32 control modules.
- **Integration role:** Defines internal interfaces and state layouts that keep control implementations and WOW glue consistent.
- **Risks:** ABI/layout mismatches are high impact (explicit comment: must match `user.exe` structures).
- **Study notes:** Treat this as the canonical map for combo/button/listbox/edit shared types and function entry points.

### `sources/gaming/wine/dlls/user32/cursoricon.c`
- **Purpose:** Cursor/icon/bitmap loading, decoding, conversion, copying, and creation across resources/files (`.ico`, `.cur`, `.ani`, DIB, PNG).
- **Important symbols/configuration:** `LoadImageW/A`, `CURSORICON_Load`, `CreateIconFromResourceEx`, `create_icon_frame`, `CURSORICON_FindBestIcon/Cursor`, PNG path (`load_png`), ANI parser (`CURSORICON_CreateIconFromANI`), bitmap load path (`BITMAP_Load`).
- **Dependencies:** `libpng`, GDI bitmap/DC APIs, resource APIs (`FindResource/LoadResource`), user object syscalls (`NtUserCreateCursorIcon`, `NtUserSetCursorIconData`, etc.).
- **Integration role:** Central image-loading backend used by Win32 APIs (`LoadIcon`, `LoadCursor`, `CopyImage`, `CreateIconIndirect`, `LoadBitmap`).
- **Risks:** Parser/size-validation complexity (resource/file offsets, DIB headers, ANI chunk walking); partial feature gaps noted (e.g., some unsupported formats/flags).
- **Study notes:** Read in layers: selection logic (best match) → decode/convert (PNG/DIB/ANI) → object creation (`NtUserSetCursorIconData`).

