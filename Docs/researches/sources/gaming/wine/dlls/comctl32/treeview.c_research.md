# Research: sources/gaming/wine/dlls/comctl32/treeview.c

Source group: `group-018531-a785522ce173`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/comctl32/treeview.c`

### Purpose
Implements Wine’s `WC_TREEVIEWW` common control: item storage, rendering, input handling, notifications, scrolling, editing labels, sorting, expand/collapse behavior, and Win32 message dispatch (`TVM_*`, `WM_*`).

### Important symbols and configuration
- `TREEVIEW_INFO`: per-control state (window/style handles, selection/hot/focus/edit items, scroll state, colors/fonts, imagelists, DPA item store, search buffer, notify mode).
- `TREEVIEW_ITEM`: node model (parent/sibling/children links, text/images/state, geometry offsets/rect, `visibleOrder`, callback bookkeeping).
- Visibility/layout macros: `ISVISIBLE`, `STATEIMAGEINDEX`, `OVERLAYIMAGEINDEX`, `MINIMUM_INDENT`, `TEXT_CALLBACK_SIZE`.
- Internal status flags: `TV_HSCROLL`, `TV_VSCROLL`, drag flags, edit timer flags.
- Callback fields: `callbackMask` + `TREEVIEW_UpdateDispInfo()` drive `TVN_GETDISPINFO*` lazy population.
- Unicode/ANSI translation path: `bNtfUnicode`, `get_notifycode()`, conversion logic in notify/get/set item paths.
- Rendering pipeline: `TREEVIEW_Paint()` -> `TREEVIEW_Refresh()` -> per-item draw (`TREEVIEW_DrawItem`), plus optional theme branches under `__WINE_COMCTL32_VERSION == 6`.
- Window proc core: `TREEVIEW_WindowProc()` routes all `TVM_*` and relevant `WM_*`.

### Dependencies
- Win32/UI APIs: GDI (`HDC`, pens/brushes/fonts, text metrics), user32 windowing/messages/scrollbars/timers/capture.
- Common controls helpers: DPA (`DPA_*`), imagelists, theme helpers (`COMCTL32_OpenThemeForWindow`, themed draw paths).
- Owner integration through `WM_NOTIFY` (`TVN_*`, `NM_*`, custom draw).
- Locale/codepage conversion (`WideCharToMultiByte`, `MultiByteToWideChar`) for ANSI notify compatibility.

### Integration role
- Acts as the canonical tree widget implementation inside Wine `comctl32`.
- Maintains strict runtime linkage between logical tree topology and visible list order (`visibleOrder`, `firstVisible`, scrollbars).
- Bridges app-provided virtual data (callback items) with on-demand caching and redraw/metric recomputation.
- Exposes expected native-ish behavior for keyboard/mouse editing, drag initiation, selection notifications, and style-driven behavior (`TVS_*`).

### Risks and edge cases
- Large mutable state surface; many paths must keep geometry/order/selection/scroll in sync.
- Callback text ownership and conversion logic is complex; realloc/copy branches are easy to regress.
- Known gaps explicitly called out in header TODO (missing notifications/styles/item styles; insertion mark/scroll repaint quality).
- Some `FIXME` paths remain (e.g., `TVIF_STATEEX`, `TVM_GETISEARCHSTRING*`, partial print support semantics).
- Behavior depends heavily on style combinations (`FULLROWSELECT`, `TRACKSELECT`, `SINGLEEXPAND`, checkboxes, no-scroll variants), increasing combinatorial risk.

### Study notes
- Follow dataflow from `TREEVIEW_InsertItemT` / `TREEVIEW_SetItemT` into `TREEVIEW_RecalculateVisibleOrder`, `TREEVIEW_UpdateSubTree`, and `TREEVIEW_UpdateScrollBars`.
- For interaction behavior, focus on `TREEVIEW_LButtonDown`, `TREEVIEW_KeyDown`, `TREEVIEW_EnsureVisible`, `TREEVIEW_SetFirstVisible`.
- For owner-contract correctness, inspect all `TREEVIEW_Send*Notify` callsites around select/expand/edit/delete.
- For paint regressions, trace `TREEVIEW_DrawItem` + `TREEVIEW_DrawItemLines` and the themed/non-themed splits.

---

## `sources/gaming/wine/dlls/comctl32/updown.c`

### Purpose
Implements Wine’s up-down (spin) control (`UPDOWN_CLASSW`): value/range management, buddy synchronization, arrow UI drawing, keyboard/mouse/wheel interaction, acceleration timers, and notification dispatch.

### Important symbols and configuration
- `UPDOWN_INFO`: control state (style, current/range/base, buddy and buddy type, accel table/index, flags, unicode format).
- Internal flags: `FLAG_INCR`, `FLAG_DECR`, `FLAG_MOUSEIN`, `FLAG_PRESSED`, `FLAG_BUDDYINT`.
- Timers: `TIMER_AUTOREPEAT`, `TIMER_ACCEL`, `TIMER_AUTOPRESS`; delays `INITIAL_DELAY`, `REPEAT_DELAY`, etc.
- Core value logic:
- `UPDOWN_InBounds`, `UPDOWN_OffsetVal` (including `UDS_WRAP` semantics).
- `UPDOWN_GetPos` / `UPDOWN_SetPos`, `UPDOWN_SetRange`.
- Buddy sync:
- `UPDOWN_GetBuddyInt`, `UPDOWN_SetBuddyInt` (edit/listbox handling, base-10/base-16 formatting, thousand separators).
- Input/action:
- `UPDOWN_DoAction` sends `UDN_DELTAPOS`, applies delta if allowed, then sends scroll notify (`WM_VSCROLL`/`WM_HSCROLL` with `SB_THUMBPOSITION`).
- Rendering:
- themed and classic arrow draw paths (`UPDOWN_DrawUpArrow`, `UPDOWN_DrawDownArrow`), optional buddy border integration.

### Dependencies
- Win32 messaging, subclassing (`SetWindowSubclass`), timers, capture, drawing APIs.
- Common controls/theme helpers (`COMCTL32_OpenThemeForWindow`, `COMCTL32_ThemeChanged`).
- Locale API (`GetLocaleInfoW`) for thousands separator behavior.
- Parent/owner contract via `WM_NOTIFY` (`UDN_DELTAPOS`) and scroll messages.

### Integration role
- Provides numeric spinner behavior often paired with edit/listbox buddy controls.
- Handles both standalone control interaction and buddy-driven keyboard/wheel input by subclassing buddy when configured (`UDS_ARROWKEYS`).
- Enforces value bounds and presentation format while exposing classic `UDM_*` API semantics.

### Risks and edge cases
- Buddy parsing/formatting can fail silently if text not parseable/in-range; state may diverge from user-visible text.
- Range inversion (`MaxVal < MinVal`) is supported and influences direction math; easy to break in refactors.
- Timer/capture state machine is subtle; incorrect cancellation can leave pressed visuals or repeated actions.
- `UDM_GETUNICODEFORMAT` comment notes “we lie a bit”; externally reported mode may not match internal behavior.
- FIXME in range handling (`Max == Min`) indicates native parity gaps for disabled-arrow behavior.

### Study notes
- Start with `UpDownWindowProc` message map to understand lifecycle and command surface.
- Then read `UPDOWN_DoAction` + `UPDOWN_OffsetVal` for core behavior and notification order.
- Review `UPDOWN_SetBuddy` and buddy subclass proc for integration mechanics and side effects on layout.
- Inspect timer branches under `WM_TIMER` to understand acceleration progression and repeat cadence.

