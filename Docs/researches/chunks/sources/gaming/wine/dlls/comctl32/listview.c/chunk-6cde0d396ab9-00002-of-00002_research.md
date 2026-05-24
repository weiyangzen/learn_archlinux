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
