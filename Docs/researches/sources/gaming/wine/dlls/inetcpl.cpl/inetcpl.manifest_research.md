# Research: sources/gaming/wine/dlls/inetcpl.cpl/inetcpl.manifest

Source group: `group-018912-afd054aeaacb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/inetcpl.cpl/Makefile.in`
- **Purpose**: Build recipe for Wine’s `inetcpl.cpl` module (Internet Control Panel applet).
- **Important config/symbols**:
  - `MODULE = inetcpl.cpl`
  - `IMPORTS = comctl32 shlwapi user32 advapi32`
  - `DELAYIMPORTS = cryptui wininet ole32 urlmon shell32`
  - `EXTRADLLFLAGS = -Wb,--prefer-native` (bias toward native DLL behavior)
  - Version metadata (`VER_FILEDESCRIPTION_STR`, `VER_PRODUCTVERSION`)
  - `SOURCES` includes `connections.c`, `content.c`, `general.c`, `inetcpl.c`, `inetcpl.rc`, `inetcpl.svg`, `security.c`
- **Dependencies**: Win32 UI libs, registry/network/cert APIs via imported DLLs.
- **Integration role**: Ties code/resources into a Control Panel `.cpl` binary with delayed runtime linkage for optional components.
- **Risks**:
  - `security.c` is required but not included in this work item; incomplete local understanding of security tab behavior.
  - Delay-import failures can surface as runtime feature gaps.
- **Study notes**: Start dependency tracing from this file to know what APIs can fail lazily versus at load time.

---

## FILE: `sources/gaming/wine/dlls/inetcpl.cpl/connections.c`
- **Purpose**: Implements the “Connections” property page (proxy, PAC script, WPAD).
- **Important symbols/flows**:
  - `connections_on_initdialog`: reads per-connection options via `InternetQueryOptionW`.
  - `connections_on_command`: enables/disables edit controls and marks sheet dirty via `PSM_CHANGED`.
  - `connections_on_notify`: on `PSN_APPLY`, composes flags and writes settings with `InternetSetOptionW`.
  - `initdialog_done` gate prevents spurious apply state changes during initialization.
- **Dependencies**: `wininet` per-connection options (`INTERNET_PER_CONN_*`), Win32 dialog/control messaging.
- **Integration role**: One tab in the master property sheet (`connections_dlgproc` exported internally via header).
- **Risks**:
  - Proxy parsing uses first `:` split; IPv6 or complex proxy strings may be mishandled.
  - `initdialog_done` is `static` global, not per-window; potential cross-dialog state coupling.
  - Minimal validation for proxy/PAC values before save.
- **Study notes**: Compare with native IE behavior for edge cases (empty proxy + checked box, IPv6 proxies, PAC URL validation).

---

## FILE: `sources/gaming/wine/dlls/inetcpl.cpl/content.c`
- **Purpose**: Implements the “Content” tab actions related to certificate manager dialogs.
- **Important symbols**:
  - `display_cert_manager(HWND,DWORD)`: wrapper over `CryptUIDlgCertMgr`.
  - `LaunchSiteCertDialog`: exported rundll32-callable entrypoint.
  - `content_dlgproc`: handles button commands (`IDC_CERT`, `IDC_CERT_PUBLISHER`).
- **Dependencies**: `cryptuiapi.h`, delayed import on `cryptui`.
- **Integration role**: Provides UI hooks and exported API surface for cert management.
- **Risks**:
  - Error paths from `CryptUIDlgCertMgr` are not surfaced to user.
  - Only two command cases handled; other content features are absent.
- **Study notes**: Good small wrapper pattern; useful reference for adding other `Launch*` exported dialogs.

---

## FILE: `sources/gaming/wine/dlls/inetcpl.cpl/general.c`
- **Purpose**: Implements “General” tab (home page setting, delete browsing history dialog).
- **Important symbols/flows**:
  - `reg_ie_main = "Software\\Microsoft\\Internet Explorer\\Main"`
  - `general_on_initdialog`: reads `Start Page` (HKCU/HKLM via `SHRegGetUSValueW`).
  - `parse_url_from_outside`: URL guess/canonicalization (`UrlApplySchemeW`, `UrlCanonicalizeW`).
  - `general_on_notify` on `PSN_APPLY`: validates URL then writes `Start Page` in HKCU.
  - `delhist_dlgproc` + `delhist_on_command`: delete temp files/cookies/history via `FreeUrlCacheSpaceW`.
- **Dependencies**: Registry (`advapi32`), shell/path/url helpers (`shlwapi`, `shlobj`), `wininet` cache APIs.
- **Integration role**: Core user-visible tab with actual persistence to registry and cache cleanup actions.
- **Risks**:
  - `FreeUrlCacheSpaceW` usage for deletion semantics may not match native IE delete behavior.
  - Some buttons intentionally disabled as unimplemented.
  - URL parsing fallback has FIXME path (“search hook” missing).
- **Study notes**: Strong candidate for compatibility tests: URL normalization and exact registry side effects.

---

## FILE: `sources/gaming/wine/dlls/inetcpl.cpl/inetcpl.c`
- **Purpose**: Module entry, Control Panel applet entrypoint, property-sheet assembly/launch.
- **Important symbols**:
  - `HMODULE hcpl` global set in `DllMain`.
  - `CPlApplet`: handles `CPL_INIT`, `CPL_GETCOUNT`, `CPL_INQUIRE`, `CPL_DBLCLK`.
  - `display_cpl_sheets`: builds tabs (`general`, `security`, `content`, `connections`), runs `PropertySheetW`.
  - Exported launchers: `LaunchInternetControlPanel` (implemented), `LaunchConnectionDialog`/`LaunchPrivacyDialog` (stubs).
