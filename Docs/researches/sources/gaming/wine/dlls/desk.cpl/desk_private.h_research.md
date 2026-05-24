# Research: sources/gaming/wine/dlls/desk.cpl/desk_private.h

Source group: `group-018731-7f7dd3548ec1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/desk.cpl/Makefile.in`
- **Purpose:** Build descriptor for Wine Control Panel module `desk.cpl`.
- **Important symbols/config:** `MODULE=desk.cpl`; `IMPORTS=advapi32 ole32 comctl32 user32 gdi32`; `SOURCES=desk.rc desk.svg main.c`; description string set to “Display Settings Panel”.
- **Dependencies:** Win32 UI/graphics libs plus registry/COM helpers via import list.
- **Integration role:** Wires code (`main.c`) + resources (`desk.rc`, `desk.svg`) into a CPL binary consumed by `control.exe`/CPL host.
- **Risks / study notes:** Import list is broad; track if all imports are still needed to avoid stale linkage.

### `sources/gaming/wine/dlls/desk.cpl/desk.cpl.spec`
- **Purpose:** Export table declaration.
- **Important symbols/config:** Exports `CPlApplet` as `stdcall` with 4 `long` params.
- **Dependencies:** Must match implementation signature in `main.c`.
- **Integration role:** Entry contract used by Windows/Wine CPL loader.
- **Risks / study notes:** ABI mismatch here would make the applet unloadable or crash on dispatch.

### `sources/gaming/wine/dlls/desk.cpl/desk.ico`
- **Purpose:** Binary icon resource used by the CPL entry.
- **Important symbols/config:** Multi-image `.ico` payload (includes PNG-compressed subimages and several sizes/bit-depths).
- **Dependencies:** Referenced as `ICO_MAIN` from `desk.rc`.
- **Integration role:** Displayed in Control Panel list and property sheet chrome.
- **Risks / study notes:** Binary-only asset; edits should be done from source art (`desk.svg`) to avoid drift.

### `sources/gaming/wine/dlls/desk.cpl/desk.manifest`
- **Purpose:** Activation-context manifest for the module.
- **Important symbols/config:** Assembly identity `Wine.Desk`; dependency on `Microsoft.Windows.Common-Controls` v6.
- **Dependencies:** Comctl32 visual-styles activation.
- **Integration role:** Loaded at runtime (resource id `124`) before opening the property sheet.
- **Risks / study notes:** If manifest binding fails, UI can fall back to legacy common-control behavior.

### `sources/gaming/wine/dlls/desk.cpl/desk.rc`
- **Purpose:** Resource script for strings, dialog template, icon, and manifest.
- **Important symbols/config:**  
  - Strings: `IDS_CPL_NAME`, `IDS_CPL_INFO`  
  - Dialog: `IDD_DESKTOP` with controls for virtual desktop preview, mode combobox, reset/apply buttons, emulate-modeset checkbox  
  - Resource links: `124 RT_MANIFEST desk.manifest`, `ICO_MAIN ICON "desk.ico"`.
- **Dependencies:** `resource.h` IDs; compiled resources consumed by `main.c`.
- **Integration role:** Defines all UI layout and user-facing text for the applet.
- **Risks / study notes:** Hardcoded English strings (localization work would be in this table and related `.po` flow).

### `sources/gaming/wine/dlls/desk.cpl/desk.svg`
- **Purpose:** Vector source artwork for icon generation.
- **Important symbols/config:** Large Inkscape-authored SVG with many gradients/filters and embedded raster variants.
- **Dependencies:** Build/resource pipeline that converts/ships icon assets (`desk.ico`).
- **Integration role:** Authoritative editable art source for CPL icon family.
- **Risks / study notes:** File contains heavy duplication/legacy defs; manual edits are error-prone without SVG tooling.

### `sources/gaming/wine/dlls/desk.cpl/desk_private.h`
- **Purpose:** Internal shared include for this module.
- **Important symbols/config:** Pulls Win32 base/user/gdi headers and `resource.h`.
- **Dependencies:** Standard Wine/Win32 headers.
- **Integration role:** Centralizes includes for `main.c`.
- **Risks / study notes:** Thin wrapper only; no own APIs yet, so future shared declarations can live here.

### `sources/gaming/wine/dlls/desk.cpl/main.c`
- **Purpose:** Full CPL runtime: enumerate displays, render virtual layout, drag/snap monitors, apply modes, and persist emulate-modeset option.
- **Important symbols/config:**  
  - Entry points: `CPlApplet`, `DllMain`  
  - UI flow: `create_property_sheets`, `desktop_dialog_proc`, custom view `desktop_view_proc`  
  - Model: `struct device_entry` list (`devices`, `selected`, `dragging`)  
  - Mode ops: `refresh_device_list`, `handle_display_settings_change`, `handle_display_settings_apply`, `device_entry_move_rect`, `device_entry_snap_rect`  
  - Registry option: `HKCU\Software\Wine\X11 Driver\EmulateModeset`.
- **Dependencies:** `user32/gdi32/comctl32/advapi32/ole32`; Wine list/debug helpers; dialog/resources.
- **Integration role:** Implements the only exported CPL applet and its interactive monitor arrangement UI.
- **Risks / study notes:**  
  - Overlap-guard logic in snapping/move paths is subtle; verify with multi-monitor edge cases.  
  - `WM_RBUTTONDOWN` refresh uses the child view `hwnd` path; check dialog-control targeting behavior carefully.  
  - Activation-context cleanup is unconditional; review invalid-handle path expectations in Wine runtime.

### `sources/gaming/wine/dlls/desk.cpl/resource.h`
- **Purpose:** Numeric IDs for strings, dialog, controls, and icon.
- **Important symbols/config:** `IDS_CPL_NAME/INFO`, `IDD_DESKTOP`, `IDC_VIRTUAL_DESKTOP`, `IDC_DISPLAY_SETTINGS_*`, `IDC_EMULATE_MODESET`, `ICO_MAIN`.
- **Dependencies:** Included by both resource compiler input and C sources.
- **Integration role:** Stable contract tying `desk.rc` resources to `main.c` message handling.
- **Risks / study notes:** Keep IDs stable; renumbering without synchronized updates breaks control routing and CPL metadata.

