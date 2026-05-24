# Research: sources/desktop/mutter/src/backends/native/meta-monitor-manager-native.c

Source group: `group-011633-608ca3d559aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/src/backends/native/meta-kms-impl-device.c`
- **Purpose:** Core per-DRM-device KMS implementation object; owns device FD lifecycle, resource discovery (CRTC/connector/plane), update submission, page-flip/deadline scheduling, and lease operations.
- **Important symbols/configuration:** `MetaKmsImplDevicePrivate`, `CrtcFrame`, `MetaDeadlineTimerState`, `meta_kms_impl_device_handle_update()`, `meta_kms_impl_device_process_update()`, `meta_kms_impl_device_update_states()`, `meta_kms_impl_device_update_prop_table()`, FD hold/unhold (`fd_hold_count`), update inhibition (`MetaKmsInhibitSubset`), driver deny-list for deadline timer (`"vc4"`).
- **Dependencies:** Heavy libdrm (`drmMode*`, `drmSyncobj*`, lease APIs), GLib/GObject, `MetaThreadImpl` fd sources, and sibling KMS objects (`MetaKmsCrtc`, `MetaKmsConnector`, `MetaKmsPlane`, `MetaKmsUpdate`, `MetaKmsFeedback`).
- **Integration role:** Main bridge between high-level `MetaKmsUpdate` and low-level DRM commit/event loop; feeds `resources-changed` signaling and page-flip feedback back into `MetaKms`.
- **Risks:** Concurrency/state-machine complexity (pending/submitted/deadline/flush states), FD lifetime correctness, timer arming/disarming edge cases, and inhibited-update replay behavior. Notable code smell: warning path in `init_crtcs()` logs `error->message` even when `drmModeGetCrtc()` failed before `error` was set.
- **Study notes:** Trace end-to-end path `meta_kms_impl_device_handle_update()` → `do_handle_update()` → `meta_kms_impl_device_update_ready()` → `do_process()`; verify how subclasses implement `process_update`/event callbacks and how atomic vs legacy backends diverge.

## `sources/desktop/mutter/src/backends/native/meta-kms-impl-device.h`
- **Purpose:** Public/private API contract for `MetaKmsImplDevice` and class vfuncs.
- **Important symbols/configuration:** `MetaKmsDeviceCaps`, `MetaKmsProp`/`MetaKmsEnum` abstraction for DRM properties, vfuncs (`open_device_file`, `setup_drm_event_context`, `process_update`, `disable`, page-flip handlers), and exported control APIs (lease, update handling, mode setting, shutdown).
- **Dependencies:** `xf86drm`, `xf86drmMode`, KMS type graph (`MetaKmsDevice`, `MetaKmsUpdate`, `MetaKmsPageFlipData`).
- **Integration role:** Defines extension points used by concrete impl-device subclasses (e.g., atomic/simple).
- **Risks:** Property-table contract is strict; mismatched `MetaKmsProp.type` vs DRM property flags causes silent capability loss.
- **Study notes:** Map each vfunc to concrete subclass implementations to understand runtime behavior differences.

## `sources/desktop/mutter/src/backends/native/meta-kms-impl.c`
- **Purpose:** `MetaKmsImpl` thread-side coordinator for all impl devices plus update-filter pipeline.
- **Important symbols/configuration:** `impl_devices` list, `update_filters` (`MetaKmsUpdateFilter`), lifecycle hooks (`setup`, `notify_probed`, `prepare_shutdown`, `resume`).
- **Dependencies:** `MetaThreadImpl`, `MetaKmsImplDevice`, update internals.
- **Integration role:** Fan-out control plane across devices and shared pre-processing point (`meta_kms_impl_filter_update()`).
- **Risks:** Filter ordering is implicit append order; filter functions can mutate/drop updates and affect downstream assumptions.
- **Study notes:** Identify who installs filters and in what order; this determines final update shape before DRM submission.

## `sources/desktop/mutter/src/backends/native/meta-kms-impl.h`
- **Purpose:** Interface for `MetaKmsImpl` object and update-filter API.
- **Important symbols/configuration:** `MetaKmsUpdateFilterFunc`, add/remove filter functions, device registration APIs.
- **Dependencies:** `MetaThreadImpl`, `MetaKmsImplDevice`, KMS core types.
- **Integration role:** Shared header for KMS thread orchestration modules.
- **Risks:** Filter callback signature exposes mutable `MetaKmsUpdate*`; misuse can create ownership/lifetime bugs.
- **Study notes:** Review call sites of `meta_kms_impl_add_update_filter()` to understand policy layers.

