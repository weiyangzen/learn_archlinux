# Research: sources/desktop/glib/gio/kqueue/gkqueuefilemonitor.c

Source group: `group-009788-24e2ea74366e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `/home/sansha/Github/learn_archlinux/sources/desktop/glib/gio/kqueue/dep-list.c`
- **Purpose:** Implements linked-list snapshots of directory entries (`name + inode`) and a diff engine that classifies changes (added, removed, moved, replaced, overwritten) for kqueue directory monitoring.
- **Important symbols/config:** `dep_list`; `dl_listing`, `dl_diff`, `dl_calculate`; `EXCLUDE_SIMILAR` macro; callback dispatch via `traverse_cbs`; optional debug gate `kdl_debug_enabled`.
- **Dependencies:** GLib (`gboolean`, `g_warning`, `G_STMT_START`), POSIX dir APIs (`opendir/readdir/closedir`), libc alloc/string, inode metadata from `dirent`.
- **Integration role:** Core change-classification layer used by kqueue helper code to turn raw directory snapshots into higher-level monitor events.
- **Risks:**  
  - `EXCLUDE_SIMILAR` appears to miss `added_list##_prev = added_list##_iter` during inner traversal, which can corrupt list removal when match is not head.  
  - `dl_listing` can leak an unlinked `iter` node on allocation failure after non-head allocation.  
  - `dl_calculate` does not explicitly handle shallow-copy allocation failures beyond propagating `NULL`, so low-memory behavior may silently degrade event quality.
- **Study notes:** The model is inode-driven for rename/move detection and pathname-driven for overwrite detection; understanding callback ordering in `dl_calculate` is key to event semantics.

### `/home/sansha/Github/learn_archlinux/sources/desktop/glib/gio/kqueue/dep-list.h`
- **Purpose:** Public interface for directory snapshot lists and diff traversal callbacks.
- **Important symbols/config:** `dep_list`; callback typedefs (`single_entry_cb`, `dual_entry_cb`, `list_cb`, `no_entry_cb`); `traverse_cbs` contract; exported routines (`dl_listing`, `dl_diff`, `dl_calculate`, etc.).
- **Dependencies:** `sys/types.h` for `ino_t`; consumed by kqueue monitor/helper sources.
- **Integration role:** Defines the ABI contract between generic list/diff logic and backend-specific event emitters.
- **Risks:** Ownership semantics are implicit (`dl_create` takes non-copied path, `dl_free` frees `path`), so misuse across modules can cause double-free/use-after-free.
- **Study notes:** `traverse_cbs` field order matters; initializer mistakes can remap semantic events.

### `/home/sansha/Github/learn_archlinux/sources/desktop/glib/gio/kqueue/gkqueuefilemonitor.c`
- **Purpose:** GLib `GLocalFileMonitor` backend implementation using BSD `kqueue`/`EVFILT_VNODE`, including per-monitor subscriptions and event translation.
- **Important symbols/config:** `GKqueueFileMonitor`; global `kq_queue` + `kq_source`; `kq_lock`; `_kqsub_*` lifecycle; `note_all()` event mask; fallback path when `O_EVTONLY` unavailable.
- **Dependencies:** GLib/GIO object model, worker context source APIs, BSD kqueue/stat/open/fstat, helper modules (`kqueue-helper`, `kqueue-missing`, `dep-list`).
- **Integration role:** Main runtime bridge from kernel vnode notifications to `GFileMonitorEvent` emissions; coordinates missing-file recovery and directory diffing.
- **Risks:**  
  - `_kqsub_cancel` requires `kq_lock`; `finalize` calls it without explicit lock, relying on lifecycle assumptions.  
  - Event mapping is lossy for rename target discovery (kqueue limitation), so rename may surface as delete in some paths.  
  - Complex interactions among directory/file dual subscriptions can produce subtle duplicate/suppressed events if assumptions drift.
- **Study notes:** Distinguish three monitored-target cases (directory, file, hard-link path); file monitoring intentionally uses both parent-dir and file subscriptions.

