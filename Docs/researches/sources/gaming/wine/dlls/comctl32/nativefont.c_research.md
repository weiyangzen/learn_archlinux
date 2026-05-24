# Research: sources/gaming/wine/dlls/comctl32/nativefont.c

Source group: `group-018526-f2892616b672`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/comctl32/imagelist.c`

- **Purpose**: Full Wine `comctl32` image-list implementation (`HIMAGELIST` + `IImageList2`) covering storage, add/replace/remove/copy/merge, draw paths, drag-image lifecycle, stream read/write, and COM exposure.
- **Key symbols/config**
  - `struct _IMAGELIST`: core state (`cCurImage`, `cMaxImage`, `cx/cy`, `flags`, `hbmImage/hbmMask`, `hdcImage/hdcMask`, `item_flags`, `ref`, `magic`).
  - `IMAGELIST_MAGIC` + `is_valid()` guarded by `__TRY/__EXCEPT_PAGE_FAULT`.
  - Tiling model: `TILE_COUNT=4`; helpers `imagelist_point_from_index`, `imagelist_copy_images`, bitmap-size utilities.
  - Alpha path: `add_with_alpha`, `add_dib_bits`, `alpha_blend_image`, per-item `ILIF_ALPHA`.
  - Serialization: `ILHEAD`, `ImageList_Read`, `ImageList_Write`, `_write_bitmap`.
- **Dependencies**
  - Heavy Win32 GDI/User32 usage (`BitBlt`, `StretchBlt`, `CreateDIBSection`, `GdiAlphaBlend`, `DrawIconEx`, `IStream_*`).
  - `comctl32` shared helpers/state (`Alloc/Free`, `comctl32_color`, theme-independent control plumbing).
- **Integration role**
  - Backend for many controls requiring glyph/icon drawing and drag visuals.
  - Provides both classic API (`ImageList_*`) and COM (`IImageList2` vtable, `HIMAGELIST_QueryInterface`, optional `ImageList_CoCreateInstance`).
- **Risks / gaps**
  - Explicit TODO/unimplemented flags: `ILD_SCALE`, `ILD_DPISCALE`, `ILS_GLOW`, `ILS_SHADOW`; some methods are stubs (`SetFlags`, `SetFilter`, several `IImageList2` methods).
  - Thread safety called out as missing.
  - Complex GDI object lifecycle; high regression risk around leaks/select-object misuse.
  - Behavior-compatibility quirks intentionally preserved (e.g., `ImageList_AddMasked` mutates source bitmap like Windows).
- **Study notes**
  - Start with `ImageListImpl_Initialize` + `ImageList_CreateImage` to understand storage format.
  - Then follow `ImageList_Add`/`Replace` and `ImageList_DrawIndirect` branches (mask vs alpha vs blend/state).
  - Drag flow is stateful/global (`InternalDrag`): `BeginDrag` → `DragEnter/Move/ShowNolock` → `EndDrag`.

---

### `sources/gaming/wine/dlls/comctl32/ipaddress.c`

- **Purpose**: Composite IP address control (`WC_IPADDRESSW`) built from four subclassed child edit controls, with parsing, validation, painting dots, and notifications.
- **Key symbols/config**
  - `IPADDRESS_INFO` + `IPPART_INFO`: per-control and per-octet state (`LowerLimit/UpperLimit`, child hwnd, original wndproc).
  - Subclass property key: `IP_SUBCLASS_PROP`.
  - Navigation constants: `POS_LEFT`, `POS_RIGHT`, `POS_SELALL`.
  - Message handlers: `IPM_SETADDRESS`, `IPM_GETADDRESS`, `IPM_SETRANGE`, `IPM_CLEARADDRESS`, `IPM_SETFOCUS`, `IPM_ISBLANK`.
- **Dependencies**
  - Win32 edit control behavior (`EM_GETSEL`, `EM_SETSEL`, focus changes, `WM_CHAR/WM_KEYDOWN` handling).
  - Optional v6 theming (`GetWindowTheme`, `DrawThemeBackground/Text`).
  - Parent notifications via `WM_COMMAND` and `WM_NOTIFY` (`IPN_FIELDCHANGED`).
- **Integration role**
  - Exposes standard comctl32 IP input UX with per-field constraints and keyboard auto-advance/backspace cross-field behavior.
- **Risks / gaps**
  - Fixed layout split into 4 equal widths; limited DPI/adaptive logic.
  - `WM_SETFONT` stores `hFont` in parent info but child edits are initially assigned created font; runtime font changes may be incomplete.
  - Validation is mostly decimal numeric path; subtle locale/input-method edge cases likely.
- **Study notes**
  - Core behavior lives in `IPADDRESS_SubclassProc`; read it first for UX semantics.
  - Data flow is child edits → `IPADDRESS_UpdateText` → parent window text mirror + notifications.

---

### `sources/gaming/wine/dlls/comctl32/monthcal.c`

- **Purpose**: Month calendar control (`MONTHCAL_CLASSW`) with multi-month layout, selection/range logic, hit-testing, navigation, day-state notifications, theming/color/font support.
- **Key symbols/config**
  - `MONTHCAL_INFO`: comprehensive state (styles, colors/brushes/pens, calendars grid, selection/range/today/focus, timers, locale-first-day, unicode mode).
  - `CALENDAR_INFO`: per-visible-calendar geometry + current month.
  - Timers: `MC_PREVNEXTMONTHTIMER`, `MC_TODAYUPDATETIMER`.
  - Date helpers: `MONTHCAL_MonthLength`, `MONTHCAL_CompareSystemTime`, `MONTHCAL_IsDateInValidRange`, `MONTHCAL_IsSelRangeValid`, `MONTHCAL_HitTest`.
- **Dependencies**
  - Win32 date/time (`SYSTEMTIME`, `FILETIME`, `SystemTimeToFileTime`), locale APIs (`GetLocaleInfoW`, `GetDateFormatW`), GDI drawing.
  - comctl32 notification contract (`MCN_SELCHANGE`, `MCN_SELECT`, `MCN_GETDAYSTATE`), style/message set (`MCM_*`).
- **Integration role**
  - Implements core calendar widget behavior expected by Date/Time picker-like consumers and standalone month calendar UI.
- **Risks / gaps**
  - File TODOs: keyboard handling incomplete, i18n concerns, resource handling issues, several FIXMEs.
  - Complex date math around calendar cutover limits (`1752-09-14` minimum), week-number rules, range constraints.
  - Many redraw paths invalidate large regions; performance/paint flicker risks.
- **Study notes**
  - Understand model first: visible month matrix (`dim` + `calendars[]`) and how `MONTHCAL_UpdateSize` lays it out.
  - Then trace input pipeline: `HitTest` → button/day handlers → selection/range mutation → notifications.

---

### `sources/gaming/wine/dlls/comctl32/nativefont.c`

- **Purpose**: Stub/dummy native-font control (`WC_NATIVEFONTCTLW`) with minimal create/destroy plumbing.
- **Key symbols/config**
  - `NATIVEFONT_INFO` only stores `hwndSelf`.
  - `NATIVEFONT_WindowProc` mostly defers to `DefWindowProcW`.
- **Dependencies**
  - Minimal Win32 window-class registration and message dispatch.
- **Integration role**
  - Placeholder for API/class compatibility; not feature-complete.
- **Risks / gaps**
  - Explicitly unfinished: “all messages/notifications” TODO; behavior likely diverges from native for real use.
- **Study notes**
  - Low-priority unless implementing missing control features; current value is class registration compatibility.

---

### `sources/gaming/wine/dlls/comctl32/pager.c`

- **Purpose**: Pager (page scroller) control (`WC_PAGESCROLLERW`) that hosts one child window and scrolls it via non-client arrow buttons.
- **Key symbols/config**
  - `PAGER_INFO`: child/parent handles, styles, button states (`TLbtnState`/`BRbtnState`), scroll position/size, unicode notify mode.
  - Non-client architecture: `WM_NCCALCSIZE` reserves button space, `WM_NCPAINT` draws arrows.
  - Scroll notifications: `PGN_CALCSIZE`, `PGN_SCROLL`.
  - Timers for repeated scrolling: `TIMERID1/2`, `INITIAL_DELAY`, `REPEAT_DELAY`.
- **Dependencies**
  - Child window positioning (`SetWindowPos`) + parent notification contracts.
  - ANSI/Unicode notification forwarding via `WM_NOTIFYFORMAT` and `COMCTL32_forward_notify_to_ansi_window`.
- **Integration role**
  - Container control for toolbar-like oversized child content requiring incremental scroll via buttons.
- **Risks / gaps**
  - Known TODOs: drag/drop style, hot-item-change notification, print support, better button sizing, border handling, repeat behavior nuances.
  - Uses NC painting and capture/timer state machine; easy to break with style or hit-test changes.
- **Study notes**
  - Main control loop: recalc size (`PAGER_RecalcSize`) → range (`PAGER_GetScrollRange`) → position (`PAGER_SetPos`) → button state (`PAGER_UpdateBtns`) → child move (`PAGER_PositionChildWnd`).
  - For bugs, inspect NC/client boundary assumptions first (`NCCALCSIZE`, `NCHITTEST`, `GetButtonRects`).

