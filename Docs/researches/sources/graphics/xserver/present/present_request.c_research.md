# Research: sources/graphics/xserver/present/present_request.c

Source group: `group-022515-0b2b39d64bfb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/xserver/present/meson.build`
- **Purpose:** Builds the Present extension implementation as static library `libxserver_present`.
- **Important symbols/config:** `srcs_present` defines module composition; `hdrs_present` (`present.h`, `presentext.h`) exported only when `build_xorg` is true.
- **Dependencies:** `common_dep`, `epoll_dep`, and `presentproto >= 1.2`.
- **Integration role:** Wires Present core/runtime files into Xserver build and installs SDK headers for Xorg module consumers.
- **Risks:** Build-time feature skew if `presentproto` version or `DRI3`-guarded code expectations differ from compile configuration.
- **Study notes:** Use this file as the authoritative source of Present module boundaries and external ABI header exposure.

---

### FILE: `sources/graphics/xserver/present/present.c`
- **Purpose:** Core helper APIs for CRTC selection, copy-based present path, MSC target computation, and dispatch to per-screen Present backend.
- **Important symbols/config:** `present_query_capabilities`, `present_get_crtc`, `present_copy_region`, `present_get_target_msc`, `present_pixmap`, `present_notify_msc`.
- **Dependencies:** `present_screen_priv` hooks, RandR (`RRCrtcPtr`), GC APIs (`GetScratchGC`, `CopyArea`), fence helpers, Present protocol options.
- **Integration role:** Thin front door used by request layer and lower execution paths; centralizes common policy (especially MSC math).
- **Risks:** `present_copy_region` consumes clip region through scratch GC semantics; callers must respect ownership expectations. MSC arithmetic depends on wrap-safe `msc_is_after`.
- **Study notes:** `present_get_target_msc()` is key for protocol timing semantics (sync vs async, divisor/remainder rules).

---

### FILE: `sources/graphics/xserver/present/present.h`
- **Purpose:** Public server-side Present API and driver hook contract (`present_screen_info`).
- **Important symbols/config:** `PresentFlipReason`, callback typedefs (`get_ust_msc`, `queue_vblank`, `flip`, `unflip`...), `PRESENT_SCREEN_INFO_VERSION=1`, exported APIs like `present_screen_init`, `present_event_notify`.
- **Dependencies:** `presentproto.h`, RandR types, window/pixmap/sync types.
- **Integration role:** Defines how DDX/drivers expose vblank/flip capabilities to Present core.
- **Risks:** ABI-style contract: missing/incorrect hook implementation can degrade to copy path or break event timing.
- **Study notes:** `check_flip2` + `PresentFlipReason` extends diagnostics/behavior beyond boolean flip checks.

---

### FILE: `sources/graphics/xserver/present/present_event.c`
- **Purpose:** Manages Present event subscriptions/resources and sends GE events (Configure/Complete/Idle).
- **Important symbols/config:** `present_event_type`, `present_select_input`, `present_send_*_notify`, `present_event_swap`, `present_event_init`.
- **Dependencies:** X resource DB (`AddResource`, `FreeResource`), Generic Events (`GERegisterExtension`), per-window private event lists.
- **Integration role:** Bridges internal completion/idle/config actions to client-visible extension events.
- **Risks:** Per-window linked-list/resource consistency is critical; stale entries avoided via `present_free_event` and `present_free_events`.
- **Study notes:** Event mask usage differs by event (`1 << PresentConfigureNotify` vs `Present*Mask` constants); check protocol definitions when extending.

---

### FILE: `sources/graphics/xserver/present/present_execute.c`
- **Purpose:** Execution-phase helpers for waiting, copy execution, and post-completion mode selection.
- **Important symbols/config:** `present_execute_wait`, `present_execute_copy`, `present_execute_post`; DRI3 syncobj wait via `eventfd`.
- **Dependencies:** Fence wrappers, screen private `re_execute/queue_vblank/flush(_fenced)` hooks, optional DRI3 syncobj API.
- **Integration role:** Reusable execution primitives called by scheduler (`present_scmd.c`).
- **Risks:** Re-execution loops if fence/syncobj signaling behavior is inconsistent; eventfd lifecycle must be closed on all paths.
- **Study notes:** `present_execute_post` determines protocol CompleteMode (Copy/SuboptimalCopy/Skip).

---

### FILE: `sources/graphics/xserver/present/present_fake.c`
- **Purpose:** Software/fallback vblank timing implementation using timers.
- **Important symbols/config:** `present_fake_get_ust_msc`, `present_fake_queue_vblank`, `present_fake_abort_vblank`, `present_fake_screen_init`, global `FakeScreenFps`.
- **Dependencies:** `OsTimer`, `xorg_list`, `GetTimeInMicros`, `present_event_notify`.
- **Integration role:** Used when no CRTC vblank source is available (or as off-screen/blanked fallback).
- **Risks:** Timing granularity/jitter from millisecond timer conversion; global queue needs proper init/teardown discipline.
- **Study notes:** Default fake FPS policy is context-sensitive: 1 Hz with hardware-vblank-capable screen, else 60 Hz.

---

### FILE: `sources/graphics/xserver/present/present_fence.c`
- **Purpose:** Wraps `SyncFence` with trigger callbacks and safe lifetime handling.
- **Important symbols/config:** `struct present_fence`, `present_fence_create/destroy`, `present_fence_check_triggered`, `present_fence_set_callback`, `present_fence_id`.
- **Dependencies:** X Sync internals (`SyncTrigger`, `SyncAdd/DeleteTriggerToSyncObject`).
- **Integration role:** Normalizes fence usage for Present scheduling, idle notification, and wait gating.
- **Risks:** Callback pointer must be valid when trigger fires; destroyed fence path handled by nulling `fence`, so callers must tolerate detached wrapper.
- **Study notes:** Trigger’s `CheckTrigger` simply checks callback presence, making callback registration itself part of readiness semantics.

