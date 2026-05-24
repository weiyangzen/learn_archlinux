# Research: sources/gaming/wine/dlls/win32u/winstation.c

Source group: `group-019643-eb0573569887`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/win32u/window.c`

**Purpose**
Implements a large portion of Wine’s `win32u` window-management behavior: handle/object lookup, window hierarchy queries, style/placement mutations, show/hide/min/max flows, region/surface updates, coordinate transforms, creation/destruction, and many `NtUser*` entry points.

**Important symbols/configuration**
- Handle/object plumbing:
  - `USER_HANDLE_TO_INDEX`, `USER_HANDLE_FROM_INDEX`, `client_objects[]`
  - `alloc_user_handle`, `get_user_entry*`, `get_user_handle_ptr`, `free_user_handle`
- Shared-memory window reads:
  - `get_shared_window`, `get_window_class_locator`
  - seqlock-style read retry via `OBJECT_LOCK_INIT` + `STATUS_PENDING`
- Window/surface orchestration:
  - `set_window_pos`, `apply_window_pos`, `get_window_surface`, `update_window_state`
  - `update_surface_region`, `client_surface_*` API and `surfaces_lock`
- Style/data access:
  - `get_window_long_size`, `set_window_long_internal`, `set_window_style_bits`
  - Private range protection via `in_private_data_range`, `NtUserSetWindowFNID`
- DPI and coordinate handling:
  - `get_window_dpi_awareness_context`, `get_dpi_for_window`, `map_dpi_winpos`, `map_window_points`
- Lifecycle:
  - `NtUserCreateWindowEx`, `destroy_window`, `NtUserDestroyWindow`, `destroy_thread_windows`
- Startup/show semantics:
  - `startup_info_flags`, `startup_show_window`, `show_window`

**Dependencies**
- Wine server RPC (`SERVER_START_REQ`, many `get_*`, `set_*`, `destroy_*` requests).
- Shared session state (`shared_session->user_entries`, `find_shared_session_object` from winstation layer).
- GDI/region/surface APIs (`NtGdi*`, `window_surface_*`).
- Driver backend hooks (`user_driver->pSetParent`, `pWindowPosChanged`, `pCreateWindow`, `pShowWindow`, etc.).
- Messaging/hook subsystems (`send_message`, `call_hooks`, CBT/SHELL hooks, WinEvent notifications).

**Integration role**
Acts as the central bridge between Win32-facing window APIs and Wine internals: local `WND` cache + server truth + driver backend. It keeps geometry/style/state consistent across process/thread boundaries, DPI contexts, and rendering surfaces.

**Risks**
- High complexity and reentrancy risk (many message sends during mutation paths like `SetWindowPos`, `ShowWindow`, destroy).
- Cross-process fallbacks can diverge from local fast paths (`WND_OTHER_PROCESS` branches).
- Concurrency sensitivity around shared-memory seqlock reads and surface list locking.
- Numerous compatibility hacks and semi-stubs (`FIXME`) imply behavior gaps (e.g., some cross-process or legacy API corners).
- Style/placement transitions combine server state, client cache, and driver callbacks; ordering bugs can be subtle.

**Study notes**
- Start from `NtUserSetWindowPos` → `set_window_pos` → `calc_winpos`/`calc_ncsize` → `get_window_surface` → `apply_window_pos`.
- Trace `NtUserCreateWindowEx` end-to-end to understand creation order (`CBT`, `WM_NCCREATE`, `WM_CREATE`, driver create, initial show).
- Compare local vs. server-backed paths in `get_window_long_size`, `get_parent`, `get_window_rects`.
- Pay special attention to DPI mapping boundaries (`thread dpi` vs `window dpi` vs `raw monitor dpi`).
- Destroy path is multi-phase; follow `user_destroy_window` + `send_destroy_message` + `destroy_window` + handle free.

---

## FILE: `sources/gaming/wine/dlls/win32u/winstation.c`

**Purpose**
Implements window-station/desktop management and shared-session mapping for `win32u`: creation/open/close/set APIs, thread/process winstation-desktop binding, and cached access to shared desktop/queue/input objects.

**Important symbols/configuration**
- Shared session mapping/cache:
  - `shared_session`, `session_blocks`, `session_lock`
  - `map_shared_session_block`, `find_shared_session_block`, `find_shared_session_object`
- Seqlock helpers:
  - `shared_object_acquire_seqlock`, `shared_object_release_seqlock`
- Per-thread shared cache:
  - `session_thread_data`, `get_session_thread_data`
  - `get_shared_desktop`, `get_shared_queue`, `get_shared_input`
- Winstation/desktop APIs:
  - `NtUserCreate/Open/CloseWindowStation`, `NtUserSetProcessWindowStation`
  - `NtUserCreate/Open/CloseDesktop`, `NtUserSetThreadDesktop`, `NtUserOpenInputDesktop`, `NtUserSwitchDesktop`
- Desktop bootstrap:
  - `get_desktop_window` (including explorer startup fallback)
  - `winstation_init`, `get_default_desktop`, `get_winstations_dir_handle`

**Dependencies**
- NT object manager/syscalls (`NtOpenSection`, `NtMapViewOfSection`, directory objects, process creation).
- Wine server RPC for station/desktop/input/queue locators and metadata.
- User thread info (`get_user_thread_info`) and display cache management (`update_display_cache`, `reset_monitor_update_serial`).
- Driver integration via `user_driver->pSetDesktopWindow` and desktop creation callback.

**Integration role**
Provides the shared-memory/object foundation consumed by window/input code (including `window.c`), and initializes the process/thread attachment to the right winstation/desktop so GUI operations have valid backing objects.

**Risks**
- Cache invalidation correctness is critical (`shared_input_cache` id checks, foreground changes, locator churn).
- Mapping logic depends on section offsets and allocation granularity; mistakes could cause invalid pointers.
- Desktop bootstrap path can fail or race (explorer spawn fallback).
- Some object info functionality is partial (`UOI_USER_SID` unsupported; various `FIXME` notes).

**Study notes**
- Read initialization flow in order: `shared_session_init` then `winstation_init`.
- Follow how locator `{id, offset}` pairs become stable pointers (`find_shared_session_object`) and how seqlock retry is used.
- Understand cache selection in `get_shared_input` (`current`, `foreground`, `other-thread`) and reset conditions.
- For desktop issues, inspect `NtUserSetThreadDesktop` effects on thread-local caches and top/msg window reset.

