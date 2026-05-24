# Research: sources/graphics/xserver/hw/xfree86/drivers/modesetting/drmmode_display.h

Source group: `group-022383-ac1d1b9f1451`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/drmmode_display.h`
- **Purpose:** Central internal header for the modesetting DRM/KMS backend; defines core state structs, property enums, and cross-file function contracts for BO lifecycle, modeset, flip, TearFree, Present/DRI integration, and uevent handling.
- **Important symbols/config:**
  - `enum drmmode_*_property` and `drmmode_prop_info_rec`: property index tables used to cache DRM object properties (plane/CRTC/connector).
  - `drmmode_rec`: per-screen driver state (`fd`, `fb_id`, glamor/shadow/pageflip/tearfree/vrr flags, private keys for pixmap/sprite/vrr).
  - `drmmode_crtc_private_rec`: per-CRTC state including gamma LUT buffers, format/modifier support, rotation/TearFree buffers, MSC tracking (`msc_prev`, `msc_high`, `next_msc`), and flip enablement flags.
  - `msPixmapPrivRec`: shared-pixmap flipping metadata (sink/source damage/dirty/flip sequencing).
  - Compile-time feature gates: `CONFIG_UDEV_KMS`, `GLAMOR_HAS_GBM`.
- **Dependencies:** Xorg core types (`ScrnInfoPtr`, `xf86CrtcPtr`, `PixmapPtr`, `RegionRec`, private keys), libdrm mode APIs, optional libudev, optional GBM.
- **Integration role:** Serves as interface glue between `drmmode_display.c`, `pageflip.c`, `present.c`, `vblank.c`, and DRI2/present code paths.
- **Risks/constraints:**
  - Many behavior toggles (`pageflip`, `tearfree_enable`, `async_flip_secondaries`, `use_ctm`, `pending_modeset`) interact; invalid combinations can silently disable fast paths.
  - Multiple ownership-sensitive resources (`fb_id`, BO imports, property blobs, private keys) increase lifetime/cleanup complexity.
  - Mixed 32/64-bit MSC tracking is correctness-critical for Present timing.
- **Study notes:** Read this header first, then trace one flow end-to-end: `ms_present_flip` → `ms_do_pageflip` → `drmmode_crtc_flip` → DRM event callbacks → `present_event_notify`.

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/dumb_bo.c`
- **Purpose:** Minimal wrapper over DRM dumb-buffer ioctls for software-accessible scanout/storage buffers.
- **Important symbols/config:**
  - `dumb_bo_create`: `DRM_IOCTL_MODE_CREATE_DUMB`.
  - `dumb_bo_map`: `DRM_IOCTL_MODE_MAP_DUMB` + `mmap`.
  - `dumb_bo_destroy`: `munmap` + `DRM_IOCTL_MODE_DESTROY_DUMB`.
  - `dumb_get_bo_from_fd`: PRIME fd-to-handle import (`drmPrimeFDToHandle`) with externally supplied pitch/size.
- **Dependencies:** libdrm ioctl helpers, Linux mmap/ioctl, `errno`.
- **Integration role:** Backend for shadow/cursor/front-buffer paths where GBM/glamor isn’t used or where CPU mapping is needed.
- **Risks/constraints:**
  - Trusts caller-provided `pitch`/`size` in `dumb_get_bo_from_fd`; mismatches can corrupt assumptions downstream.
  - Returns raw ioctl/mmap errors; callers must normalize handling consistently.
- **Study notes:** Compare with GBM BO handling to understand when modesetting switches between dumb and GBM paths.

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/dumb_bo.h`
- **Purpose:** Public interface for dumb BO helpers.
- **Important symbols/config:**
  - `struct dumb_bo { handle, size, ptr, pitch }`.
  - Creation/map/destroy/import function prototypes.
- **Dependencies:** `stdint.h`; consumed by `drmmode_display.h` and C modules.
- **Integration role:** Shared abstraction so higher layers can treat dumb BOs uniformly.
- **Risks/constraints:** Struct is intentionally small and unversioned; any field semantic change impacts all callers.
- **Study notes:** Use as contract reference when auditing BO lifetime issues.

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/meson.build`
- **Purpose:** Build recipe for the `modesetting_drv` Xorg module plus symbol-resolution test and manpage installation.
- **Important symbols/config:**
  - `modesetting_srcs` includes `dri2.c`, `driver.c`, `drmmode_display.c`, `dumb_bo.c`, `pageflip.c`, `present.c`, `vblank.c`.
  - Dependencies: `common_dep`, `udev_dep`, `libdrm_dep`, `gbm_dep`.
  - `xorg_symbol_test` verifies no unresolved symbols against core server + optional GLX/glamor libs.
