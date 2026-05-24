# Research: sources/gaming/wine/dlls/shell32/tests/systray.c

Source group: `group-019468-8cfd3e8bd4e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/shell32/tests/shlview.c`

**Purpose**
- Large conformance test suite for `IShellView`/`CDefView` behavior in `shell32`, focused on desktop-folder view creation, folder-view APIs, menu integration, and cross-version message/return-code differences.

**Important symbols / configuration**
- Message-capture harness: `listview_subclass_proc()`, `subclass_listview()`, `sequences`, `get_msg_count()`, `verify_msgs_in_()`.
- Local COM stubs:
- `IDataObjectImpl` (mostly `E_NOTIMPL`, refcounted).
- `IShellBrowserImpl` and separate static `test_shellbrowser` vtable.
- Core test helpers: `create_interfaces()`, `destroy_interfaces()`.
- Main test blocks:
- `test_CreateViewWindow`, `test_IFolderView`, `test_GetItemObject`, `test_IShellFolderView`, `test_IOleWindow`,
  `test_GetSetCurrentViewMode`, `test_IOleCommandTarget`, `test_SHCreateShellFolderView`,
  `test_SHCreateShellFolderViewEx`, `test_newmenu`, `test_folder_flags`.
- Compatibility expectations are encoded with `broken(...)`, `todo_wine`, `win_skip`, and `if (0)` crash-doc blocks.

**Dependencies**
- Win32/Shell COM interfaces: `IShellView`, `IFolderView(2)`, `IShellFolderView`, `IOleCommandTarget`, `IDropTarget`, `IShellExtInit`, `IContextMenu3`, `IObjectWithSite`.
- Shell APIs: `SHGetDesktopFolder`, `SHCreateShellFolderView(Ex)`, `SHParseDisplayName`, `SHGetKnownFolderIDList`.
- UI coupling to listview message constants (`LVM_*`, `WM_*`) and Wine test infra (`wine/test.h`, `msg.h`).

**Integration role**
- Acts as behavioral spec for Wine’s shell view implementation against Windows variants (NT4/XP/2003/Vista/7+).
- Verifies both API-level HRESULT/reference-count semantics and lower-level listview message side effects.

**Risks / fragility**
- Highly version-sensitive: expected message sequences and return values vary widely.
- Relies on child-window class hierarchy heuristics (`DUIViewWndClassName` / `DirectUIHWND` / `CtrlNotifySink`) that may break on shell UI changes.
- Several known native crash paths are documented but disabled (`if (0)`), indicating dangerous edge cases if re-enabled.

**Study notes**
- Good reference for real-world `IFolderView_SetCurrentViewMode()` mapping inconsistencies by OS family.
- `test_newmenu()` is useful for understanding `CLSID_NewMenu` initialization and when “New” menu should be suppressed (e.g., virtual folders).
- `test_folder_flags()` clarifies practical behavior of `IFolderView2_SetCurrentFolderFlags(mask, flags)` mask filtering.

---

## FILE: `sources/gaming/wine/dlls/shell32/tests/string.c`

**Purpose**
- Tests legacy shell32 ordinal export `StrRetToStrNAW` (proc ordinal `96`), mainly Unicode-path conversion from `STRRET` to destination buffer.

**Important symbols / configuration**
- Dynamic binding: `pStrRetToStrNAW = GetProcAddress(hShell32, (LPSTR)96)`.
- Helper: `CoDupStrW()` allocates `WCHAR*` with `CoTaskMemAlloc`.
- `test_StrRetToStringNW()` validates:
- `STRRET_WSTR`, `STRRET_CSTR`, `STRRET_OFFSET`.
- Invalid `uType` handling with buffer size `0` and non-zero.
- ANSI path (`test_StrRetToStringNA`) is placeholder (`FIXME`), not implemented.

**Dependencies**
- COM init (`CoInitialize` / `CoUninitialize`) and shell32 module handle.
- `STRRET`, `ITEMIDLIST`, and character conversion APIs.

**Integration role**
- Guards behavior of an old compatibility surface used by shell extension code paths that consume `STRRET`.

**Risks / fragility**
- Ordinal-based lookup is brittle/documentation-light.
- Tests intentionally skip known-crash scenarios on old Windows (NULL dest test disabled).
- Incomplete ANSI coverage leaves partial confidence.

**Study notes**
- Useful minimal map of expected `STRRET` conversion semantics, including non-failing behavior for invalid `uType`.
- Highlights historical platform split (`GetVersion()` check for Win9x vs NT line).

---

## FILE: `sources/gaming/wine/dlls/shell32/tests/systray.c`

**Purpose**
- Verifies `Shell_NotifyIcon[A/W]` behavior around `NOTIFYICONDATA.cbSize` handling and delete/error semantics.

**Important symbols / configuration**
- Test window setup (`MyTestWnd`) to host tray icon callbacks.
- Optional wide entrypoint via `pShell_NotifyIconW = GetProcAddress("Shell_NotifyIconW")`.
- `test_cbsize()` flow:
- Add icon with `*_V1_SIZE`.
- Delete with intentionally invalid `cbSize = 3` (expected to still work).
- Delete again with full struct size (expected failure + `E_FAIL`/`ERROR_TIMEOUT`).

**Dependencies**
- Win32 window/message loop, `shellapi.h`, `LoadIconA`, `Shell_NotifyIconA/W`.

**Integration role**
- Ensures Wine tray icon layer tolerates legacy struct sizes like Windows and returns expected errors when icon is absent.

**Risks / fragility**
- Environment/session dependent error codes (`ERROR_SUCCESS` vs `ERROR_NO_TOKEN`, `E_FAIL` vs `ERROR_TIMEOUT`).
- Depends on running shell/tray infrastructure and message pump behavior.

**Study notes**
- Strong example of compatibility testing for lenient `cbSize` parsing.
- Mirrors A/W behavior to catch divergence between Unicode and ANSI entrypoints.