## `sources/desktop/mutter/src/backends/native/meta-kms-mode-private.h`
- **Purpose:** Private constructors/helpers for `MetaKmsMode`.
- **Important symbols/configuration:** `meta_kms_mode_create_blob_id()`, `meta_kms_mode_new()`, clone/free.
- **Dependencies:** DRM mode structs and impl-device FD access.
- **Integration role:** Internal mode object creation and conversion to DRM property blobs for commits.
- **Risks:** Blob creation depends on valid device FD hold semantics.
- **Study notes:** Correlate blob ID lifecycle with commit paths to ensure blobs are cleaned by DRM side correctly.

## `sources/desktop/mutter/src/backends/native/meta-kms-mode.c`
- **Purpose:** Lightweight wrapper around `drmModeModeInfo` plus comparison/hash/blob utilities.
- **Important symbols/configuration:** `meta_kms_mode_equal()`, `meta_drm_mode_equal()`, `meta_kms_mode_hash()`, fallback flags storage.
- **Dependencies:** `meta_kms_impl_device_get_fd()` and `drmModeCreatePropertyBlob`.
- **Integration role:** Shared mode identity and serialization primitive across connector/modeset code.
- **Risks:** Error reporting maps negative `ret` via `g_io_error_from_errno(-ret)`; assumes libdrm return convention.
- **Study notes:** Verify equality/hash expectations in collections (name omitted from hash by design).

## `sources/desktop/mutter/src/backends/native/meta-kms-mode.h`
- **Purpose:** Public mode API and flags.
- **Important symbols/configuration:** `MetaKmsModeFlag` (`FALLBACK_LANDSCAPE`, `FALLBACK_PORTRAIT`), geometry getters, equality/hash.
- **Dependencies:** DRM mode headers and KMS type declarations.
- **Integration role:** API consumed by monitor config and KMS update construction.
- **Risks:** Flag semantics are policy-level; misuse can blend real and fallback modes.
- **Study notes:** Track where fallback flags are filtered/prioritized in mode selection.

## `sources/desktop/mutter/src/backends/native/meta-kms-page-flip-private.h`
- **Purpose:** Private API for page-flip event fanout object.
- **Important symbols/configuration:** listener registration, timing setters, flipped/fallback/discard dispatch, symbolic flip mode.
- **Dependencies:** `MetaKmsImplDevice`, `MetaKmsCrtc`, listener vtable from update API.
- **Integration role:** Decouples DRM event receipt from multi-listener callback delivery contexts.
- **Risks:** Listener lifetime and cross-context callback ordering can be subtle.
- **Study notes:** Follow ownership: creation in commit path, consumption in callback path, final unref timing.

## `sources/desktop/mutter/src/backends/native/meta-kms-page-flip.c`
- **Purpose:** Implements page-flip data object, closure queueing, and asynchronous callback dispatch.
- **Important symbols/configuration:** `MetaKmsPageFlipData`, `MetaKmsPageFlipClosure`, `meta_kms_queue_callback()` use for per-main-context delivery, `is_symbolic` behavior.
- **Dependencies:** KMS callback queue infra, update listener vtables, GLib refcount/list handling.
- **Integration role:** Converts impl-thread page-flip outcomes into user/main-context callbacks.
- **Risks:** Any missed unref/closure free can leak; wrong callback selected (`ready` vs `flipped`) changes frame pacing behavior.
- **Study notes:** Compare normal, symbolic, mode-set-fallback, and discard flows for consistency guarantees.

## `sources/desktop/mutter/src/backends/native/meta-kms-plane-private.h`
- **Purpose:** Internal plane property indices and constructors/accessors.
- **Important symbols/configuration:** `MetaKmsPlaneProp` enum (IDs for rotation, format blob, in-fence, hotspot, YCbCr props), rotation bit enums.
- **Dependencies:** DRM plane objects/properties and shared prop abstraction.
- **Integration role:** Stable indexing contract used by `meta-kms-plane.c` and commit code.
- **Risks:** Enum/index mismatch can corrupt property lookups.
- **Study notes:** Ensure prop enum values align with table initialization in `meta-kms-plane.c`.

## `sources/desktop/mutter/src/backends/native/meta-kms-plane.c`
- **Purpose:** Plane object implementation: capability discovery, property decoding, format/modifier tables, transform/color support checks.
- **Important symbols/configuration:** `MetaKmsPlanePropTable`, `update_formats()`, `update_cursor_size_hints()`, `update_rotations()`, `meta_kms_plane_is_transform_handled()`, fake plane fallback.
- **Dependencies:** libdrm plane/property blobs, format helpers, impl-device property-table updater.
- **Integration role:** Supplies per-plane constraints used during update composition and atomic property mapping.
- **Risks:** Complex DRM blob parsing; potential logic defect in `meta_kms_plane_update_set_color_range()` indexing (uses color-range enum constant where prop index is expected), and transform policy intentionally rejects 90/270 paths even if advertised.
- **Study notes:** Validate YCbCr property handling and check downstream code expecting rejected rotations/modifiers behavior.

