# Research: sources/gaming/wine/dlls/comctl32_v6/comctl32.manifest

Source group: `group-018539-1cfc572c719a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/comctl32_v6/Makefile.in`
- **Purpose:** Build definition for `comctl32_v6.dll`, Wine’s v6 common-controls module.
- **Important configuration:** `MODULE=comctl32_v6.dll`, `PARENTSRC=../comctl32`, `EXTRADEFS=-D_COMCTL32_ -D__WINE_COMCTL32_VERSION=6`, version metadata `6.0.2600.2982`.
- **Dependencies:** Static imports from core Win32/user UI libs (`user32`, `gdi32`, `kernelbase`, etc.) and delayed imports (`uxtheme`, `oleacc`, `winmm`) for optional/runtime-loaded functionality.
- **Integration role:** Aggregates many control implementations (`button.c`, `combo.c`, `listview.c`, etc.) plus resources (SVG assets, `.rc`) into the v6-themed control DLL.
- **Risks:** Cross-file coupling is high; changing compile defs/import lists can break ABI/theming/accessibility behavior across many controls.
- **Study notes:** This file is the fastest map of module scope and feature surface; use it first to locate ownership for control classes.

### `sources/gaming/wine/dlls/comctl32_v6/button.c`
- **Purpose:** Full window-proc and painting/state logic for `Button` class variants (push, check/radio, group box, owner-draw, split button, command link), including themed and non-themed rendering.
- **Important symbols/configuration:** `BUTTON_INFO` (core per-window state), `BUTTON_WindowProc`, `btnPaintFunc` / `btnThemedPaintFunc` / `btnGetIdealSizeFunc` dispatch tables keyed by `BS_TYPEMASK`, `maxCheckState`, custom-draw setup (`init_custom_draw`), split-button helpers (`BCM_SETSPLITINFO`, dropdown notify), command-link note APIs (`BCM_SETNOTE/GETNOTE`).
- **Dependencies:** Heavy use of `user32` messaging and state APIs, `gdi32` drawing, uxtheme (`HTHEME`, themed paint functions), accessibility/UIA notifications (`NotifyWinEvent`, UIA property IDs), imagelist services.
- **Integration role:** Implements `WC_BUTTONW` behavior expected by apps and themes; translates Windows button messages/styles into visual state, parent notifications (`BN_*`, `NM_CUSTOMDRAW`, `BCN_DROPDOWN`), and accessibility events.
- **Risks:**  
  - Large message/state matrix (`BST_*`, internal pressed/dropdown flags) is easy to regress under focus/capture transitions.  
  - Multiple TODOs indicate known behavior gaps (notifications, keyboard semantics).  
  - Resource ownership is subtle (`BM_SETIMAGE` keeps original + copied handle); leaks/double-free risks if modified incorrectly.  
  - Themed vs non-themed paths can diverge in geometry/notification timing.
- **Study notes:** Start from `BUTTON_WindowProc` + dispatch tables, then trace one control type end-to-end (e.g., split button) through state calc, layout (`BUTTON_CalcLayoutRects`), paint, and notification emission.

### `sources/gaming/wine/dlls/comctl32_v6/combo.c`
- **Purpose:** Implementation of ComboBox control composition and behavior (`ComboBox` + owned edit + listbox), including drop-down mechanics, painting, input routing, and control/list synchronization.
- **Important symbols/configuration:** `HEADCOMBO` state usage (`wState` flags like `CBF_DROPPED`, `CBF_CAPTURE`, `CBF_EDIT`), layout pipeline (`CBCalcPlacement`, `CBResetPos`, `COMBO_Size`), drop logic (`CBDropDown`, `CBRollUp`, `COMBO_FlipListbox`), edit/list sync (`CBUpdateLBox`, `CBUpdateEdit`), owner-draw forwarding (`COMBO_ItemOp`), message dispatcher `COMBO_WindowProc`.
- **Dependencies:** Relies on child windows (`WC_EDITW`, `ComboLBox`), WM/CB/LB/EN/LBN message choreography, theming (`COMCTL32_OpenThemeForWindow`, themed paint), monitor/work-area APIs for popup placement.
- **Integration role:** Acts as orchestration layer between parent app and subcontrols, preserving Windows-compatible behavior for notifications (`CBN_*`), keyboard/mouse interactions, and legacy style semantics.
- **Risks:**  
  - Reentrancy/order sensitivity in notifications and capture/focus handoff.  
  - Geometry math affects both visible control and dropped list rectangle; resizing behavior is intentionally nontrivial for compatibility.  
  - Owner-draw and `CBS_HASSTRINGS` paths can diverge; text/data lifetime mistakes propagate to app callbacks.
- **Study notes:** Model it as a state machine: focus, dropped/collapsed, tracking/capture, and edit/list synchronization. Validate behavior by following `WM_LBUTTONDOWN/UP`, `WM_COMMAND`, and `CB_*` message paths.

### `sources/gaming/wine/dlls/comctl32_v6/comctl32.manifest`
- **Purpose:** Side-by-side assembly manifest declaring `Microsoft.Windows.Common-Controls` v6 identity and exposed window classes in `comctl32.dll`.
- **Important configuration:** Assembly identity version `6.0.2600.2982`, public key token `6595b64144ccf1df`, class list including `Button`, `ComboBox`, `SysListView32`, `ToolbarWindow32`, etc.
- **Dependencies:** Consumed by activation context/SxS mechanisms to bind apps to v6 controls.
- **Integration role:** Declares the class surface that this DLL provides under the v6 common-controls identity.
- **Risks:** Class-name omissions/mismatches break control activation or class registration expectations even if code exists.
- **Study notes:** Cross-check this class list against registration calls in source (`*_Register`) when debugging activation/class lookup issues.

### `sources/gaming/wine/dlls/comctl32_v6/comctl32_v6.spec`
- **Purpose:** Export specification defining ordinals, names, calling conventions, stubs, forwards, and visibility (`-private`, `-noname`) for `comctl32_v6.dll`.
- **Important symbols/configuration:** Legacy ordinal preservation (notably Win95 compatibility comments), named exports (`InitCommonControlsEx`, `PropertySheet*`, `ImageList_*`, subclass APIs), private forwards to `kernelbase`/`user32`/`gdi32`, explicit stubs for unimplemented entries.
- **Dependencies:** ABI contract with external binaries importing by ordinal or name; direct forward dependencies to other system DLL entry points.
- **Integration role:** The ABI boundary for the module; source implementations must match these signatures/ordinals exactly.
- **Risks:**  
  - Ordinal/signature drift causes hard runtime breakage for consumers importing by ordinal.  
  - Stubbed functions may satisfy linking but fail at runtime for apps expecting behavior.  
  - Forwarded wrappers couple behavior to underlying DLL semantics.
- **Study notes:** Treat this as authoritative for compatibility scope; when adding/changing functionality, verify both implementation and spec alignment (ordinal/name/callconv/ret semantics).

