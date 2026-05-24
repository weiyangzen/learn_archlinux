### `sources/gaming/wine/dlls/comctl32/listview.c` (chunk `0-262144`, partial file)

**Purpose**
- Core Wine `comctl32` implementation of Win32 ListView behavior: item/column storage, selection/focus, hit-testing, scrolling, painting, notifications, edit-label flow, and view-specific layout (`ICON`, `SMALLICON`, `LIST`, `DETAILS`).
- This chunk covers most foundational internals and a large part of message-side helpers; it ends mid-function at `LISTVIEW_SetExtendedListViewStyle`.

**Important symbols / configuration**
- `LISTVIEW_INFO`: central state object (window handles, item DPAs, selection ranges, styles, metrics, image lists, scroll/focus/edit/drag/marquee state, colors/fonts).
- Data model:
  - `ITEM_INFO`, `SUBITEM_INFO`, `ITEM_ID`, `COLUMN_INFO`
  - DPA-backed arrays: `hdpaItems`, `hdpaItemIds`, `hdpaColumns`, `hdpaPosX/Y`
- Iteration/selection infra:
  - `RANGE`, `RANGES`, `ITERATOR`, `iterator_*`, `ranges_*`
  - Range compression is used for efficient selected-item tracking.
- Text and A/W compatibility:
  - `textdupTtoW`, `textsetptrT`, `notify_dispinfoT`, `get_ansi_notification`
- Rendering and geometry:
  - `LISTVIEW_GetItemMetrics`, `LISTVIEW_DrawItem`, `LISTVIEW_Refresh*`, `customdraw_fill`, `notify_customdraw`
  - Many layout constants (`ICON_*_PADDING`, `WIDTH_PADDING`, `REPORT_MARGINX`, etc.) define Win32-compatible spacing.
- Key behavior flags/styles:
  - `LVS_OWNERDATA`, `LVS_OWNERDRAWFIXED`, `LVS_EX_FULLROWSELECT`, `LVS_EX_GRIDLINES`, `LVS_EX_DOUBLEBUFFER`, `LVS_EX_SUBITEMIMAGES`, `LVS_EX_CHECKBOXES`.

**Dependencies**
- Win32 APIs (`winuser`, `gdi`, scrollbars, header control, edit control, notifications, accessibility events).
- Wine/common controls internals (`comctl32.h`, DPA APIs, `Str_SetPtr*`, `wine/debug.h`).
- Header control (`WC_HEADERW`) is tightly coupled for columns/order/rects.
- Image list APIs (`ImageList_*`) for item/state/drag visuals.

**Integration role**
- Acts as the ListView engine behind `comctl32` message handling and parent notifications.
- Bridges app callbacks (`LVN_GETDISPINFO`, `LVN_ITEMCHANGING/CHANGED`, `LVN_BEGIN/ENDLABELEDIT`, custom draw, owner-data find/cache hints) with internal cached state.
- Maintains Win32 behavioral compatibility including nuanced focus/selection/scroll semantics and owner-data delegation.

**Risks / weak points visible in this chunk**
- Known TODO/perf debt explicitly documented at file top (e.g., `LISTVIEW_GetNextItem` linear scans, partial features).
- Heavy reentrancy surface: many operations send notifications mid-mutation; window validity checks (`IsWindow`) are critical.
- Complex ownership/lifetime around text pointers and A/W conversions; easy to introduce leaks or stale pointers.
- Large branching by view/style makes regressions likely when changing shared helpers (`GetItemMetrics`, scrolling, hit-test).
- Mixed integer/pointer casts via DPA storage for coordinates (`LONG_PTR` casts) are fragile.
- Selection/focus invariants rely on synchronized state across `selectionRanges`, `nFocusedItem`, and callback masks.

**Study notes**
- Read in this order for comprehension:
  1. `LISTVIEW_INFO` + constants
  2. `ranges_*` and `iterator_*`
  3. Geometry (`GetItemOrigin`, `GetItemMetrics`, `GetItemRect`, `HitTest`)
  4. State mutation (`SetItemT`, `InsertItemT`, `DeleteItem`, selection helpers)
  5. Paint path (`Refresh*`, custom draw)
  6. Notification bridges (`notify_*`, `GetItemT` owner-data path)
- Track two key invariants while studying:
  - “Visual rects are view-dependent and origin-adjusted late.”
  - “Selection/focus may be app-owned (`uCallbackMask`) or control-owned; code handles both.”
