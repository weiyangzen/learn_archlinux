# Research: sources/gaming/wine/dlls/shell32/shlfsbind.c

Source group: `group-019443-eb73021b83e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shell32/shlfileop.c`

- **Purpose**
  - Implements legacy file ops (`SHFileOperationA/W`, `SHCreateDirectoryEx*`, delete/move/copy helpers) plus a partial modern `IFileOperation` engine.
  - Handles shell UI confirmations, recursive delete/copy/move logic, wildcard expansion, and shell change notifications.

- **Important symbols / configuration**
  - Core structs: `FILE_OPERATION`, `FILE_ENTRY`, `FILE_LIST`, `file_operation` (COM object for `IFileOperation`).
  - Key helpers: `parse_file_list()`, `do_copy_move()`, `delete_files()`, `rename_files()`, `SHELL_ConfirmDialogW()`.
  - Legacy DE_* return codes (`DE_SAMEFILE`, `DE_DESTSUBTREE`, etc.) are used for Win32-compatible behavior.
  - Flag handling: partial support for `FOF_*`; unsupported flags are logged via `FIXME`.

- **Dependencies**
  - Heavy Win32/Shell APIs: `CreateDirectoryW`, `MoveFileExW`, `CopyFileW`, `SHChangeNotify`, `IShellItem`, `IFileOperationProgressSink`.
  - Uses Wine internals (`wine/list.h`, shell resource IDs, PIDL/item creation helpers).

- **Integration role**
  - Central execution path for shell copy/move/delete semantics used by explorer-like actions and app compatibility.
  - Bridges old API (`SHFileOperation`) and newer COM API (`IFileOperation`) with shared filesystem effects and notifications.

- **Risks / gaps**
  - Many `IFileOperation` methods are stubs; only move-oriented path is meaningfully implemented.
  - Path handling is `MAX_PATH`-bounded in many places; long-path and edge cases may diverge from Windows.
  - Some UI/error paths are acknowledged but not implemented (e.g., proper system error dialogs in `SHCreateDirectoryExW`).
  - Mixed legacy return conventions (`ERROR_*` vs `DE_*`) are easy to mishandle in callers.

- **Study notes**
  - Track execution from `SHFileOperationW()` → parser (`parse_file_list`) → op dispatcher (`copy_move_files` / `delete_files` / `rename_files`).
  - For modern behavior, focus on `add_operation()` + `perform_file_operations()` + sink callbacks order.

---

## `sources/gaming/wine/dlls/shell32/shlfolder.c`

- **Purpose**
  - Shared shell-folder utilities: PIDL parsing/binding, child display-name retrieval, item attribute computation, column/details helpers, and some shell exports.

- **Important symbols / configuration**
  - Binding/creation: `SHELL32_CoCreateInitSF()`, `SHELL32_BindToChild()`, `SHELL32_ParseNextElement()`.
  - Attributes: `SHELL32_GetItemAttributes()` (maps file/PIDL info to `SFGAO_*` flags).
  - UI-level exports: `SHOpenFolderAndSelectItems()`, `SHGetSetFolderCustomSettings()` (limited write support).
  - Desktop.ini integration via `SHELL32_GetCustomFolderAttribute*()`.

- **Dependencies**
  - COM shell interfaces (`IShellFolder`, `IPersistFolder(3)`, `IShellWindows`, `IDispatch`), PIDL helpers (`IL*`, `_IL*`), INI/profile APIs, path APIs.

- **Integration role**
  - Core glue used by many folder implementations to bind deeper objects, resolve names/attributes, and interact with Explorer windows.
  - Provides compatibility behavior for shell namespace traversal and metadata presentation.

- **Risks / gaps**
  - Several exports are stubs (`SHCreateLinks`, `SHLimitInputEdit`, partial `SHGetSetFolderCustomSettings`).
  - Attribute logic mixes inferred/default flags and filesystem queries; virtual/non-filesystem nodes can be subtle.
  - `SHOpenFolderAndSelectItems()` relies on Explorer IPC (`WM_COPYDATA`, magic payload) and timing loops.

- **Study notes**
  - Read `SHELL32_BindToChild()` with PIDL kinds (GUID/value/filesystem) to understand namespace dispatch.
  - `SHELL32_GetItemAttributes()` is key for why views/context menus expose or hide verbs/capabilities.

---

## `sources/gaming/wine/dlls/shell32/shlfsbind.c`

- **Purpose**
  - Implements `IFileSystemBindData` object and constructor that packages `WIN32_FIND_DATAW` into a bind context for parse/bind operations.

- **Important symbols / configuration**
  - COM object: `FileSystemBindData` with vtbl (`QueryInterface/AddRef/Release`, `SetFindData/GetFindData`).
  - Factory: `IFileSystemBindData_Constructor()` creates `IBindCtx`, sets `BIND_OPTS` (`grfMode = STGM_CREATE`), registers `"File System Bind Data"` parameter.

