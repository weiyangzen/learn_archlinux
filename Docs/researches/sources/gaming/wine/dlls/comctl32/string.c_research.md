# Research: sources/gaming/wine/dlls/comctl32/string.c

Source group: `group-018528-ad3046979b0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/comctl32/status.c`

- **Purpose:** Implements Wine’s `STATUSCLASSNAMEW` status bar control (`comctl32`), including pane layout, text/icon rendering, tooltip relay, sizing grip, and Win32 message dispatch for `SB_*` APIs.
- **Important symbols/configuration:**  
  - `STATUSWINDOWPART` stores per-pane geometry/content (`x`, `style`, `bound`, `text`, `hIcon`).  
  - `STATUS_INFO` is control state (parts array, simple mode `part0`, fonts, borders/gaps, tooltip hwnd, unicode notify mode, color, min/actual height).  
  - Style-sensitive behavior: `SBARS_SIZEGRIP`, `SBT_OWNERDRAW`, `SBT_POPOUT`, `SBT_NOBORDERS`, `SBT_TOOLTIPS`, `CCS_NORESIZE`.  
  - Theme gates under `__WINE_COMCTL32_VERSION == 6` (`GetWindowTheme`, `DrawThemeBackground`).
- **Dependencies:** Win32 GDI/User APIs, tooltip control (`TTM_*`), `COMCTL32_*` helpers (theme, text drawing, color refresh, font metrics), parent notifications (`WM_NOTIFY`, `WM_DRAWITEM`).
- **Integration role:** Central dispatcher `StatusWindowProc` maps all `SB_*` + core `WM_*` to helper routines. Integrates with parent for redraw/ownerdraw and selection notifications; integrates with accessibility via `WM_GETOBJECT` class-name index.
- **Risks/quirks:**  
  - TODO block indicates multiple `CCS_*` styles not fully implemented.  
  - `WM_SETTEXT` path treats input as wide (`lstrlenW((LPCWSTR)text)`), so ANSI/wide edge behavior is compatibility-sensitive.  
  - Index semantics differ across APIs (`-1`, `0`, `255/SB_SIMPLEID`) and can be easy to misuse.  
  - Tooltip/tool-count sync depends on `SB_SETPARTS`; stale tool rectangles are possible if callers bypass normal flows.
- **Study notes:** Trace `STATUSBAR_SetPartBounds` + `STATUSBAR_Refresh` first (layout/paint pipeline), then `STATUSBAR_SetTextT` (A/W + ownerdraw handling), then `WM_SIZE`/`SB_SETPARTS` for parent-coupled geometry behavior.

## FILE: `sources/gaming/wine/dlls/comctl32/string.c`

- **Purpose:** Provides core exported `comctl32` string helpers (`Str_GetPtr*`, `Str_SetPtr*`, `IntlStrEqWorker*`) used by controls for copy/allocate/compare operations.
- **Important symbols/configuration:**  
  - `Str_GetPtrA/W`: bounded copy helpers with null handling.  
  - `Str_SetPtrA/W`: reallocating assign/free helpers (`lpSrc == NULL` frees).  
  - `IntlStrEqWorkerA/W`: locale-aware compare with optional case-insensitive mode.
- **Dependencies:** C runtime (`strlen`, `strcpy`), NLS (`CompareStringA/W`, `GetThreadLocale`), Wine heap wrappers (`ReAlloc`, `Free`), debug helpers.
- **Integration role:** Shared utility layer for multiple controls (e.g., tab item text management), reducing duplicated A/W conversion/copy logic.
- **Risks/quirks:**  
  - A/W return conventions are intentionally different (`Str_GetPtrA` length behavior differs from `Str_GetPtrW`), which can surprise callers.  
  - Uses `LOCALE_RETURN_GENITIVE_NAMES` flag with `CompareString*`; comment notes it as undocumented in this context.  
  - Hardcoded fallback locale `2048` (system default locale value) is compatibility-driven but opaque.
- **Study notes:** Validate callers’ expected return-length semantics before refactoring; this file is highly compatibility-sensitive despite small size.

## FILE: `sources/gaming/wine/dlls/comctl32/tab.c`

- **Purpose:** Full tab-control implementation (`WC_TABCONTROLW`) for Wine `comctl32`: item storage, layout, selection/focus/hot-track state, scrolling, painting (classic + themed), input handling, and `TCM_*` API support.
- **Important symbols/configuration:**  
  - `TAB_ITEM` (`dwState`, `pszText`, `iImage`, logical rect, variable `extra` payload).  
  - `TAB_INFO` global control state (item count/rows, geometry metrics, image list, tooltip/updown hwnds, selection/focus/hottrack, style cache, extended style, DPA storage).  
  - Size/layout constants (`SELECTED_TAB_OFFSET`, paddings, border sizes, spacing) strongly shape rendering and hit testing.  
  - TODOs at top mark known gaps: styles (`TCS_RIGHT`, `TCS_SINGLELINE` etc.), ext styles, notifications, macros.
- **Dependencies:** Win32 drawing/input APIs, imagelist, updown control (`UDM_*`), tooltips (`TTM_*` relay), dynamic pointer array (`DPA_*`), theming (`COMCTL32_IsThemed`, `DrawThemeBackground`), accessibility events (`NotifyWinEvent`).
- **Integration role:** `TAB_WindowProc` is a high-coverage message router for `TCM_*` and `WM_*`; parent receives notifications (`TCN_SELCHANGING`, `TCN_SELCHANGE`, key/mouse notifies, tooltip-created), and control coordinates with child updown/tooltip windows.
- **Risks/quirks:**  
  - Very high complexity in geometry math (`TAB_SetItemBounds`, `TAB_InternalGetItemRect`) across `TCS_BOTTOM`, `TCS_VERTICAL`, multiline/button variants; regression-prone.  
  - Known incomplete behavior (`FIXME`/TODO), e.g., hot-track recalculation on delete path and unimplemented style bits.  
  - Owner-draw item-data copy has explicit 32-bit compatibility behavior that may be surprising on 64-bit.  
  - Theming intentionally disabled for side/bottom tabs due known mismatch; visual parity differs by style.
- **Study notes:**  
  - Read in this order: `TAB_Create` → `TAB_SetItemBounds` → `TAB_InternalGetItemRect` → `TAB_DrawItem`/`TAB_DrawItemInterior` → `TAB_WindowProc`.  
  - Track three coupled states during debugging: `iSelected`, `uFocus`, `leftmostVisible`.  
  - For behavior issues, first classify by style matrix (`BUTTONS`, `MULTILINE`, `VERTICAL`, `BOTTOM`, themed/unthemed).