- **Dependencies**: `commctrl`, `ole32` (`OleInitialize/OleUninitialize`), resources from `.rc`.
- **Integration role**: Central orchestrator and exported UI entrypoints for control panel and rundll32 usage.
- **Risks**:
  - `NUM_PROPERTY_PAGES` is 8 in header but only 4 pages are instantiated here (capacity mismatch, not crash-prone but confusing).
  - Some exports are intentionally stubbed; callers may see incomplete behavior.
- **Study notes**: This file defines real feature surface vs stubbed exports listed in `.spec`; map those for compatibility tracking.

---

## FILE: `sources/gaming/wine/dlls/inetcpl.cpl/inetcpl.cpl.spec`
- **Purpose**: Declares exported symbols/ordinals and calling conventions for `inetcpl.cpl`.
- **Important symbols**:
  - Implemented exports: `CPlApplet`, `DllInstall`, `LaunchConnectionDialog`, `LaunchInternetControlPanel`, `LaunchPrivacyDialog`, `LaunchSiteCertDialog`.
  - Many `@ stub` exports (e.g., `ClearMyTracksByProcessW`, `ResetIEtoDefaults`, `ShowDeleteBrowsingHistoryDialog`).
- **Dependencies**: Must match function implementations/calling conventions in C sources.
- **Integration role**: ABI contract for external callers (Control Panel, rundll32, apps expecting IE APIs).
- **Risks**:
  - Large stub surface can break apps expecting full IE control panel automation.
  - Any signature mismatch here is high-impact ABI break.
- **Study notes**: Prioritize non-stub high-usage exports for future implementation order.

---

## FILE: `sources/gaming/wine/dlls/inetcpl.cpl/inetcpl.h`
- **Purpose**: Shared declarations and resource/control IDs for this module.
- **Important symbols**:
  - `extern HMODULE hcpl;`
  - Dialog proc declarations (`general_dlgproc`, `security_dlgproc`, etc.)
  - Resource IDs for icons, strings, dialog templates, control IDs.
  - `#define NUM_PROPERTY_PAGES 8`
- **Dependencies**: Included by all C sources and `.rc`.
- **Integration role**: Single source of truth for IDs and internal linkage.
- **Risks**:
  - `NUM_PROPERTY_PAGES` > actual active pages suggests drift/stale constant.
  - ID collisions would be catastrophic, but current ranges are separated.
- **Study notes**: Keep this synchronized with `.rc` and actual page creation code.

---

## FILE: `sources/gaming/wine/dlls/inetcpl.cpl/inetcpl.ico`
- **Purpose**: Binary icon resource used by the CPL and dialogs.
- **Important content**: Multi-resolution icon payload (binary blob; exact frame details not human-readable here).
- **Dependencies**: Referenced by `inetcpl.rc` as `ICO_MAIN` and `ICO_INTERNET`.
- **Integration role**: Visual identity in Control Panel and property sheet icon.
- **Risks**:
  - Binary asset changes are hard to diff/review.
  - If malformed, runtime resource load failures or fallback icons.
- **Study notes**: Verify with resource inspection tools when auditing visual regressions.

---

## FILE: `sources/gaming/wine/dlls/inetcpl.cpl/inetcpl.manifest`
- **Purpose**: Side-by-side manifest for the module.
- **Important config**:
  - Assembly identity: `Wine.Inetcpl`
  - Dependency on `Microsoft.Windows.Common-Controls` v6 (`publicKeyToken=6595b64144ccf1df`)
- **Dependencies**: ComCtl32 v6 visual styles.
- **Integration role**: Enables modern common controls look/behavior for dialogs/property sheets.
- **Risks**:
  - Manifest issues can silently degrade UI styling or control behavior.
- **Study notes**: Consistent with use of property sheets/listview/trackbar controls in `.rc` and code.

---

## FILE: `sources/gaming/wine/dlls/inetcpl.cpl/inetcpl.rc`
- **Purpose**: Defines strings, dialog templates, manifest/icon bindings.
- **Important symbols/configuration**:
  - String resources (`IDS_CPL_NAME`, security level labels, etc.).
  - Dialog resources: `IDD_GENERAL`, `IDD_DELETE_HISTORY`, `IDD_SECURITY`, `IDD_CONTENT`, `IDD_CONNECTIONS`.
  - Control IDs align with `inetcpl.h`.
  - Embeds `inetcpl.manifest` and `inetcpl.ico`.
- **Dependencies**: Consumed by dialog procedures in `general.c`, `content.c`, `connections.c`, and security page logic.
- **Integration role**: UI contract between resource layer and C message handlers.
- **Risks**:
  - Text/control layout assumptions (fixed sizes, older font metrics).
  - Some controls exist but are disabled in logic (intentional incompleteness).
- **Study notes**: This is the best map for tracing control IDs to behavior in code.

---

## FILE: `sources/gaming/wine/dlls/inetcpl.cpl/inetcpl.svg`
- **Purpose**: Source vector artwork for icon assets (contains embedded raster variants and vector elements).
- **Important content**:
  - Large `<defs>` gradient/filter setup.
  - Multiple embedded PNG `image` elements and icon slot groups (`icon:16-*`, `32-*`, `48-*`, `256-*`).
- **Dependencies**: Listed in build `SOURCES`; likely used in icon generation/maintenance workflow rather than runtime.
- **Integration role**: Editable design source corresponding to compiled icon resources.
- **Risks**:
  - Extremely large/complex XML; easy to introduce noisy diffs.
  - Embedded binary data inflates file and complicates review.
- **Study notes**: Treat as design artifact; prefer deterministic export tooling when modifying to avoid churn.