## `sources/desktop/mutter/src/backends/native/meta-kms-plane.h`
- **Purpose:** Public plane capability/query/manipulation API.
- **Important symbols/configuration:** plane types, YCbCr enums, cursor size hints, format/modifier query functions, assignment helpers for rotation/color.
- **Dependencies:** KMS core types and monitor transform types.
- **Integration role:** Used by update-building code and compositor policy logic.
- **Risks:** API exposes raw `GArray*`/hash-derived data; caller ownership expectations must be respected.
- **Study notes:** Review who consumes modifier arrays and whether they treat `NULL` as “no modifier restriction”.

## `sources/desktop/mutter/src/backends/native/meta-kms-private.h`
- **Purpose:** Internal KMS thread/task/callback utilities and assertions.
- **Important symbols/configuration:** `meta_kms_queue_callback()`, `meta_kms_run_impl_task_sync()`, `meta_kms_emit_resources_changed()`, impl-thread assertion macros.
- **Dependencies:** `MetaThread`, KMS types, GUdev include for surrounding subsystem.
- **Integration role:** Central glue for crossing between frontend/main and impl thread.
- **Risks:** Misuse of sync task APIs can deadlock if called from wrong thread context.
- **Study notes:** Audit call sites of `meta_assert_in_kms_impl()` for thread-safety assumptions.

## `sources/desktop/mutter/src/backends/native/meta-kms-types-private.h`
- **Purpose:** Private forward declaration header.
- **Important symbols/configuration:** `typedef struct _MetaKmsResultListener MetaKmsResultListener;`
- **Dependencies:** None beyond internal include graph.
- **Integration role:** Breaks include cycles between update internals and KMS core.
- **Risks:** Minimal; purely structural.
- **Study notes:** None beyond include hygiene.

## `sources/desktop/mutter/src/backends/native/meta-kms-types.h`
- **Purpose:** Core forward declarations and enums for KMS subsystem.
- **Important symbols/configuration:** device/update/resource flags, `MetaKmsResourceChanges`, `MetaKmsInhibitSubset`, fixed16 type.
- **Dependencies:** stdint only.
- **Integration role:** Common ABI-like type vocabulary across native backend.
- **Risks:** `META_KMS_RESOURCE_CHANGE_FULL = -1` intentionally bitmask-all; callers must treat as signed/bitmask carefully.
- **Study notes:** Check serialization/DBus boundaries for enum width/sign assumptions.

## `sources/desktop/mutter/src/backends/native/meta-kms-update-private.h`
- **Purpose:** Internal data structures for updates, feedback, listeners, and assignment payloads.
- **Important symbols/configuration:** structs for `MetaKmsFeedback`, `MetaKmsPlaneAssignment`, `MetaKmsModeSet`, connector/crtc/color updates, result listener internals, realize/seal/accessor helpers.
- **Dependencies:** output color/HDR types, plane private enums, connector/crtc/monitor types.
- **Integration role:** Defines mutable “transaction” model consumed by impl-device processing paths.
- **Risks:** High ownership complexity across lists and refcounted listeners; wrong merge/free behavior can leak or double-free.
- **Study notes:** Map each struct field to where it is consumed in atomic/simple commit code.

## `sources/desktop/mutter/src/backends/native/meta-kms-update.c`
- **Purpose:** Full update/feedback object lifecycle, mutation APIs, merge logic, and listener/FD management.
- **Important symbols/configuration:** `meta_kms_update_assign_plane()`, mode-set/connector/crtc/color setters, merge routines (`meta_kms_update_merge_from()`), `meta_kms_update_realize()` holding impl FD, target presentation time and sync-fd support.
- **Dependencies:** connector/crtc/plane APIs, impl-device for FD holds, region/geometry helpers, callback queue infra.
- **Integration role:** Primary transaction builder used by monitor/device code before handing to impl-device commit paths.
- **Risks:** Merge semantics are precedence-sensitive and nontrivial; dropped assignments and listener concatenation can change behavior subtly. Potential maintenance risk in connector merge path where some fields are selectively copied.
- **Study notes:** Validate merge precedence expectations for repeated updates on same CRTC/connector/plane under high-frequency frame scheduling.