### `/home/sansha/Github/learn_archlinux/sources/desktop/glib/gio/kqueue/kqueue-helper.c`
- **Purpose:** Adapts `dep-list` diff callbacks into concrete `GFileMonitorEvent` emissions for directory changes.
- **Important symbols/config:** `handle_ctx`; handlers `handle_created/deleted/moved/overwritten`; static `traverse_cbs cbs`; `_kh_dir_diff`.
- **Dependencies:** GLib/GIO monitor source emission API, POSIX `stat`, `dep-list` diff engine, `kqueue_sub` from helper header.
- **Integration role:** Called from kqueue callback when directory writes occur; converts snapshot deltas into user-visible events.
- **Risks:**  
  - `traverse_cbs` maps both `replaced` and `moved` to `handle_moved`; may blur semantic distinction depending on consumer expectations.  
  - Emits CREATED then immediate CHANGES_DONE_HINT heuristically; can diverge from actual write completion timing.
- **Study notes:** `handle_deleted` is runtime-gated (`handle_deleted` flag) to avoid duplicate delete events when file-specific monitor already reports delete.

### `/home/sansha/Github/learn_archlinux/sources/desktop/glib/gio/kqueue/kqueue-helper.h`
- **Purpose:** Declares shared kqueue subscription struct and cross-module helper APIs.
- **Important symbols/config:** `kqueue_sub` fields (`filename`, `basename`, `fd`, `deps`, `is_dir`, `source`, `mon`); APIs `_kqsub_start_watching`, `_kh_dir_diff`, `_km_add_missing`, `_km_scan_missing`, `_km_remove`.
- **Dependencies:** GLib/GIO monitor types, `dep-list`.
- **Integration role:** Central interface layer linking monitor core, missing-file scanner, and directory diff logic.
- **Risks:** Internal-style functions are globally visible in this compilation unit set; correctness depends on lock/ownership discipline not encoded in signatures.
- **Study notes:** `fd == -1` is the active/inactive subscription state sentinel across subsystems.

### `/home/sansha/Github/learn_archlinux/sources/desktop/glib/gio/kqueue/kqueue-missing.c`
- **Purpose:** Tracks subscriptions whose targets do not currently exist and retries activation on a timer.
- **Important symbols/config:** `missing_subs_list`, `missing_lock`, `scan_missing_running`, `SCAN_MISSING_TIME` (4s), `_km_add_missing`, `_km_scan_missing`, `_km_remove`.
- **Dependencies:** GLib list/locking/timer APIs, worker context, helper APIs for (re)starting watchers.
- **Integration role:** Ensures monitors on absent files eventually become active and emit CREATED once files appear.
- **Risks:**  
  - Removal path uses `g_slist_remove_link` without explicit free of detached link nodes, suggesting per-removal list-node leaks.  
  - Poll interval introduces up-to-4s latency unless forced scan path is used.  
  - Locking correctness depends on shared use patterns with kqueue callback and cancel paths.
- **Study notes:** `check_this_sub_only` supports immediate targeted scans (used to reduce creation latency for specific missing file monitors).

### `/home/sansha/Github/learn_archlinux/sources/desktop/glib/gio/kqueue/meson.build`
- **Purpose:** Build definition for kqueue backend static library.
- **Important symbols/config:** `kqueue_sources`; `static_library('kqueue', ...)`; hidden symbol visibility; PIC enabled; internal GIO compile args.
- **Dependencies:** `gioenumtypes_dep`, `libglib_dep`, `libgobject_dep`, `gmodule_inc_dep`, include dirs `configinc`/`glibinc`.
- **Integration role:** Packages all kqueue backend source files into a private static component consumed by GIO build.
- **Risks:** Backend inclusion is compile-time/platform-dependent elsewhere; this file alone does not encode feature gating.
- **Study notes:** Source list confirms module boundaries: monitor core, helper translation, missing-file scanner, and dep-list diff engine.

