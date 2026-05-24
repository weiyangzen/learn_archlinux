# Research: sources/gaming/wine/dlls/shell32/tests/shlfolder.c

Source group: `group-019467-b370d23b313a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shell32/tests/shlfolder.c`

- **Purpose**
  - Large Wine conformance test suite for `shell32` shell-folder behavior (`IShellFolder`, `IShellItem`, `IShellItemArray`, `IDataObject`, context menus, PIDLs, notifications, folder path APIs).
  - Encodes expected Windows behavior across versions (`broken()`, `todo_wine`, XP/Vista/Win7+ branches), so Wine can match native quirks.

- **Important symbols / configuration**
  - Dynamic API binding via `init_function_pointers()` for optional exports like `SHCreateItemFromIDList`, `SHGetNameFromIDList`, `SHCreateDefaultContextMenu`, `SHGetPathFromIDListEx`, `SHGetSetFolderCustomSettings`, `SHBindToFolderIDListParent`.
  - Core helpers: `make_wstr()`, `myPathAddBackslashW()`, `CreateFilesFolders()/Cleanup()`, `check_window_exists()`, `verify_pidl()`.
  - Extensive test entrypoints: `test_ParseDisplayName`, `test_GetAttributesOf`, `test_SHCreateShellItem*`, `test_SHGetIDListFromObject`, `test_DataObject`, `test_SHChangeNotify`, `test_copy_paste`, etc.
  - `START_TEST(shlfolder)` initializes OLE (`OleInitialize`) and runs all test blocks serially.

- **Dependencies**
  - Win32 shell/COM stack: `shell32`, `shlwapi`, OLE (`oleauto`, `ocidl`), registry APIs, clipboard APIs, window/message loop, filesystem APIs, PIDL helpers (`IL*`).
  - Uses Wine test harness macros (`ok`, `skip`, `todo_wine`, `broken`, `trace`).

- **Integration role**
  - Acts as executable specification for Wine `shell32` compatibility.
  - Guards behavior for parsing, binding, attributes, display names, shell item identity/equality, shell data-object formats, context-menu verbs, and change notifications.
  - Documents undocumented/native-observed behavior (e.g., attribute propagation quirks, `CallForAttributes`, PIDL layout assumptions, context menu command IDs).

- **Risks / fragility**
  - Heavy environment assumptions (`C:\...`, Desktop/My Documents availability, registry write access, Explorer windows, clipboard state, locale/resource behavior).
  - Side effects: creates/deletes files and directories, writes registry keys, opens Explorer windows, mutates clipboard; failure cleanup can cascade.
  - Version-sensitive assertions are numerous; changes in native behavior can cause false failures without clear regressions.
  - Timing-sensitive paths (`Sleep`, message polling in `SHChangeNotify`) can be flaky on slow/loaded systems.

- **Study notes**
  - Best read by API cluster: parsing/binding, PIDL semantics, shell-item creation, data object/clipboard, context menus, notifications.
  - `todo_wine` markers highlight known compatibility gaps and useful implementation backlog.
  - The custom mock objects (`IPropertyBag`, `IUnknownImpl`, `IFileSystemBindData`) are key to understanding expected COM query paths and binder behavior.

