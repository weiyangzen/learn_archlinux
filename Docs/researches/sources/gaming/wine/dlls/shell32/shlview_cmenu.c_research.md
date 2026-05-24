# Research: sources/gaming/wine/dlls/shell32/shlview_cmenu.c

Source group: `group-019444-feb001671b71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/shell32/shlview_cmenu.c`
- **Purpose:** Implements shell view context menus for both selected items and folder background, via a shared `ContextMenu` COM object exposing `IContextMenu3`, `IShellExtInit`, and `IObjectWithSite`.
- **Important symbols/configuration:** `FCIDM_BASE` and `VERB_ID_OFFSET` for command ID mapping; `ContextMenu` state (`parent`, `pidl/apidl/cidl`, `verbs`, `filetype`, `desktop`); menu builders `ItemMenu_QueryContextMenu()` / `BackgroundMenu_QueryContextMenu()`; executors `ItemMenu_InvokeCommand()` / `BackgroundMenu_InvokeCommand()`; file operations `do_copy()`, `do_paste()`, `DoDelete()`, `DoNewFolder()`; property sheet flow `DoOpenProperties()` + `file_properties_proc()`.
- **Dependencies:** Win32 COM shell interfaces (`IShellFolder`, `IShellView`, `IShellBrowser`, `IDataObject`, `IPersistFolder2`, `ISFHelper`), clipboard formats (`CFSTR_SHELLIDLISTW`, `CF_HDROP`, `CFSTR_PREFERREDDROPEFFECTW`), registry APIs for verb discovery, internal PIDL helpers (`_IL*`), resource IDs from `shresdef.h`.
- **Integration role:** Core bridge between shell UI menu interactions and actual folder/item actions (rename/delete/cut/copy/paste/properties/custom verbs), including extension-driven property pages and registry-defined verbs.
- **Risks:** Several stubs (`HandleMenuMsg`, `HandleMenuMsg2`, `IShellExtInit_Initialize`, `IObjectWithSite` methods) reduce compatibility; `do_paste()` has error-path lifetime risks (e.g., `dst_folder` not obviously released on all exits); heavy manual memory/realloc patterns without full OOM-hardening; some features explicitly TODO (directory size, “Open with change”, `shellex` verb enumeration).
- **Study notes:** Verify COM lifetime/release paths in `do_paste()` and constructor/destructor symmetry; test multi-select mixed-type behavior in `build_verb_list()`; validate command ID ranges against menu resource changes; map property dialog control IDs back to `shresdef.h`.

## `sources/gaming/wine/dlls/shell32/shpolicy.c`
- **Purpose:** Provides policy lookup for `SHRestricted()` using a static mapping table of `RESTRICTIONS` IDs to `HKCU\...\Policies\<App>\<Key>`.
- **Important symbols/configuration:** `POLICYDATA` table `sh32_policy_table[]`; `SHELL_NO_POLICY` cache sentinel; application scopes (`Explorer`, `ActiveDesktop`, `WinOldApp`, `AddRemoveProgs`); exported `SHRestricted()` and `SHInitRestricted()`.
- **Dependencies:** Registry APIs (`RegOpenKeyA`, `RegQueryValueExA`), shell restriction constants from `shlobj.h`, Unicode-mode check via `SHELL_OsIsUnicode()`.
- **Integration role:** Central policy gate used by shell32 features to enable/disable UI/actions according to Windows policy keys.
- **Risks:** Cache is mutable global state with no synchronization; cache is only populated on successful read (missing keys repeatedly hit registry); `SHInitRestricted()` does not actually preload cache despite comments; ANSI registry path/query usage may diverge from Unicode-first behavior in edge locales.
- **Study notes:** Cross-check each `REST_*` entry against current Windows semantics; audit callers for assumptions about cache freshness; evaluate whether cache reset/invalidation is needed for runtime policy changes.

## `sources/gaming/wine/dlls/shell32/shresdef.h`
- **Purpose:** Central resource ID contract for shell32 strings, menus, dialogs, controls, bitmaps, icons, and AVI resources.
- **Important symbols/configuration:** `MENU_SHV_FILE` (used by item context menus), `IDD_FILE_PROPERTIES`/`IDD_FOLDER_PROPERTIES`, `IDC_FPROP_*` controls, built-in verb strings (`IDS_VERB_EXPLORE/OPEN/PRINT/RUNAS`), extensive `IDI_SHELL_*` icon IDs intended to match native numbering.
- **Dependencies:** Included broadly by shell32 C modules and resource scripts; IDs must stay aligned with `.rc` resources and registry-referenced strings (noted for recycle bin name).
- **Integration role:** Compile-time linkage between UI code and localized/assets resources; changing IDs can silently break dialogs, menus, icons, or extension behavior.
- **Risks:** High maintenance surface and collision risk; native-ID compatibility constraints limit refactoring freedom; comments indicate partial/placeholder assets (AVI/toolbars) that can affect fidelity.
- **Study notes:** Treat this file as ABI-like within shell32; when editing, grep all usages first; validate IDs in both code and resource compiler outputs.

## `sources/gaming/wine/dlls/shell32/systray.c`
- **Purpose:** Implements `Shell_NotifyIconA/W` by normalizing input and forwarding notification payloads to tray window (`Shell_TrayWnd`) via `WM_COPYDATA`.
- **Important symbols/configuration:** Internal wire format `struct notify_data` + `notify_data_icon`; strict `NOTIFYICONDATA*_SIZE` validation; bitmap extraction helpers `get_bitmap_info()` / `fill_icon_info()`; stub `Shell_NotifyIconGetRect()`.
- **Dependencies:** User32/GDI APIs (`FindWindowExW`, `SendMessageW`, `GetIconInfo`, `GetObjectW`, `GetBitmapBits`), shell API structures/flags (`NIF_*`, `NIM_SETVERSION`, `NIIF_*`), tray host implemented elsewhere.
- **Integration role:** Compatibility shim between app-side shell API calls and Wine’s tray host process, including serialization of icon/balloon bitmap data for cross-process transport.
- **Risks:** `Shell_NotifyIconGetRect` unimplemented; bitmap marshaling is fragile and manual (size math, pointer advances, legacy `GetBitmapBits`); possible handle-size concerns from `HandleToLong`; behavior depends on class name `Shell_TrayWnd` existing.
- **Study notes:** Add tests for mixed `cbSize` variants and `NIF_INFO`/custom balloon icons; review buffer offset math in balloon icon path; confirm parity with Windows for error codes and ignored fields.

