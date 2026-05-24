# Research: sources/gaming/wine/dlls/comctl32/listview.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/comctl32/listview.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/comctl32/listview.c/chunk-6cde0d396ab9-00001-of-00002_research.md` |
| 2 | 262144-356005 | `Docs/researches/chunks/sources/gaming/wine/dlls/comctl32/listview.c/chunk-6cde0d396ab9-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6cde0d396ab9-00001-of-00002`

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

### Chunk 2: `chunk-6cde0d396ab9-00002-of-00002`

## `sources/gaming/wine/dlls/comctl32/listview.c` (chunk `262144-356005`)

### Purpose
This chunk is the core state-transition and message-handling layer of Wine’s ListView control (`comctl32`): it applies style/view changes, manages item/layout metadata, handles input/scroll/paint/lifecycle messages, and routes `LVM_*`/`WM_*` calls through `LISTVIEW_WindowProc`.

### Important symbols and configuration
- Style/ex-style mutation paths:
  - `LISTVIEW_SetExtendedListViewStyle` logic in this chunk handles `LVS_EX_CHECKBOXES`, `LVS_EX_HEADERDRAGDROP`, `LVS_EX_GRIDLINES`, `LVS_EX_TRANSPARENTBKGND`, `LVS_EX_HEADERINALLVIEWS`.
  - `LISTVIEW_StyleChanged` / `LISTVIEW_StyleChanging` enforce view/style transitions (notably `LVS_OWNERDATA` immutability after set).
- View/image/layout:
  - `LISTVIEW_SetView`, `LISTVIEW_SetImageList`, `LISTVIEW_SetIconSpacing`, `set_icon_size`, `LISTVIEW_UpdateSize`.
  - Header behavior driven by `LVS_REPORT`, `LVS_NOCOLUMNHEADER`, and `LVS_EX_HEADERINALLVIEWS`.
- Owner-data behavior:
  - `LISTVIEW_SetItemCount` is meaningful mainly for `LVS_OWNERDATA` and honors flags like `LVSICF_NOSCROLL`, `LVSICF_NOINVALIDATEALL`.
- Selection/state:
  - `LISTVIEW_SetItemState` supports item-wide (`nItem == -1`) updates, with restrictions for `LVS_SINGLESEL` and focused-state rules.
- Sorting:
  - `LISTVIEW_SortItems` + callbacks `LISTVIEW_CallBackCompare` / `...CompareEx` use DPA cloning/sorting and then restore focus/selection metadata.
- Window message router:
  - `LISTVIEW_WindowProc` is a large dispatch table for most ListView public API messages and key window events.

### Dependencies
- Win32 APIs: window/class management, scroll APIs, GDI painting, theme APIs (`DrawThemeBackground`, etc.), system metrics/parameters.
- Common controls internals:
  - DPA (`DPA_Create/Clone/Sort/Destroy`) for item and column storage.
  - Range helpers (`ranges_*`) for selection compression.
  - Notification helpers (`notify_*`) for `LVN_*`, `NM_*`, header forwards.
- Header control integration via `HDM_*`, `HDN_*` messages.
- Image list APIs (`ImageList_*`) and ownership controlled by `LVS_SHAREIMAGELISTS`.

### Integration role
This section is the control’s operational hub:
- Converts public ListView messages into internal mutations.
- Keeps view/header/scroll/item geometry coherent after style, font, size, and data changes.
- Mediates app notifications and user interaction semantics (keyboard, mouse, edit-label timing, drag thresholds).
- Preserves Windows-compat behavior, including quirks (e.g., invalidation expectations on `WM_SETREDRAW`).

### Risks and edge cases
- Ownership pitfalls for image lists when toggling checkboxes and `LVS_SHAREIMAGELISTS`.
- Large `nItemCount` operations can be O(n) (state updates, selection rebuild after sort).
- Several features are explicitly unimplemented/stubbed (`LV_VIEW_TILE`, some `LVM_GET*`/group APIs), so app compatibility gaps remain.
- Magic/heuristic behavior exists (icon wheel scroll line size comment: 37) and may diverge from native in edge cases.
- `LISTVIEW_TrackMouse` runs a local message pump; possible reentrancy complexity.
- Header resize/track invalidation paths are intricate and sensitive to column order/width synchronization.

### Study notes
- Track owner-data vs non-owner-data code paths first; many APIs intentionally no-op/fail for owner-data.
- Follow `LISTVIEW_UpdateItemSize` + `LISTVIEW_UpdateSize` + `LISTVIEW_UpdateScroll` call chains to understand geometry consistency.
- Use `LISTVIEW_WindowProc` as the map of external API surface to internal implementation.
- Header notifications (`HDN_*`) are key to column UX and repaint behavior in report view.
