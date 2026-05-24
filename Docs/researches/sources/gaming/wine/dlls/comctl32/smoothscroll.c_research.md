# Research: sources/gaming/wine/dlls/comctl32/smoothscroll.c

Source group: `group-018527-72c2f11a413e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/comctl32/progress.c`
- **Purpose**: Implements the Progress Bar common control (`PROGRESS_CLASSW`) for Wine `comctl32`, including classic and themed painting, smooth/chunked modes, vertical/horizontal modes, and marquee animation.
- **Key symbols/config**:
  - `PROGRESS_INFO`: persistent control state (`CurVal/MinVal/MaxVal`, `Step`, `MarqueePos`, colors, `State`).
  - Paint pipeline: `PROGRESS_Paint()` → `PROGRESS_Draw()` → draw proc table (`drawProcClassic` / `drawProcThemed`).
  - Style-sensitive helpers: `PROGRESS_IsSmooth`, `PROGRESS_GetDrawProcs`, `get_led_size`, `get_led_gap`, `get_client_rect`.
  - Marquee constants: `MARQUEE_LEDS`, `ID_MARQUEE_TIMER`, `DEFAULT_MARQUEE_PERIOD`.
  - Message handling in `ProgressWindowProc`: `PBM_*`, `WM_THEMECHANGED`, `WM_TIMER`, accessibility notifications via `NotifyWinEvent`.
- **Dependencies**: Win32 USER/GDI APIs, `uxtheme` paths under v6 (`GetWindowTheme`, `DrawThemeBackground`), and comctl helpers (`COMCTL32_OpenThemeForWindow`).
- **Integration role**: Core implementation behind progress bar behavior used by apps/toolkits relying on Win32 common controls.
- **Risks/observations**:
  - `get_bar_position()` divides by `(MaxVal - MinVal)` without a guard; equal range values can be problematic in paint path.
  - `PBM_SETMARQUEE` toggles timer/flag, but rendering marquee depends on `PBS_MARQUEE` style; style/state mismatch can produce surprising behavior.
  - `Font` is stored but intentionally unused.
- **Study notes**:
  - Compare theme/non-theme behavior around background/content rect clipping.
  - Validate edge cases: range collapse, reverse updates, marquee wrap logic, and accessibility event emission consistency.

---

### `sources/gaming/wine/dlls/comctl32/propsheet.c`
- **Purpose**: Full property-sheet/wizard engine (`PropertySheetA/W`, `CreatePropertySheetPageA/W`, `DestroyPropertySheetPage`), including page lifecycle, tab/wizard navigation, layout, callbacks, and notifications.
- **Key symbols/config**:
  - Handle wrapper: `_PSP` with `HPROPSHEETPAGE_MAGIC` and ANSI/Unicode union.
  - Runtime sheet state: `PropSheetInfo`; per-page state: `PropPageInfo`.
  - Template parsing/sizing: `get_template_size`, `HPSP_load_template`, `PROPSHEET_CollectPageInfo`.
  - Navigation core: `PROPSHEET_SetCurSel`, `PROPSHEET_CanSetCurSel`, `PROPSHEET_Back/Next/Finish/Apply/Cancel`.
  - UI creation/loop: `PROPSHEET_CreateDialog`, modal loop `do_loop`, central dispatcher `PROPSHEET_DialogProc`.
  - Wizard visuals: header/watermark loading and painting (`PROPSHEET_LoadWizardBitmaps`, `PROPSHEET_Paint`).
- **Dependencies**: `commctrl` + `prsht` APIs/messages (`PSM_*`, `PSN_*`), dialog/template resource loading, tab control `TCM_*`, optional theme texture for pages.
- **Integration role**: Main compatibility layer for installers/settings UIs that depend on native property sheets, including modeless and wizard variants.
- **Risks/observations**:
  - File TODOs list multiple unimplemented flags/messages/features.
  - High ownership complexity (mixed resource/heap strings, page handles, callbacks) increases leak/double-free/regression risk when pages are inserted/removed dynamically.
  - `PROPSHEET_RecalcPageSizes()` is stubbed.
  - Header subtitle/title setters appear suspiciously coupled (`HPSP_set_header_subtitle` writes title field), worth targeted verification.