---

### FILE: `sources/graphics/xserver/present/present_notify.c`
- **Purpose:** Handles additional “notify targets” attached to a present request.
- **Important symbols/config:** `present_create_notifies`, `present_destroy_notifies`, `present_add_window_notify`, `present_clear_window_notifies`.
- **Dependencies:** Window lookup/authorization (`dixLookupWindow`), per-window notify lists.
- **Integration role:** Supports fan-out completion notifications to multiple windows/serials.
- **Risks:** Partial-construction cleanup path is non-trivial (`added` count + destroy); window destruction handled by nulling `notify->window`.
- **Study notes:** `num_notifies < 0` maps to `BadLength`; `0` is valid no-op.

---

### FILE: `sources/graphics/xserver/present/present_priv.h`
- **Purpose:** Internal Present core header: private structs, hooks, inline utilities, and inter-file prototypes.
- **Important symbols/config:** `present_screen_priv`, `present_window_priv`, `present_vblank`, function pointer hook tables, `msc_is_after`, debug macro `DebugPresent`.
- **Dependencies:** DIX/screen/window internals, RandR, Sync, XFixes, DRI3.
- **Integration role:** Defines internal architecture and mode abstraction layer used across all Present source files.
- **Risks:** Large shared state surface (flip pending/current, queues, fences, syncobjs); incorrect ownership/order can cause leaks or use-after-free.
- **Study notes:** This file is the best map for call graph and dataflow across `present_*` modules.

---

### FILE: `sources/graphics/xserver/present/present_request.c`
- **Purpose:** Protocol request handlers and byte-swapped handlers for Present extension.
- **Important symbols/config:** `proc_present_*` and `sproc_present_*` vectors, `proc_present_pixmap_common`, validation macros for fence/CRTC, option/divisor checks.
- **Dependencies:** X request machinery (`REQUEST_*`), RandR lookup, Sync fence verification, DRI3 syncobj verification (guarded).
- **Integration role:** Validates client input and forwards to core (`present_pixmap`, `present_notify_msc`, etc.).
- **Risks:** Request-length/notify parsing correctness is critical; strict option and remainder validation prevents undefined scheduling behavior.
- **Study notes:** `proc_present_query_capabilities` accepts either window or CRTC XID in `target` (dual-interpretation path).

---

### FILE: `sources/graphics/xserver/present/present_scmd.c`
- **Purpose:** Default “screen command” Present mode: scheduling, flip/copy decision, queue management, unflip lifecycle.
- **Important symbols/config:** global queues `present_exec_queue`/`present_flip_queue`, `present_execute`, `present_check_flip`, `present_event_notify`, `present_scmd_pixmap`, mode hook init.
- **Dependencies:** Driver hooks in `present_screen_info`, fake vblank backend, damage tracking, tree pixmap replacement, fence/sync execution helpers.
- **Integration role:** Core runtime engine coordinating requests into vblank events, flips, copies, completion notifications.
- **Risks:** Complex state machine (`flip_pending`, `flip_window`, `unflip_event_id`, `flip_ready`) is concurrency/order sensitive. TearFree-specific paths have nuanced MSC adjustments.
- **Study notes:** Read with `present_vblank.c` together; this file controls when vblank objects move between exec/flip queues and when they complete.

---

### FILE: `sources/graphics/xserver/present/present_screen.c`
- **Purpose:** Screen/window private setup, lifecycle hooks, extension initialization entrypoint.
- **Important symbols/config:** `present_screen_private_key`, `present_window_private_key`, wrapped hooks (`CloseScreen`, `DestroyWindow`, `ConfigNotify`, `ClipNotify`), `present_extension_init`.
- **Dependencies:** DIX private keys, extension registration (`AddExtension`), screen traversal.
- **Integration role:** Connects Present into Xserver object lifecycle and initializes per-screen mode hooks.
- **Risks:** Wrapper/unwrap correctness is mandatory to avoid recursion or lost original hooks; destruction path must clear vblank/events/notifies/flip state in order.
- **Study notes:** `present_screen_init` is idempotent per screen (checks existing private before allocating).

---

### FILE: `sources/graphics/xserver/present/present_vblank.c`
- **Purpose:** Allocation/init/destruction of per-request `present_vblank` objects and completion fan-out.
- **Important symbols/config:** `present_vblank_init/create/scrap/destroy`, `present_vblank_notify`.
- **Dependencies:** Region duplication/destruction, pixmap refcounting, fence wrappers, notify subsystem, optional DRI3 syncobj refcount/fd handling.
- **Integration role:** Encapsulates request execution state and resource ownership across scheduling lifecycle.
- **Risks:** Resource-heavy object with many optional members; failure paths rely on strict cleanup sequencing. `present_vblank_scrap` differs from full destroy semantics.
- **Study notes:** Flip eligibility is decided here initially (`check_flip`) but may later be revised by scheduler/window changes.

---

### FILE: `sources/graphics/xserver/present/presentext.h`
- **Purpose:** Minimal external header exposing Present extension init symbol.
- **Important symbols/config:** `_X_EXPORT void present_extension_init(void);`
- **Dependencies:** Xfuncproto visibility macros.
- **Integration role:** Entry declaration used by extension registration/bootstrap code.
- **Risks:** Minimal; mainly ABI visibility.
- **Study notes:** Useful as the top-level extension boundary marker.

