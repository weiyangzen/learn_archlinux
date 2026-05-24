# Research: sources/graphics/xserver/hw/xfree86/drivers/modesetting/drmmode_display.c

Source group: `group-022382-3a505a11eb53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/dri2.c`

- **Purpose**: Implements DRI2 support for the modesetting driver (GBM/glamor path), including buffer creation, copy/blit swap fallback, vblank-based swap scheduling, and optional page-flip flow.
- **Important symbols/config**
  - `ms_dri2_create_buffer2` / `ms_dri2_destroy_buffer2`: DRI2 buffer lifecycle tied to glamor pixmaps.
  - `ms_dri2_schedule_swap`, `ms_dri2_schedule_wait_msc`, `ms_dri2_get_msc`: MSC/UST timing and vblank queue integration.
  - `ms_dri2_frame_event_*` resource hooks: tracks pending swap/wait events against client/drawable lifetime.
  - `can_flip`, `can_exchange`, `ms_dri2_exchange_buffers`: pageflip eligibility and BO/pixmap exchange logic.
  - `ms_dri2_screen_init`: registers DRI2 callbacks and driver names (including Intel VDPAU fallback to `va_gl`).
- **Dependencies**
  - Xorg DRI2 API (`DRI2ScreenInit`, `DRI2SwapComplete`, `DRI2BlockClient`), X resource system, region/GC copy path.
  - Modesetting vblank queue helpers (`ms_drm_queue_alloc`, `ms_queue_vblank`, `ms_get_crtc_ust_msc`).
  - glamor GBM export/import (`name_from_pixmap`, EGL driver query, buffer exchange).
- **Integration role**: Sits between DRI2 clients and kernel/display timing; called from `driver.c` during screen init/close and cooperates with Present/pageflip state in `drmmode`.
- **Risks / edge cases**
  - Strong reliance on correct event cleanup; leaks/use-after-free avoided via resource tracking, but complexity is high.
  - Flip fallback paths are frequent; timing correctness depends on `target_msc` adjustments (`flip` offset).
  - Apparent type mismatch in `ms_dri2_flip_abort` (`ms_present_vblank_event*` cast) is maintainability risk.
  - Snippet shows `REGION_INIT(pScreen, ...)` in `ms_dri2_blit_swap` without local `pScreen`; likely contextual macro/typo, worth verifying in-tree.
- **Study notes**
  - Trace `ms_queue_vblank` + DRM event dispatch implementation to fully validate swap timing behavior.
  - Compare DRI2 flow with Present flow to understand arbitration (`present_flipping`, `dri2_flipping` flags).

---

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/driver.c`

- **Purpose**: Main Xorg modesetting driver entrypoint: probe/open DRM device, PreInit/ScreenInit lifecycle, option parsing, damage/dirty handling, cursor/present hooks, DRI2/Present init, teardown.
- **Important symbols/config**
  - Driver registration: `modesetting` `DriverRec`, `Setup`, `Probe`, `ms_platform_probe`, `ms_pci_probe`.
  - Options table: `SWcursor`, `kmsdev`, `ShadowFB`, `AccelMethod`, `PageFlip`, `Atomic`, `VariableRefresh`, `TearFree`, etc.
  - Init path: `PreInit` (caps/options/features), `ScreenInit` (framebuffer, CRTC, DPMS, extensions), `CloseScreen`/`FreeScreen`.
  - Dirty/tearfree loops: `dispatch_dirty`, `ms_tearfree_update_damages`, `ms_tearfree_do_flips`, `msBlockHandler`.
  - VRR property wrappers: `ms_change_property` / `ms_delete_property` hook `_VARIABLE_REFRESH`.
- **Dependencies**
  - libdrm/KMS caps and master control, xf86Crtc/RandR, Damage/shadow/fb, glamor module symbols, DRI2 + Present helpers.
- **Integration role**: Orchestrates all major subsystems (drmmode display engine, glamor accel, DRI2/Present, PRIME/shared pixmaps, VRR controls) and installs runtime hooks into X screen ops.
- **Risks / edge cases**
  - Large conditional feature matrix (glamor vs shadow, atomic vs legacy, GPU screen vs primary, reverse PRIME) increases regression surface.
  - Global request-vector wrapping for VRR property handling is intrusive; unwrap failures are logged but could leave mixed handler state.
  - Master/fd ownership is shared across entities; refcount bugs would impact VT switch and cleanup correctness.
  - TearFree/dirty handling races with DRI2/Present flipping are mitigated by flags but remain sensitive.
- **Study notes**
  - Map feature gating by option + capability (`PageFlip`, `Atomic`, `TearFree`, `VariableRefresh`) to build a clear behavior matrix.
  - Follow block handler execution order to understand when damage is dispatched vs flips queued.

---

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/driver.h`