- **Study notes**:
  - Track notification order (`PSN_KILLACTIVE`, `PSN_SETACTIVE`, `PSN_APPLY`, wizard `PSN_WIZ*`) against native behavior.
  - Focus testing on dynamic page add/remove, premature page creation (`PSP_PREMATURE`), and modeless shutdown semantics.

---

### `sources/gaming/wine/dlls/comctl32/rebar.c`
- **Purpose**: Implements the Rebar control (`REBARCLASSNAMEW`): band management, row layout, drag-reorder/reflow, painting, hit-testing, notifications, and theming.
- **Key symbols/config**:
  - Core state: `REBAR_INFO`; per-band model: `REBAR_BAND`.
  - Layout constants/macros: separator/gripper/chevron sizes, `HIDDENBAND`, `REBARSPACE`.
  - Layout pipeline: `REBAR_ValidateBand` → `REBAR_Layout` → `REBAR_CalcHorzBand/VertBand` → `REBAR_MoveChildWindows` → `REBAR_ForceResize`.
  - Interaction: `REBAR_InternalHitTest`, `REBAR_HandleLRDrag`, `REBAR_HandleUDDrag`, chevron push/hot tracking.
  - Message surface: extensive `RB_*`, `WM_*`, and forwarded notifications (`RBN_*`, `NM_CUSTOMDRAW`).
- **Dependencies**: USER/GDI, imagelist APIs, DPA container APIs, theme APIs (`GetWindowTheme`, `DrawThemeBackground/Edge`), parent `WM_NOTIFY` contract.
- **Integration role**: Container/control-strip infrastructure used by complex toolbars and docked child controls; handles resizing and row-based composition.
- **Risks/observations**:
  - Numerous TODO gaps (styles/messages/notifications) and native-behavior caveats are explicitly documented.
  - Coordinate swapping for `CCS_VERT` is pervasive; subtle rect/size bugs are easy to introduce.
  - Drag/layout logic is complex and stateful (`RBBS_BREAK`, `cxEffective`, row boundaries), making reorder/minimize/maximize edge cases high-risk.
  - Several stubs (e.g., palette/color-scheme related) reduce feature completeness.
- **Study notes**:
  - Good areas for differential testing: `RB_MAXIMIZEBAND/RB_MINIMIZEBAND`, autosize (`RBS_AUTOSIZE`), custom draw stages, and chevron behavior under theme/non-theme.
  - Validate child window move notifications (`RBN_CHILDSIZE`) and combo-box special placement paths.

---

### `sources/gaming/wine/dlls/comctl32/smoothscroll.c`
- **Purpose**: Provides undocumented `SmoothScrollWindow` export (`COMCTL32.382`) with fallback to `ScrollWindowEx`.
- **Key symbols/config**:
  - `SMOOTHSCROLLSTRUCT` input contract (size-validated).
  - Global `smoothscroll` cache initialized from `HKCU\Control Panel\Desktop\SmoothScroll`.
  - Flag behavior: `0x40000` (override), `0x20000` (jump scrolling), `x2 & 1` selects custom `scrollfun` callback vs `ScrollWindowEx`.
- **Dependencies**: Registry APIs (`RegOpenKeyA`, `RegQueryValueExA`), USER scrolling API (`ScrollWindowEx`), optional caller callback.
- **Integration role**: Compatibility shim for callers expecting legacy export/behavior decisions based on system setting.
- **Risks/observations**:
  - Smooth animation is not implemented; function performs single-step scroll and logs FIXME.
  - Uses undocumented bit flags and structure fields (`x2`), so behavior fidelity depends on reverse-engineered assumptions.
  - One-time global registry cache may not reflect runtime setting changes.
- **Study notes**:
  - If behavior parity is needed, implement timer/tick-based incremental scrolling path and verify with legacy callers using `scrollfun`.