## `sources/desktop/mutter/src/backends/native/meta-kms-update.h`
- **Purpose:** Public API for constructing/inspecting KMS updates and feedback.
- **Important symbols/configuration:** feedback/result types, plane assignment flags (`ALLOW_FAIL`, `FB_UNCHANGED`, `DISABLE_IMPLICIT_SYNC`), page-flip/result listener vtables, fixed16 conversion helpers.
- **Dependencies:** DRM mode headers, output and buffer types, MTK geometry.
- **Integration role:** External interface used by backend and monitor configuration code to request KMS state changes.
- **Risks:** API allows complex partial updates; incorrect caller combinations can create non-latchable or rejected updates.
- **Study notes:** Pair this with impl-device error paths to understand which bad combinations fail early vs late.

## `sources/desktop/mutter/src/backends/native/meta-kms-utils.c`
- **Purpose:** Small numeric helpers for DRM mode timing calculations.
- **Important symbols/configuration:** refresh-rate formula and vblank duration computation (with DBLSCAN and round-up behavior).
- **Dependencies:** DRM mode struct fields only.
- **Integration role:** Timing primitives used by deadline/vblank scheduling logic elsewhere.
- **Risks:** Assumes sane mode totals/clock; returns 0 on invalid totals, which callers must treat carefully.
- **Study notes:** Confirm consumers handle `0` duration/refresh safely.

## `sources/desktop/mutter/src/backends/native/meta-kms-utils.h`
- **Purpose:** Declarations for KMS timing helpers.
- **Important symbols/configuration:** `meta_calculate_drm_mode_refresh_rate()`, `meta_calculate_drm_mode_vblank_duration_us()`.
- **Dependencies:** DRM mode header and export macro.
- **Integration role:** Shared utility header.
- **Risks:** Minimal.
- **Study notes:** None beyond call-site validation.

## `sources/desktop/mutter/src/backends/native/meta-kms.c`
- **Purpose:** Top-level KMS thread object: device list, hotplug/lease handling, resource update orchestration, callback scheduling, shutdown/resume flows.
- **Important symbols/configuration:** signals (`resources-changed`, `device-added`, `lease-changed`), `meta_kms_update_states_in_impl()`, env overrides (`MUTTER_DEBUG_KMS_THREAD_TYPE`, `MUTTER_DEBUG_KMS_SCHEDULING_PRIORITY`), kernel-thread inhibit counter.
- **Dependencies:** `MetaThread`, `MetaKmsImpl`, udev events, backend-native integration, cursor manager.
- **Integration role:** Entry point connecting system events and compositor backend to per-device impl logic.
- **Risks:** Event-driven state churn; filtering by hotplug event tuple (`crtc:connector:path`) can miss/over-include if parsing assumptions break. Thread-type/scheduling runtime overrides can affect latency behavior.
- **Study notes:** Trace startup probe flow (`setup` inhibit realtime → `notify_probed` uninhibit) and how monitor manager reacts to `resources-changed`.

## `sources/desktop/mutter/src/backends/native/meta-kms.h`
- **Purpose:** Public-facing KMS object API and error domain.
- **Important symbols/configuration:** `MetaKmsFlags`, error codes (`EMPTY_UPDATE`, `DISCARDED`, etc.), lifecycle and device creation functions.
- **Dependencies:** backend and thread base classes plus KMS types.
- **Integration role:** Surface API used by backend-native and monitor manager layers.
- **Risks:** Error code granularity is limited; callers may need deeper feedback object for diagnosis.
- **Study notes:** Align `meta_kms_error_quark` usage with feedback-based error paths in update pipeline.

## `sources/desktop/mutter/src/backends/native/meta-monitor-manager-native.c`
- **Purpose:** Native monitor manager implementation on top of DRM/KMS; applies monitor configs, reacts to KMS resource changes/hotplug, manages virtual monitor lifecycle.
- **Important symbols/configuration:** `on_kms_resources_changed()`, `apply_crtc_assignments()`, `meta_monitor_manager_native_apply_monitors_config()`, gamma cache (`crtc_gamma_cache`), `needs-outputs` init property.
- **Dependencies:** backend GPU/KMS objects, monitor config manager, renderer-native, virtual monitor subsystem, KMS resource-change signals.
- **Integration role:** Consumer of KMS events/state; translates KMS-level updates into monitor topology and logical monitor state.
- **Risks:** Reconfiguration ordering and rebuild idles can race with rapid hotplug/virtual mode changes; privacy-screen state machine relies on change classification bits.
- **Study notes:** Follow resources-changed bitmask handling (`CRTC_COLOR_PIPELINE`, `PRIVACY_SCREEN`, `FULL`) to see when full reload vs lightweight signal emission occurs.

