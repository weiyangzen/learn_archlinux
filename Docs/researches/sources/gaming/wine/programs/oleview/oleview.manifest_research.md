# Research: sources/gaming/wine/programs/oleview/oleview.manifest

Source group: `group-020389-dbd3eabce829`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/programs/oleview/Makefile.in`
- **Purpose:** Build recipe for Wine’s `oleview.exe` program module.
- **Important symbols/configuration:** `MODULE=oleview.exe`, `EXTRADLLFLAGS=-mwindows` (GUI subsystem), source list (`details.c`, `interface.c`, `oleview.c`, `pane.c`, `tree.c`, `typelib.c`, `oleview.rc`).
- **Dependencies:** Links/imports `uuid`, `comdlg32`, `comctl32`, `shell32`, `oleaut32`, `ole32`, `user32`, `advapi32`.
- **Integration role:** Defines the unit boundary and required Win32/COM DLL surface for all implementation files.
- **Risks:** Missing/incorrect import libs will fail at link/runtime; GUI subsystem flag means no console diagnostics by default.
- **Study notes:** Use this file first to identify compile units and cross-file ownership.

## `sources/gaming/wine/programs/oleview/details.c`
- **Purpose:** Right-side “details” pane logic: static text + tab control + registry tree population for selected main-tree item.
- **Important symbols/configuration:** Global `DETAILS details`; key routines `RefreshDetails`, `CreateRegPath` consumption, recursive registry walker `CreateRegRec`; tab management for Registry/Implementation/Activation.
- **Dependencies:** Win32 tree/tab controls, registry APIs (`RegEnum*`, `RegOpenKeyW`, `RegQueryValueW`), shared globals (`globals`, `ITEM_INFO`, tree flags from `main.h`).
- **Integration role:** Called from tree selection changes; reflects current item metadata and builds registry expansion graph (including linked AppID/ProgID/TypeLib/ProxyStub paths).
- **Risks:** Heavy fixed-size buffer manipulation (`wsprintfW`, `memmove`, manual truncation), fragile assumptions around registry data formats, and limited error handling may produce truncation or malformed display.
- **Study notes:** Follow `RefreshDetails -> CreateReg -> CreateRegRec` as the main control/data flow.

## `sources/gaming/wine/programs/oleview/interface.c`
- **Purpose:** Interface viewer dialogs for selected COM interfaces, including specialized handlers for `IPersist` and `IPersistStream`.
- **Important symbols/configuration:** `IsInterface`, `InterfaceViewer`, `GetInterface`, dialog proc `InterfaceViewerProc`; hard-coded IID dispatch for `{00000109...}` and `{0000010C...}`.
- **Dependencies:** Tree selection state, `ITEM_INFO` (`clsid`, `pU`), COM `QueryInterface`, IPersistStream methods, resource dialogs/controls.
- **Integration role:** Invoked by `IDM_VIEW` in main menu path when selected item is flagged `INTERFACE`.
- **Risks:** Minimal validation around selected item and COM pointers; potential behavior bug in IsDirty label mapping (`S_OK` currently maps to `False`, else `True`).
- **Study notes:** Good entry point for understanding per-interface UX customization and object-instance coupling.

## `sources/gaming/wine/programs/oleview/main.h`
- **Purpose:** Central shared header defining constants, structs, globals, flags, and cross-module function prototypes.
- **Important symbols/configuration:** `GLOBALS`, `TREE`, `ITEM_INFO`, `DETAILS`, `TYPELIB`, `TYPELIB_DATA`; flags `REGTOP`, `REGPATH`, `SHOWALL`, `INTERFACE`; IDs like `TREE_WINDOW`, `TAB_WINDOW`.
- **Dependencies:** Win32 headers (`windows.h`, `commctrl.h`, `winreg.h`, COM headers) and `resource.h`.
- **Integration role:** Contract layer across all source files; establishes object lifetimes and UI handle ownership model.
- **Risks:** Shared mutable globals increase coupling and make reentrancy/thread-safety weak; fixed `MAX_LOAD_STRING` patterns constrain long-path/large-string handling.
- **Study notes:** Keep this open while reading `.c` files; most control-flow decisions hinge on `ITEM_INFO.cFlag`.

## `sources/gaming/wine/programs/oleview/oleview.c`
- **Purpose:** Main application bootstrap, top-level window procedure, menu/toolbar/status behavior, and command routing.
- **Important symbols/configuration:** Global `GLOBALS globals`; `WinMain`, `WndProc`, `InitApplication`, `InitInstance`, `MenuCommand`, `RefreshMenu`; class-context toggles in `globals.dwClsCtx`.
- **Dependencies:** COM init (`OleInitialize`), tree/details/pane/typelib modules, registry edits for DCOM settings, shell (`ShellAboutW`), common dialogs.
- **Integration role:** Orchestrator: creates split UI, forwards selection-dependent actions (`CreateInst`, `ReleaseInst`, `InterfaceViewer`, `CreateTypeLibWindow`), controls command enablement.
- **Risks:** Uses HKLM writes for system config (permissions/side effects), mutable class-context bit-toggling logic is brittle, and clipboard/object tag generation mutates CLSID buffer temporarily.
- **Study notes:** `MenuCommand` is the feature map; pair with `RefreshMenu` to understand state-dependent UI availability.

## `sources/gaming/wine/programs/oleview/oleview.manifest`
- **Purpose:** App manifest enabling modern common controls and DPI awareness.
- **Important symbols/configuration:** `assemblyIdentity name="Wine.Oleview"`, dependency on `Microsoft.Windows.Common-Controls 6.0.0.0`, `<dpiAware>true</dpiAware>`.
- **Dependencies:** Loaded via `RT_MANIFEST` in resources.
- **Integration role:** Affects runtime visual style and scaling behavior without code changes.
- **Risks:** `dpiAware=true` is system-DPI-aware, not per-monitor-v2; potential scaling issues on mixed-DPI displays.
- **Study notes:** Confirms why comctl32 v6 features/styles are expected by tree/tab/toolbar UI.

## `sources/gaming/wine/programs/oleview/oleview.rc`
- **Purpose:** Defines menus, strings, dialogs, accelerator, manifest and bitmap resource bindings.
- **Important symbols/configuration:** Main `IDM_MENU`, typelib window `IDM_TYPELIB`, dialogs (`DLG_CREATEINSTON`, `DLG_SYSCONF`, interface viewers), string table for status/help/error text, `F5` accelerator.
- **Dependencies:** `resource.h` IDs and external assets (`oleview.manifest`, `toolbar.bmp`).
- **Integration role:** UI text/layout contract consumed by `oleview.c`, `details.c`, `interface.c`, `typelib.c`.
- **Risks:** Some menu items are present but functionally incomplete/disabled (e.g., hidden categories toggle, bind/type-info flow); localization/comments imply partial translation constraints.
- **Study notes:** Best source to map command IDs to user-facing behavior and status-bar help text.

## `sources/gaming/wine/programs/oleview/pane.c`
- **Purpose:** Generic split-pane container with draggable vertical divider; reused by main window and typelib window.
- **Important symbols/configuration:** `PANE` state stored via window menu/ID slot; `GetSplitPos`, `DrawSplitMoving`, `PaneProc`; helper APIs `CreatePanedWindow`, `SetLeft`, `SetRight`.
- **Dependencies:** Win32 mouse/capture/cursor APIs, child-window resizing, `UpdateData` callback for typelib tree selection notifications.
- **Integration role:** Layout engine for side-by-side tree/detail editors.
- **Risks:** Storing `PANE*` in `HMENU` (child ID field) is unconventional and fragile; limited guardrails if left/right children are unset during size/move.
- **Study notes:** Divider rendering uses XOR `InvertRect`; movement feedback is immediate and old-school Win32.

## `sources/gaming/wine/programs/oleview/resource.h`
- **Purpose:** Numeric ID registry for strings, commands, dialogs, and controls.
- **Important symbols/configuration:** Command IDs (`IDM_*`), string IDs (`IDS_*`), dialog/control IDs (`DLG_*`, `IDC_*`), toolbar/accelerator IDs.
- **Dependencies:** Included by C code and RC file.
- **Integration role:** Shared ABI between resources and message handlers.
- **Risks:** ID collisions or edits without synchronized RC/C updates will cause wrong command dispatch/UI binding.
- **Study notes:** Use as lookup table when tracing `WM_COMMAND` and `LoadStringW` calls.

## `sources/gaming/wine/programs/oleview/toolbar.bmp`
- **Purpose:** Bitmap strip backing toolbar button icons.
- **Important symbols/configuration:** Binary BMP resource, referenced as `IDB_TOOLBAR`; `CreateToolbarEx` uses image indices `0..5`.
- **Dependencies:** Loaded by resource system and toolbar control.
- **Integration role:** Visual affordances for Bind/TypeLib/RegEdit/Create/Release/View actions.
- **Risks:** Legacy bitmap-strip approach is DPI-limited and theme-inflexible; corrupted/incorrect dimensions break icon mapping.
- **Study notes:** If replacing icons, keep strip order aligned with `TBBUTTON` index usage in `InitInstance`.

## `sources/gaming/wine/programs/oleview/tree.c`
- **Purpose:** Main object tree population, item metadata lifecycle, COM instance create/release, and registry-path synthesis.
- **Important symbols/configuration:** Global `TREE tree`; allocation helper `CreateITEM_INFO`; population stages `AddBaseEntries`, `AddCOMandAll`, `AddApplicationID`, `AddTypeLib`, `AddInterfaces`, `AddComponentCategories`; instance ops `CreateInst`/`ReleaseInst`.
- **Dependencies:** Registry traversal (`HKCR` branches), COM activation (`CoCreateInstance`, `CoCreateInstanceEx`, `QueryInterface`), UI callbacks to `RefreshMenu`/`RefreshDetails`.
- **Integration role:** Core model builder linking registry/COM state to visible tree nodes and node flags.
- **Risks:** Complex registry iteration has brittle control flow (some `break` paths can terminate broader scans early), fixed-size string assembly, and heavy manual memory management for `ITEM_INFO`.
- **Study notes:** `ITEM_INFO.cFlag` drives most behavior; examine `TVN_DELETEITEMW` cleanup path to understand ownership and leak prevention.

## `sources/gaming/wine/programs/oleview/typelib.c`
- **Purpose:** Type library viewer/exporter: loads `ITypeLib`, builds navigable tree, generates IDL-like text, and supports save-as `.idl`.
- **Important symbols/configuration:** Global `TYPELIB typelib`; `TYPELIB_DATA` text buffers; major pipeline `PopulateTree` with helpers `EnumVars`, `EnumFuncs`, `EnumEnums`, `EnumImplTypes`, `CreateTypeInfo`, `CreateInterfaceInfo`, `CreateCoclassHeader`, `AddPredefinitions`, `AddIdlData`.
- **Dependencies:** COM type-info APIs (`ITypeLib`, `ITypeInfo`, `TYPEATTR`, `FUNCDESC`, `VARDESC`), variant/string conversion, pane and statusbar/menu plumbing.
- **Integration role:** Separate top-level window (`TYPELIB` class) launched from main menu or object selection (`IDM_VIEW`), with dual-pane tree/text inspection.
- **Risks:** Very allocation-heavy string building (`realloc` per append), partial error handling, and potential memory/resource leaks in some conversion branches; output is best-effort, not strict MIDL fidelity.
- **Study notes:** Read `PopulateTree` first, then function/var enum helpers. This file contains most semantic transformation logic in oleview.

