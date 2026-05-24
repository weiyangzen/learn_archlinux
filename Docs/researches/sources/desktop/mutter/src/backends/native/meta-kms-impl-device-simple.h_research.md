# Research: sources/desktop/mutter/src/backends/native/meta-kms-impl-device-simple.h

Source group: `group-011632-08001058835e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/backends/native/meta-kms-crtc.c`
- **Purpose:** Implements `MetaKmsCrtc` state ownership and timing logic: CRTC property/state reads, predicted state updates from `MetaKmsUpdate`, color pipeline tracking (degamma/CTM/gamma), VRR-aware presentation deadlines, and lease/status flags.
- **Important symbols/config:** `MetaKmsCrtc` struct fields (`current_state`, `prop_table`, `vrr`, `deadline_evasion_us`), `DEADLINE_EVASION_CONSTANT_US`, `MAXIMUM_REFRESH_INTERVAL_US`, property init table (`MODE_ID`, `ACTIVE`, LUT/CTM/VRR props), `meta_kms_crtc_determine_deadline()`.
- **Dependencies:** libdrm (`drmModeGetCrtc`, blobs, vblank wait), KMS impl types (`atomic` vs `simple` paths), color helpers (`meta_gamma_lut_*`, `meta_ctm_*`), update model (`meta_kms_update_*`), geometry/time helpers.
- **Integration role:** Central per-CRTC runtime truth used by device/update backends; provides conversion helpers for property writes and scheduling inputs for page-flip dispatch.
- **Risks:** Mixed atomic/simple feature support means partial state availability; deadline math is sensitive to monotonic timestamps/vblank freshness; one suspicious line in `meta_kms_crtc_predict_state_in_impl()` sets `degamma` from `color_update->gamma.state` (likely typo, potential incorrect degamma prediction).
- **Study notes:** Track lifecycle of `current_state` ownership (clear/copy rules), then trace deadline path (`set_presentation_time`/`set_vrr_presentation_time` -> `determine_deadline` -> `update_shortterm_max_dispatch_duration`).

## `sources/desktop/mutter/src/backends/native/meta-kms-crtc.h`
- **Purpose:** Public/internal interface for CRTC object and its state snapshot (`MetaKmsCrtcState`).
- **Important symbols/config:** `MetaKmsCrtcState` substructures for VRR, degamma, CTM, gamma; APIs for querying id/device/state and timing controls (`set_presentation_time`, `set_vrr_presentation_time`, deadline evasion helpers).
- **Dependencies:** GLib GObject types, DRM mode info, shared KMS/meta types (`MetaGammaLut`, `MetaCtm`, rectangles/transforms).
- **Integration role:** Contract consumed by impl-device backends and higher KMS scheduling/control code.
- **Risks:** State pointers (`MetaGammaLut*`, `MetaCtm*`) are nullable and ownership-sensitive; callers must not assume support fields imply non-null values.
- **Study notes:** Read alongside `meta-kms-crtc-private.h` and `.c` to understand which APIs are thread/impl-side only.

## `sources/desktop/mutter/src/backends/native/meta-kms-cursor-manager.c`
- **Purpose:** Manages per-CRTC hardware cursor state in KMS impl thread; injects cursor plane updates into KMS updates via an update filter.
- **Important symbols/config:** `MetaKmsCursorManagerImpl`, `CrtcStateImpl` (buffer pipeline: `pending/active/presenting`), `update_filter_cb`, `maybe_update_cursor_plane`, page-flip/result listener vtables, async task entrypoints (`update_sprite_in_impl`, `position_changed_in_impl`, `update_viewports_in_impl`).
- **Dependencies:** `MetaKmsImpl`, `MetaKmsUpdate` mutation APIs, `MetaThread` task/callback queueing, `MetaDrmBuffer`, geometry (`graphene`, monitor transform helpers).
- **Integration role:** Bridges input cursor position/sprite updates with KMS commit pipeline, minimizing commits and synchronizing cursor buffer lifetime to flip feedback.
- **Risks:** Concurrency/lifetime complexity (atomic refcount + cross-thread deferred unref); stale cursor visibility if query callback unset; correctness depends on `cursor_invalidated` gating and proper filter install/removal.
- **Study notes:** Follow one end-to-end path: `update_sprite` -> invalidate -> `update_filter_cb` -> plane assignment -> listeners -> buffer state swap.