- **Dependencies:** Meson build context, Xorg build tree artifacts, conditional `build_glx` and `gbm_dep.found()`.
- **Integration role:** Encodes linkage/runtime expectations; symbol test is a guardrail against ABI drift.
- **Risks/constraints:** Conditional symbol-test args mean CI differences across feature matrices can hide unresolved-symbol issues until specific builds.
- **Study notes:** If adding new source or external APIs, update both `modesetting_srcs` and symbol-test expectations.

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/modesetting.man`
- **Purpose:** User-facing driver documentation (capabilities and xorg.conf options).
- **Important symbols/config:**
  - Declares support for KMS devices, RandR 1.2, glamor acceleration requirements.
  - Documents options: `SWcursor`, `kmsdev`, `ShadowFB`, `DoubleShadow`, `AccelMethod`, `PageFlip`, `VariableRefresh`, `AsyncFlipSecondaries`, `ZaphodHeads`, `UseGammaLUT`, `TearFree`, `Atomic`.
- **Dependencies:** Installed manpage templated via Meson (`@...@` substitutions).
- **Integration role:** Contract with operators/admins; many runtime flags in `drmmode_rec` map directly to these options.
- **Risks/constraints:** Behavior defaults/descriptions can drift from implementation over time (notably VRR/TearFree/atomic interactions).
- **Study notes:** Cross-check each documented option against parser/use sites in `driver.c`/`drmmode_display.c` during audits.

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/pageflip.c`
- **Purpose:** Implements page-flip submission, retry/drain behavior under event-queue pressure, and TearFree-aware flip completion semantics.
- **Important symbols/config:**
  - Event flushing: `ms_flush_drm_events_timeout`, `ms_flush_drm_events`, `ms_drain_drm_events`.
  - Flip tracking structs: `ms_flipdata` (shared flip transaction), `ms_crtc_pageflip` (per-CRTC queued entry).
  - Core path: `ms_do_pageflip` queues flips on all active CRTCs, handles async flags, imports GBM BO to FB, manages old/new `fb_id`.
  - TearFree bridge: `ms_tearfree_dri_flip`, `ms_tearfree_dri_notify`, `ms_do_tearfree_flip`, abort handlers.
  - Logging throttling for repetitive async flip failures (`ms_print_pageflip_error`).
- **Dependencies:** DRM event queue helpers from `vblank.c`, drmmode BO APIs, X Damage/Region, glamor GBM hooks, CRTC state in `drmmode_crtc_private_rec`.
- **Integration role:** Critical mid-layer between Present/DRI requests and low-level DRM flip ioctls; also synchronizes fake flips when TearFree owns physical flip timing.
- **Risks/constraints:**
  - Complex refcount/lifetime in `flipdata` across multi-CRTC success/failure paths.
  - Global retry loop relies on event draining; starvation/deadlock risk if queue state is pathological.
  - Async secondary flipping intentionally permits tearing; correctness tradeoff is explicit.
- **Study notes:** Trace all `goto` error legs in `ms_do_pageflip`; this is the highest-risk area for leaks/state rollback bugs.

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/present.c`
- **Purpose:** Hooks the X Present extension to modesetting’s vblank and pageflip machinery, including VRR control.
- **Important symbols/config:**
  - Present callbacks: `get_crtc`, `get_ust_msc`, `queue_vblank`, `abort_vblank`, `flush`, plus flip/unflip under `GLAMOR_HAS_GBM`.
  - Flip eligibility: `ms_present_check_unflip` and `ms_present_check_flip` gate on pageflip enabled, VT active, no rotations, stride constraints, glamor, format/modifier support, no pending modeset/sprites.
  - VRR orchestration: `ms_present_set_screen_vrr`; enabled only for eligible fullscreen flip window and disabled on unflip.
  - Event object: `ms_present_vblank_event` (`event_id`, `unflip`) passed through queue/flip handlers.
- **Dependencies:** Present extension API, RandR CRTC selection from `vblank.c`, pageflip logic from `pageflip.c`, DRM caps (`DRM_CAP_ASYNC_PAGE_FLIP`), drmmode VRR/property support.
- **Integration role:** User-visible presentation timing path; translates Present protocol operations into DRM queue entries and flip scheduling.
- **Risks/constraints:**
  - Eligibility checks are strict; many runtime conditions silently fall back to blit/vblank behavior.
  - Unflip path forcibly recreates modes on CRTCs if needed; sensitive to DPMS/state transitions.
  - TearFree fake-flip integration complicates abort semantics.
- **Study notes:** For latency/judder issues, inspect `check_flip` rejection reason flow and async-secondary policy interaction.

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/vblank.c`
- **Purpose:** Central DRM event queueing/dispatch and MSC/UST timebase handling for vblank/pageflip events.
- **Important symbols/config:**
  - Global queue: `ms_drm_queue` + monotonically increasing `ms_drm_seq`.
  - CRTC chooser helpers: `rr_crtc_covering_box`, `ms_dri2_crtc_covering_drawable`, `ms_randr_crtc_covering_drawable`.
  - Kernel MSC access: `ms_get_kernel_ust_msc` preferring 64-bit `drmCrtcGetSequence`, fallback `drmWaitVBlank`.
  - Queue submission: `ms_queue_vblank` with coalescing and fallback between `drmCrtcQueueSequence` and legacy vblank API.
  - MSC normalization: `ms_kernel_msc_to_crtc_msc` handles 32-bit wrap and 64-bit truth syncing.
  - Event dispatch: `ms_drm_sequence_handler` enforces FIFO-by-sequence semantics per CRTC and requeues pending targets.
- **Dependencies:** RandR internals, libdrm vblank/sequence APIs, Xorg fd notify hooks (`SetNotifyFd`), drmmode CRTC private MSC fields.
- **Integration role:** Timing backbone used by Present and pageflip code; ensures consistent 64-bit MSC exposed to user space.
- **Risks/constraints:**
  - Queue is static/global, not per-screen; correctness depends on stored `scrn/crtc` ownership and careful abort on screen close/regeneration.
  - Subtle ordering/coalescing logic; mistakes can misorder callbacks or starve events.
  - Mixed 32/64-bit event sources require robust wrap handling to avoid timestamp regressions.
- **Study notes:** Validate invariants around `q->msc`, `kernel_queued`, and `next_msc`; these govern queue pressure behavior and callback ordering.

