# Research: sources/gaming/wine/dlls/appwiz.cpl/appwiz.manifest

Source group: `group-018474-29b1236ff223`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/appwiz.cpl/Makefile.in`
- **Purpose:** Build script for `appwiz.cpl` (Wine Add/Remove Programs control panel applet).
- **Key config/symbols:** `MODULE=appwiz.cpl`; sources are `addons.c`, `appwiz.c`, `appwiz.rc`, `appwiz.svg`; `addons_EXTRADEFS` injects `INSTALL_DATADIR`.
- **Dependencies:** Imports many Win32/COM DLLs (`urlmon`, `advpack`, `shell32`, `comctl32`, `bcrypt`, etc.); `msi` is delay-loaded.
- **Integration role:** Wires both UI logic (`appwiz.c`) and addon installer pipeline (`addons.c`) into one CPL module.
- **Risks/study notes:** Delay-load `msi` means runtime behavior depends on MSI availability; `INSTALL_DATADIR` compile-time path directly affects addon lookup behavior.

### `sources/gaming/wine/dlls/appwiz.cpl/addons.c`
- **Purpose:** Gecko/Mono bootstrap installer: locate local MSI, validate SHA-256, install, or download and install.
- **Important symbols/config:**
  - Hardcoded addon metadata in `addons_info[]` (version, arch, sha256, default URL, registry keys, dialog templates).
  - Version pins: `GECKO_VERSION 2.47.4`, `MONO_VERSION 11.1.0`.
  - Entry: `install_addon(addon_t)`.
- **Dependencies:** Registry APIs, MSI API (`MsiInstallProductW`), URLMon async binding (`IBindStatusCallback`/`IInternetBindInfo`), `BCryptHash` for integrity, dialog/UI APIs.
- **Integration role:** Called from `appwiz.c` via CPL start parameters (`install_gecko`, `install_mono`); uses resources from `appwiz.rc`.
- **Risks:**
  - Uses **HTTP** by design; integrity relies entirely on hardcoded SHA-256.
  - Global mutable state (`addon`, `url`, `install_dialog`, `dwl_binding`, `msi_file`) is not reentrant/thread-safe.
  - Path/env/registry-driven install sources can be user-modified; canonicalization helps but trust boundary remains broad.
  - Download success path installs even if `install_file()` fails post-download (error not surfaced in callback flow).
- **Study notes:** Installation search order is explicit and important: registered dir → default data dirs/env → cache → download URL.

### `sources/gaming/wine/dlls/appwiz.cpl/appwiz.c`
- **Purpose:** Main Add/Remove Programs applet UI and behavior.
- **Important symbols/config:**
  - `APPINFO` model stores uninstall metadata and commands.
  - Registry root path: `Software\Microsoft\Windows\CurrentVersion\Uninstall`.
  - Entry points: `DllMain`, `CPlApplet`, `StartApplet`, `start_params`.
- **Dependencies:** Win32 dialog/listview/common controls, Shell execute/process APIs, registry APIs, Wine list helpers, addon hook `install_addon`.
- **Integration role:**
  - Enumerates installed apps from HKLM/HKCU uninstall keys (plus WOW64 32-bit view on 64-bit builds).
  - Drives uninstall/modify/install workflows and support-info dialog.
  - Supports CPL command mode for addon installation (`CPL_STARTWPARMSW`).
- **Risks:**
  - UI thread blocks while waiting for uninstaller process (`MsgWaitForMultipleObjects` loop), can feel sluggish.
  - On uninstall launch failure, optional registry key deletion may hide uninstall problems.
  - `RegOpenKeyExW(root, NULL,...)` into `info->regroot` is unusual and worth validating for handle semantics.
  - No strong validation/sanitization for uninstall command strings from registry.
- **Study notes:** Button logic (`UpdateButtons`) switches between combined remove vs separate modify/remove based on `path_modify`.

### `sources/gaming/wine/dlls/appwiz.cpl/appwiz.cpl.spec`
- **Purpose:** Wine spec export definition.
- **Important symbols/config:** Exports one stdcall function: `CPlApplet(long long long long)`.
- **Dependencies:** Matches control panel loading contract.
- **Integration role:** Ensures host can invoke CPL entrypoint.
- **Risks/study notes:** Minimal surface; ABI mismatch here would make the applet unloadable.

### `sources/gaming/wine/dlls/appwiz.cpl/appwiz.h`
- **Purpose:** Shared interface between main applet and addon installer.
- **Important symbols/config:** `addon_t` enum (`ADDON_GECKO`, `ADDON_MONO`), `BOOL install_addon(addon_t)`, external `HINSTANCE hInst`.
- **Dependencies:** `winnls.h` and module-global instance handle from `appwiz.c`.
- **Integration role:** Small contract boundary; keeps addon install trigger decoupled from CPL UI core.
- **Risks/study notes:** Very thin API; assumes global `hInst` lifecycle is valid before addon UI calls.

### `sources/gaming/wine/dlls/appwiz.cpl/appwiz.ico`
- **Purpose:** Compiled multi-resolution icon resource for CPL/app dialogs.
- **Important symbols/config:** Bundles multiple bit depths/sizes for compatibility.
- **Dependencies:** Referenced by `ICO_MAIN` in resources and property sheet icon setup.
- **Integration role:** Branding/visual identity in Control Panel and dialog chrome.
- **Risks/study notes:** Binary asset; functional risk is low, but hard to diff/review semantically in source control.

### `sources/gaming/wine/dlls/appwiz.cpl/appwiz.manifest`
- **Purpose:** Assembly manifest enabling modern common controls.
- **Important symbols/config:** Declares dependency on `Microsoft.Windows.Common-Controls` v6.
- **Dependencies:** Side-by-side visual styles infrastructure.
- **Integration role:** Enables themed controls (`SysLink`, listview styling, etc.).
- **Risks/study notes:** Missing/malformed manifest would degrade UI appearance/behavior.

### `sources/gaming/wine/dlls/appwiz.cpl/appwiz.rc`
- **Purpose:** Resource definitions (strings, dialogs, manifest, icon).
- **Important symbols/config:**
  - User-facing strings for applet and addon installer states/errors.
  - Dialogs: main app list, support info, Gecko/Mono download prompts with clickable links.
  - Binds RT_MANIFEST and `ICO_MAIN`.
- **Dependencies:** IDs from `res.h`; control classes (`SysListView32`, `SysLink`, progress bar).
- **Integration role:** Defines all UI layout/text consumed by `appwiz.c` and `addons.c`.
- **Risks:**
  - Static English text only in this file; localization depends on external resource handling.
  - Embedded external URLs in dialog text can age or move.
- **Study notes:** `ID_DWL_STATUS` is a `SysLink`; click handling in `addons.c` launches `winebrowser.exe`.

### `sources/gaming/wine/dlls/appwiz.cpl/appwiz.svg`
- **Purpose:** Source vector artwork for app icon set (includes embedded PNG variants and SVG drawing primitives).
- **Important symbols/config:** Contains many gradients/filters and icon-sized assets (`16/32/48/256` patterns).
- **Dependencies:** Used as source art during asset workflow; runtime uses compiled `.ico`.
- **Integration role:** Maintains editable master graphics for icon generation/updates.
- **Risks/study notes:** Large, complex SVG with embedded raster payloads is difficult to maintain manually and prone to noisy diffs.

### `sources/gaming/wine/dlls/appwiz.cpl/res.h`
- **Purpose:** Central numeric ID map for dialogs, controls, icons, and strings.
- **Important symbols/config:** IDs for main/support/addon dialogs and strings (`IDS_*`, `IDC_*`, `ID_DWL_*`, `ICO_MAIN`).
- **Dependencies:** Included by C sources and `.rc` file; must stay synchronized with UI code.
- **Integration role:** Contract between resource compiler output and runtime `GetDlgItem`/`LoadStringW` calls.
- **Risks/study notes:** ID drift or reuse collisions can cause silent UI misbinding (wrong text/control behavior).