## `sources/desktop/mutter/src/backends/native/meta-kms-cursor-manager.h`
- **Purpose:** Declares cursor manager API and CRTC layout descriptor used to map logical cursor space to per-CRTC coordinates.
- **Important symbols/config:** `MetaKmsCrtcLayout`, `MetaKmsCursorQueryInImpl`, APIs to set query callback, notify position changes, update sprite, and refresh CRTC layout list.
- **Dependencies:** GObject, Graphene, KMS/native type headers.
- **Integration role:** Entry surface for backend/input code to feed cursor state into KMS impl thread.
- **Risks:** Caller-provided callback/user_data lifetime must match async usage; missing/late layout updates can misplace cursor.
- **Study notes:** Pair with `.c` to understand which calls are fire-and-forget async (`meta_thread_post_impl_task`).

## `sources/desktop/mutter/src/backends/native/meta-kms-device-private.h`
- **Purpose:** Private device-side helpers for impl-thread operations and state synchronization.
- **Important symbols/config:** `meta_kms_device_get_impl_device`, `meta_kms_device_update_states_in_impl`, CRTC/connector lookup helpers, `meta_kms_device_set_needs_flush`.
- **Dependencies:** KMS core/update-private types.
- **Integration role:** Internal bridge used by CRTC/connector/impl code where public device API is insufficient.
- **Risks:** Functions are thread-context-sensitive (`_in_impl` contract must be respected).
- **Study notes:** Use as map of internal cross-module touchpoints before reading callers.

## `sources/desktop/mutter/src/backends/native/meta-kms-device.c`
- **Purpose:** Owns high-level `MetaKmsDevice` object: backend selection/creation, resource list mirrors, update submission, flush signaling, leasing, and teardown.
- **Important symbols/config:** `MetaKmsDevice` fields (`impl_device`, lists, caps, `needs_flush_crtcs`), signal `crtc-needs-flush`, `meta_create_kms_impl_device()` with env `MUTTER_DEBUG_FORCE_KMS_MODE` and flags (`FORCE_LEGACY`, `NO_MODE_SETTING`).
- **Dependencies:** `MetaKmsImplDevice` subclasses (atomic/simple/dummy), thread task runner (`meta_kms_run_impl_task_sync`, `meta_thread_post_impl_task`), connector/crtc/plane abstractions, DRM leasing paths.
- **Integration role:** Main facade exposed to upper layers for all per-GPU KMS operations; keeps main-thread object state coherent with impl-thread backend state.
- **Risks:** Split-thread mirror updates can drift if update-state paths are bypassed; flush hash-table synchronization is mutex-dependent; backend selection behavior changes with env/debug flags.
- **Study notes:** Trace construction path (`meta_kms_device_new` -> impl creation -> copied resources/caps), then update paths (`process_update_sync` vs async post).

## `sources/desktop/mutter/src/backends/native/meta-kms-device.h`
- **Purpose:** Public/test-visible API for KMS device management and update submission.
- **Important symbols/config:** getters for metadata/resources/caps, update APIs (`process_update_sync`, `post_update`, `await_flush`), leasing APIs, disable/creation helpers.
- **Dependencies:** KMS type headers and GLib object model.
- **Integration role:** Stable contract consumed by backend orchestration code and tests.
- **Risks:** Some APIs imply threading/ordering assumptions not explicit in header; misuse of sync vs async update paths can affect timing.
- **Study notes:** Cross-reference each API with `.c` implementation to identify blocking vs non-blocking semantics.

