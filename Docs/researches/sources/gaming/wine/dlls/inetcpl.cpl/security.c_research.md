# Research: sources/gaming/wine/dlls/inetcpl.cpl/security.c

Source group: `group-018913-e3402b1b3267`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/inetcpl.cpl/security.c`

**Purpose**
- Implements the Security tab dialog procedure for Wine’s `inetcpl.cpl` (Internet Control Panel applet).
- Enumerates Internet security zones, populates zone list UI, and updates displayed security level/description when selection changes.

**Important Symbols / Configuration**
- `secdlg_data`: central per-dialog state (window handles, COM managers, zone arrays, image list, selection/level tracking).
- `url_templates[]` + `index_from_urltemplate()`: maps `URLTEMPLATE_*` values to trackbar/display index.
- `NUM_TRACKBAR_POS` (`5`): UI trackbar position count; used with reversed mapping (`NUM_TRACKBAR_POS - current_index`).
- `security_dlgproc()`: main message dispatcher.
- `security_on_initdialog()`: allocates state, initializes controls, creates image list, enumerates zones, and fills listview.
- `add_zone_to_listview()`: loads `ZONEATTRIBUTES`, filters `ZAFLAGS_NO_UI`, parses icon path (`"file#id"`), inserts row.
- `update_zone_info()` / `update_security_level()`: updates text controls and trackbar visibility/position.
- `security_enum_zones()` / `security_cleanup_zones()`: COM manager lifecycle.
- `security_on_destroy()`: frees arrays, image list, COM objects, and dialog user data.

**Dependencies**
- Win32 UI APIs: dialog/listview/trackbar (`winuser.h`, `prsht.h`, `commctrl.h`).
- URL security COM APIs: `IInternetSecurityManager`, `IInternetZoneManager`, `CoInternetCreate*` (`urlmon.h`).
- Registry/path/string helpers: `winreg.h`, `shlwapi.h` (`StrChrW`, `StrToIntW`).
- Resource strings/icons from module handle `hcpl` and control/resource IDs from `inetcpl.h`.
- Wine debug macros (`TRACE`, `FIXME`, `ERR`).

**Integration Role**
- One propsheet page implementation inside `inetcpl.cpl`; receives dialog messages from property sheet host.
- Mirrors native zone ordering explicitly (`Internet`, `Intranet`, `Trusted`, `Untrusted`) before appending extra/custom zones from enumerator.

**Risks / Edge Cases**
- Potential bug in `security_on_initdialog()`: stores `sd` into `DWLP_USER` before null-check; null pointer can be written as user data harmlessly, but ordering is odd.
- Allocation pattern for `zones`/`levels` is tightly coupled (`calloc(num_zones, sizeof(DWORD)+sizeof(DWORD))` then split pointer); easy to misuse if refactored.
- `index_from_urltemplate()` decrements even when not found; unsupported template handling relies on `value` and emits `FIXME`, but mapping behavior is non-obvious.
- Icon loading path mutates `za->szIconPath` in-place at `'#'`; assumes writable and correctly formatted.
- Uses `LoadLibraryExW(..., LOAD_LIBRARY_AS_DATAFILE)` + `FreeLibrary`; failure paths mostly logged, not surfaced to UI.
- Trackbar is disabled for changing settings (`EnableWindow(htb, FALSE)`), so current behavior is display-only.

**Study Notes**
- Message-flow to trace first: `WM_INITDIALOG` → zone enumeration/list insertion → first-item selection → `update_zone_info()`/`update_security_level()`.
- Data lifetime is straightforward: allocate in init, release in `WM_NCDESTROY`; COM and UI resources are centrally cleaned.
- Good file to compare against native behavior replication points: zone ordering, hidden zones (`ZAFLAGS_NO_UI`), and security level label text sourcing (`IDS_SEC_LEVEL*`).