- **Dependencies**
  - COM bind APIs (`CreateBindCtx`, `IBindCtx_SetBindOptions`, `IBindCtx_RegisterObjectParam`), shell32 main headers.

- **Integration role**
  - Supplies optional file metadata hints during shell parsing/binding without immediate filesystem re-query.

- **Risks / gaps**
  - Narrow scope: only `IFileSystemBindData`; no broader bind-param ecosystem here.
  - Caller must pass/use returned bind context correctly; otherwise object has no effect.

- **Study notes**
  - This file is small and self-contained; best read alongside callers that pass bind contexts into `ParseDisplayName`.

---

## `sources/gaming/wine/dlls/shell32/shlmenu.c`

- **Purpose**
  - Implements legacy file-menu APIs (`FileMenu_*`, `Shell_MergeMenus`) and a composite context-menu wrapper (`CompositeCMenu`) used to combine handlers.

- **Important symbols / configuration**
  - Menu state structs: `FMINFO`, `FMITEM`; lazy population via `FM_InitMenuPopup()`.
  - Owner-draw rendering: `FileMenu_MeasureItem()`, `FileMenu_DrawItem()`.
  - Menu composition: `Shell_MergeMenus()` with ID offset/separator rules.
  - COM aggregator: `CompositeCMenu` implementing `IContextMenu3` and dispatching to child menus by command-id offsets.
  - Creation APIs: `CDefFolderMenu_Create2()`, `SHCreateDefaultContextMenu()`.

- **Dependencies**
  - Win32 menu APIs (`InsertMenuItemW`, owner-draw notifications), shell folder enumeration, PIDL/image-list helpers, `IContextMenu(2/3)`.

- **Integration role**
  - Bridges shell item enumeration to UI menus and supports merged context menus in shell views/dialogs.
  - Provides compatibility surface for older shell32 ordinal exports.

- **Risks / gaps**
  - Many `FileMenu_*` exports are stubs or partial.
  - Global `bAbortInit` is process-wide mutable state; potential reentrancy/thread-safety concern.
  - Some memory ownership patterns are brittle (owner-draw item data and recursive submenu destruction).

- **Study notes**
  - For behavior bugs, inspect `FM_InitMenuPopup()` enumeration + `FileMenu_DeleteAllItems()` cleanup path.
  - For command routing issues, inspect `CompositeCMenu_GetIndexForCommandId()` and offsets setup in `QueryContextMenu`.

---

## `sources/gaming/wine/dlls/shell32/shlview.c`

- **Purpose**
  - Large default shell view (`SHELLDLL_DefView`) implementation: listview UI, menu merging, selection/open actions, drag-and-drop, notifications, and multiple COM interfaces.

- **Important symbols / configuration**
  - Main object: `IShellViewImpl` implementing `IShellView3`, `IFolderView2`, `IShellFolderView`, `IDropTarget`, `IDropSource`, `IOleCommandTarget`, `IViewObject`, `IShellFolderViewDual3`.
  - View lifecycle: `IShellView3_CreateViewWindow3()` → `ShellView_OnCreate()` → list setup/fill.
  - List handling: `ShellView_InitList()`, `ShellView_FillList()`, callbacks for `LVN_GETDISPINFO*`, sort comparators.
  - Change tracking: `SHChangeNotifyRegister` + `ShellView_OnChange()` incremental UI updates.
  - DnD routing: `drag_notify_subitem()` delegates drops to hovered subitem/parent drop target.

- **Dependencies**
  - Heavy COM shell/browser contracts (`IShellBrowser`, `ICommDlgBrowser`, `IShellFolder(2)`, `IShellItemArray`), common controls/listview, shell PIDL/menu helpers.

- **Integration role**
  - Core explorer-like view surface used by folder objects that rely on default DefView behavior.
  - Connects namespace data (`IShellFolder`) to interactive UI and browser host integration points.

- **Risks / gaps**
  - Many interface methods are stubs (`IFolderView2`, `IShellFolderView`, `IShellFolderViewDual3`, `IViewObject` portions).
  - Mixed legacy assumptions (ANSI-ish helpers, fixed columns, filesystem-focused sorting) may diverge for virtual folders.
  - Potential ownership/lifetime complexity around PIDLs stored in list item `lParam`, plus notification reentrancy.
  - Some menu text/resources are placeholders (`"dummy"` strings), indicating incomplete UX parity.

- **Study notes**
  - Start with message flow in `ShellView_WndProc()` and follow into `ShellView_OnNotify()`; most behavior lives there.
  - For COM surface completeness, compare implemented vtbl entries vs `FIXME` stubs to map missing functionality quickly.