## `sources/desktop/mutter/src/backends/native/meta-kms-impl-device-atomic.c`
- **Purpose:** Atomic KMS backend implementation: translates `MetaKmsUpdate` into DRM atomic properties/blobs/commit flags and handles atomic page-flip callbacks/lifecycle.
- **Important symbols/config:** `MetaKmsImplDeviceAtomic`, property add helpers (`add_connector_property`, `add_crtc_property`, `add_plane_property`), update processors (`process_*`), commit flag builder, deny-list/hotspot capability checks, `DRM_CLIENT_CAP_*` setup.
- **Dependencies:** libdrm atomic APIs (`drmModeAtomic*`), page-flip data subsystem, connector/crtc/plane property tables, HDR/CTM/LUT conversion helpers.
- **Integration role:** Preferred modern modesetting path selected by `MetaKmsDevice`; provides color pipeline, VRR, damage clips, cursor hotspot, and async flip event integration.
- **Risks:** Error handling around property availability and blob lifetime is critical; incorrect commit flag composition can cause modeset stalls; driver-specific allow/deny/hotspot requirements can disable backend unexpectedly.
- **Study notes:** Follow one commit flow in order: disable plane/connector on modeset -> process entries -> commit -> page-flip listener registration -> blob cleanup.

## `sources/desktop/mutter/src/backends/native/meta-kms-impl-device-atomic.h`
- **Purpose:** Type declaration for atomic impl-device subclass.
- **Important symbols/config:** `META_TYPE_KMS_IMPL_DEVICE_ATOMIC`, `G_DECLARE_FINAL_TYPE`.
- **Dependencies:** Base `meta-kms-impl-device.h`.
- **Integration role:** Enables runtime backend instantiation/type checks in device creation logic.
- **Risks:** None in header itself.
- **Study notes:** Minimal; real behavior entirely in `.c` and base-class virtuals.

## `sources/desktop/mutter/src/backends/native/meta-kms-impl-device-dummy.c`
- **Purpose:** Headless/no-modesetting impl backend used when mode setting is disabled.
- **Important symbols/config:** no-op overrides for disable and pending page flips; simple open-device-file path; init logs backend mode.
- **Dependencies:** backend device pool/opening and base impl-device init.
- **Integration role:** Fallback backend (`KMS_MODE_HEADLESS`) to keep KMS stack operational without display programming.
- **Risks:** Intentionally limited behavior; callers must not expect modeset/page-flip semantics.
- **Study notes:** Useful baseline to understand required minimum virtual methods of `MetaKmsImplDevice`.

## `sources/desktop/mutter/src/backends/native/meta-kms-impl-device-dummy.h`
- **Purpose:** Type declaration for dummy impl-device subclass.
- **Important symbols/config:** `META_TYPE_KMS_IMPL_DEVICE_DUMMY`, final type declaration.
- **Dependencies:** Base impl-device header.
- **Integration role:** Enables backend selection and object creation for headless mode.
- **Risks:** None in header.
- **Study notes:** Pure declaration; behavior is in `.c`.

## `sources/desktop/mutter/src/backends/native/meta-kms-impl-device-simple.c`
- **Purpose:** Legacy/non-atomic KMS backend implementation using `drmModeSetCrtc`, `drmModePageFlip`, object properties, cursor ioctls, and retry/fallback logic.
- **Important symbols/config:** `MetaKmsImplDeviceSimple` state (`cached_mode_sets`, retry/fallback/postponed lists/sources), update processors, `perform_update_test`, page-flip retry scheduler (`-EBUSY`), modeset fallback on `-EINVAL`, fake cursor plane injection when needed.
- **Dependencies:** libdrm legacy APIs, update model, plane/connector/crtc property wrappers, thread source scheduling (`meta_thread_impl_add_source`), buffer metadata validation.
- **Integration role:** Compatibility backend for drivers/environments where atomic is unavailable/disabled; still supports connector properties, VRR toggle property, gamma updates, and cursor handling.
- **Risks:** More stateful and fragile than atomic path (cached modes must stay valid); retry/postponed callback ordering can be subtle; overlay planes explicitly unsupported in assignment.
- **Study notes:** Study three critical paths separately: mode set (`process_mode_set`), page flip dispatch/retry/fallback, and cursor plane assignment in legacy ioctls.

## `sources/desktop/mutter/src/backends/native/meta-kms-impl-device-simple.h`
- **Purpose:** Type declaration for simple (legacy) impl-device subclass.
- **Important symbols/config:** `META_TYPE_KMS_IMPL_DEVICE_SIMPLE`, final type declaration.
- **Dependencies:** Base impl-device header.
- **Integration role:** Used by device backend selection logic (`auto` fallback and forced legacy mode).
- **Risks:** None in header.
- **Study notes:** Pair with `.c` and backend selection code in `meta-kms-device.c` for end-to-end understanding.