- **Purpose**: Core interface/header for modesetting driver state, options, event queue types, and cross-file function contracts.
- **Important symbols/config**
  - `modesettingRec`: central per-screen state (DRM fd, drmmode state, damage flags, atomic flags, VRR fields, shadow + glamor function tables).
  - `modesettingEntRec`: shared-entity fd/refcount and CRTC assignment tracking.
  - `ms_drm_queue` + callback typedefs: abstraction for queued vblank/pageflip event handling with abort support.
  - Option enum `modesettingOpts`: aligns with `driver.c` option table.
  - Declarations for DRI2, vblank, Present, pageflip, tearfree, DRM event draining.
- **Dependencies**
  - Xorg core types, DRM headers, CRTC/Damage/shadow, optional glamor+GBM APIs.
- **Integration role**: Contract boundary linking `driver.c`, `dri2.c`, `drmmode_display.c`, and other modules through shared types and callable entrypoints.
- **Risks / edge cases**
  - Feature fields are numerous and loosely grouped; easy to misuse flags without strict state transitions.
  - Function-pointer tables (shadow/glamor) require careful null-check discipline when features are absent.
- **Study notes**
  - Treat this file as the state-map: useful starting point before tracing control flow in `.c` files.

---

## `sources/graphics/xserver/hw/xfree86/drivers/modesetting/drmmode_display.c`

- **Purpose**: KMS/RandR display backend: CRTC/output discovery, mode setting (atomic + legacy), plane/property management, buffer objects, flips, cursor, gamma/CTM, hotplug/lease handling, shared-pixmap scanout paths.
- **Important symbols/config**
  - Atomic property helpers: `plane_add_prop[s]`, `crtc_add_prop`, `connector_add_prop`, `drmmode_prop_info_*`.
  - Modeset/flip core: `drmmode_crtc_set_mode`, `drmmode_crtc_flip`, `drmmode_set_desired_modes`, `drmmode_set_dpms`.
  - BO pipeline: `drmmode_create_bo`, `drmmode_bo_import`, `drmmode_create_initial_bos`, resize path `drmmode_xf86crtc_resize`.
  - Output path: `drmmode_output_init/detect/get_modes/create_resources/set_property`.
  - Shared pixmap + PRIME flip orchestration: `drmmode_EnableSharedPixmapFlipping`, `drmmode_SharedPixmapPresent*`.
  - TearFree per-CRTC buffers and damage copy helpers.
  - VRR hooks: connector capability detection and per-CRTC `VRR_ENABLED` property set.
- **Dependencies**
  - libdrm modeset/atomic/pageflip APIs, GBM/glamor (optional), RandR/Present, udev hotplug, shadow/dumb BO support.
- **Integration role**: Hardware-facing engine under the higher-level driver lifecycle in `driver.c`; provides most concrete display programming and runtime update behavior.
- **Risks / edge cases**
  - Dual atomic/legacy codepaths must stay behaviorally aligned; easy source of subtle bugs.
  - Dynamic connector hotplug/MST naming and output reuse logic is complex and stateful.
  - Resize and shared-pixmap paths can fail mid-transition; recovery code must preserve fb/BO consistency.
  - Gamma LUT/CTM/property blob management needs robust lifetime handling to avoid leaks and stale IDs.
- **Study notes**
  - Best next deep dive: property discovery/update (`drmmode_prop_info_update`) + atomic commit composition.
  - For PRIME/TearFree behavior, trace `drmmode_crtc_get_fb_id` and the shared-pixmap vblank handlers end-to-end.

