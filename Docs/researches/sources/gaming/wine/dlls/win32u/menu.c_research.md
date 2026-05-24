# Research: sources/gaming/wine/dlls/win32u/menu.c

Source group: `group-019636-1c439e3ee076`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/gaming/wine/dlls/win32u/menu.c](/home/sansha/Github/learn_archlinux/sources/gaming/wine/dlls/win32u/menu.c)

**Purpose**
Implements Wine `win32u` menu/accelerator internals and `NtUser*` menu APIs: menu object lifecycle, item mutation/query, drawing/layout, popup/menu-bar tracking loops, system menu synthesis, and accelerator translation to `WM_COMMAND`/`WM_SYSCOMMAND`.

**Important symbols / configuration**
- Core structs: `menu_item`, `menu`, `accelerator`, `MTRACKER`.
- Handle/object helpers: `grab_menu_ptr`, `release_menu_ptr`, `unsafe_menu_ptr`, `is_menu`.
- Key limits/flags:
  - `MAXMENUDEPTH` (30) for submenu recursion safety.
  - Tracking flags `TF_*` and internal `TPM_*` bits for menu loop state.
  - Item/style masks (`MENUITEMINFO_TYPE_MASK`, `MENUITEMINFO_STATE_MASK`, `IS_STRING_ITEM`, `IS_MAGIC_BITMAP`).
- Global state:
  - `top_popup`, `top_popup_hmenu` (single active tracked popup).
  - `exit_menu` (loop break signal for `NtUserEndMenu`).
  - Cached UI resources (`menucharsize`, menu fonts, arrow bitmap).
- Exported behavior cluster:
  - Accelerators: `NtUserCreate/Copy/DestroyAcceleratorTable`, `NtUserTranslateAccelerator`.
  - Menu CRUD/queries: `NtUserCreate*Menu`, `NtUserDestroyMenu`, `NtUserThunkedMenuItemInfo`, `NtUserRemove/DeleteMenu`, `NtUserGetMenuBarInfo`, etc.
  - Tracking/rendering: `NtUserTrackPopupMenuEx`, `track_menu`, `draw_menu_item`, `calc_*_size`.

**Dependencies**
- Internal Wine user/gdi/window layers via `ntuser_private.h`, `ntgdi_private.h`.
- Heavy reliance on Win32 message flow (`WM_INITMENU*`, `WM_MENUSELECT`, `WM_DRAWITEM`, `WM_MEASUREITEM`, etc.).
- Uses low-level handle/object APIs (`alloc_user_handle`, `free_user_handle`, `get_user_handle_ptr`) and window internals (`get_win_ptr`, style/class fields).

**Integration role**
- Acts as the central in-process menu engine for Wine’s Win32 subsystem.
- Bridges app-visible menu APIs to internal object model, painting, and event dispatch.
- Coordinates with window frame/system-menu logic (`WS_SYSMENU`, MDI buttons, `SC_*` items) and accelerator processing pipeline.

**Risks / caveats**
- `unsafe_menu_ptr()` is explicitly marked unsafe; lifetime/race hazards if objects change concurrently.
- Global popup state (`top_popup*`, `exit_menu`) implies single active tracking path; reentrancy/thread interactions are sensitive.
- Recursive traversal (`find_menu_item`, `find_submenu`, `menu_depth`) can be complex; loop prevention exists but correctness depends on set-time checks.
- Several compatibility/workaround branches (`Word 95`, Win9x behavior notes) increase edge-case complexity.
- Partial style support: `MNS_AUTODISMISS`, `MNS_DRAGDROP`, `MNS_MODELESS` logged as unimplemented (`FIXME`).

**Study notes**
- For behavior debugging, focus on `track_menu` state machine plus helpers (`menu_button_*`, `menu_key_*`, `show_sub_popup`, `hide_sub_popups`).
- For visual/layout issues, inspect `calc_menu_item_size`, `calc_popup_menu_size`, `draw_menu_item`, and magic bitmap paths (`HBMMENU_*`).
- For command-dispatch mismatches, trace `translate_accelerator` decision branches and `get_menu_state` checks before message posting.

