# Research: sources/desktop/mutter/src/backends/native/meta-input-device-tool-native.h

Source group: `group-011631-2098bb56d706`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/src/backends/native/meta-drm-lease.c`
- **Purpose:** Implements DRM lease lifecycle and discovery (`MetaDrmLease`, `MetaDrmLeaseManager`) so selected connectors/CRTCs/planes can be leased to external clients (e.g., VR/non-desktop use).
- **Key symbols/config:** `find_resources_to_lease()`, `meta_drm_lease_manager_lease_connectors()`, `meta_drm_lease_revoke()`, `update_resources()`, `update_leases()`, manager signals (`device-added/removed`, `connector-added/removed`), lease signal (`revoked`).
- **Dependencies:** `MetaKms*` objects/devices/connectors/crtcs/planes, monitor state (`meta_monitor_is_for_lease`), backend shutdown and monitor-change signals, GLib object/signal/hash/list infra.
- **Integration role:** Tracks leaseable connectors, marks assigned CRTCs as leased, assigns/reclaims planes, emits topology events to higher layers, and reconciles compositor state with kernel lease changes (`lease-changed`).
- **Risks:** Resource matching is strict (single device, leaseable connector checks); missed signal ordering or stale connector state can cause revoke/add/remove churn; cursor plane absence is tolerated (warning only), which may affect lessee UX.
- **Study notes:** Read `set_connectors_as_leased/available()` and `on_lease_revoked()` together to understand state transitions and hash-table ownership semantics.

### `sources/desktop/mutter/src/backends/native/meta-drm-lease.h`
- **Purpose:** Public API for leasing manager and lease objects.
- **Key symbols/config:** pause/resume manager, lease query (`get_id`, `is_active`, `steal_fd`), revoke, lease creation, lease lookup by connector/id, device/connector enumeration.
- **Dependencies:** `MetaBackendNative`, `MetaKmsDevice`, `MetaKmsConnector`, GLib type system.
- **Integration role:** Boundary used by backend/Wayland lease protocol handling code.
- **Risks:** `meta_drm_lease_manager_get_connectors()` currently ignores `kms_device` parameter in implementation; consumers may assume filtered results.
- **Study notes:** Pair with `.c` for ownership expectations (returned lists/objects).

### `sources/desktop/mutter/src/backends/native/meta-egl-gbm.c`
- **Purpose:** Lazily creates and caches `EGLImageKHR` for GBM BOs to support dmabuf/EGL interop.
- **Key symbols/config:** `meta_egl_ensure_gbm_bo_egl_image()`, `create_gbm_bo_egl_image()`, `free_gbm_bo_egl_image()`, modifier workaround for linear/invalid modifiers.
- **Dependencies:** GBM (`gbm_bo_*`), EGL wrapper (`MetaEgl`), DRM modifiers (`drm_fourcc.h`), GLib error/reporting.
- **Integration role:** Shared BO import path for rendering/scanout interop in native backend.
- **Risks:** Multi-plane path reuses one fd for all planes (valid for exported BO fd model but worth validating per driver); modifier workaround may reduce optimal import behavior on some stacks.
- **Study notes:** Check callers expecting stable EGLImage per BO user_data lifetime.

### `sources/desktop/mutter/src/backends/native/meta-egl-gbm.h`
- **Purpose:** Declares GBM->EGL image helper API.
- **Key symbols/config:** `meta_egl_ensure_gbm_bo_egl_image()`.
- **Dependencies:** `gbm.h`, `MetaEgl`.
- **Integration role:** Thin contract for BO image caching utility.
- **Risks:** No explicit thread-safety contract in API.
- **Study notes:** Confirm usage is confined to rendering thread/context.

### `sources/desktop/mutter/src/backends/native/meta-frame-native.c`
- **Purpose:** Native backend frame container extending `ClutterFrame` with KMS/DRM-specific payload.
- **Key symbols/config:** buffer/scanout setters, KMS update ownership (`ensure`/`steal`), damage region, sync fd polling (`add_source`, `is_ready`).
- **Dependencies:** `MetaKmsUpdate`, `MetaDrmBuffer`, `CoglScanout`, `MtkRegion`, GLib poll/fd helpers.
- **Integration role:** Carries per-frame present state from render to KMS submission/presentation synchronization.
- **Risks:** Correct poll-source pairing is caller-sensitive; `g_return_if_fail` protects but logical misuse can still drop readiness handling.
- **Study notes:** Lifecycle hinge is `meta_frame_native_release()`: all resources must be released before frame recycle.

### `sources/desktop/mutter/src/backends/native/meta-frame-native.h`
- **Purpose:** API for frame-native state access/manipulation.
- **Key symbols/config:** KMS update, buffer/scanout, damage, sync fd helpers; some functions exported for tests.
- **Dependencies:** native backend types, Clutter.
- **Integration role:** Shared interface between renderer and KMS submission code.
- **Risks:** Call-order assumptions (set sync fd before add_source, remove_source before steal fd).
- **Study notes:** Use with `.c` to track ownership transfer semantics (`steal_*`).

### `sources/desktop/mutter/src/backends/native/meta-gpu-kms.c`
- **Purpose:** KMS-backed `MetaGpu` implementation managing CRTCs, outputs, and mode inventory.
- **Key symbols/config:** `update_modes()`, `update_outputs()`, `init_crtcs()`, `meta_gpu_kms_is_crtc_active()`, `meta_gpu_kms_get_mode_from_kms_mode()`.
- **Dependencies:** KMS device/connector/mode/crtc abstractions, monitor manager power-save state, output creation (`MetaOutputKms`).
- **Integration role:** Converts low-level KMS resources into Mutter GPU model consumed by monitor configuration and rendering logic.
- **Risks:** `meta_gpu_kms_get_mode_from_kms_mode()` asserts unreachable if mode missing; failures in output creation are logged and skipped, potentially causing transient monitor gaps.
- **Study notes:** Clone setup is O(n²) across outputs; acceptable for small connector counts but good to remember.

### `sources/desktop/mutter/src/backends/native/meta-gpu-kms.h`
- **Purpose:** Public interface of KMS GPU wrapper.
- **Key symbols/config:** constructor, output capability checks, CRTC activity, device flags, mode mapping helpers.
- **Dependencies:** `MetaGpu`, `MetaBackendNative`, KMS types.
- **Integration role:** Used by backend-native GPU orchestration and monitor management.
- **Risks:** API suggests stable IDs (`meta_gpu_kms_get_id`) though IDs are process-local incrementals.
- **Study notes:** Read with `.c` for semantics of “active CRTC” vs merely assigned.

### `sources/desktop/mutter/src/backends/native/meta-input-device-native.c`
- **Purpose:** Native `ClutterInputDevice` implementation backed by libinput, including tablet pad metadata and coordinate transforms.
- **Key symbols/config:** device properties (`device-matrix`, `output-aspect-ratio`), `update_pad_features()`, capability/type translation, coordinate remap (`translate_coordinates_in_impl`), mapping mode handling.
- **Dependencies:** libinput, udev properties, graphene matrices, Clutter device APIs, seat impl.
- **Integration role:** Core device object used by input thread/seat for dispatch, capability reporting, calibration, and per-device behavior.
- **Risks:** Aspect-ratio/matrix mapping math is sensitive; wrong settings can clamp/misplace absolute input; pad feature arrays rely on current libinput group topology at creation time.
- **Study notes:** Follow creation path `meta_input_device_native_new_in_impl()` to see how capability bits gate later settings logic.

### `sources/desktop/mutter/src/backends/native/meta-input-device-native.h`
- **Purpose:** Internal header defining `MetaInputDeviceNative` structure and input-thread-only APIs.
- **Key symbols/config:** include guard requiring `META_INPUT_THREAD_H_INSIDE`, mapping enum, struct fields (libinput pointer, matrix, pad data, value120 accumulators).
- **Dependencies:** private input/settings headers, seat-native, Clutter.
- **Integration role:** Shared ABI between input-thread components.
- **Risks:** Exposes mutable struct fields across internal modules; tight coupling.
- **Study notes:** `value120` accumulator hints where high-resolution scroll emulation is handled elsewhere.

### `sources/desktop/mutter/src/backends/native/meta-input-device-tool-native.c`
- **Purpose:** Native tablet tool implementation with pressure-curve translation and stylus button remapping.
- **Key symbols/config:** `meta_input_device_tool_native_new()`, `set_pressure_curve_in_impl()`, `translate_pressure_in_impl()`, button map hash table.
- **Dependencies:** libinput tablet tool APIs, `MetaBezier`, Clutter tool types.
- **Integration role:** Per-tool customization layer used by input settings and event processing.
- **Risks:** Pressure curve input validated in [0,1], but behavioral tuning depends on Bezier lookup shape; misconfiguration can distort pressure response.
- **Study notes:** Pressure translation is `pressure * factor`, not direct remap; useful when debugging stylus feel.

### `sources/desktop/mutter/src/backends/native/meta-input-device-tool-native.h`
- **Purpose:** Internal declarations for native input tool features.
- **Key symbols/config:** tool constructor, pressure translation, button code getters/setters, `N_PRESSURECURVE_POINTS`.
- **Dependencies:** libinput, graphene, `MetaBezier`, Clutter.
- **Integration role:** Contract between settings code and tool runtime.
- **Risks:** Input-thread include restriction must be respected to avoid layering violations.
- **Study notes:** `N_PRESSURECURVE_POINTS` defines Bezier lookup resolution.

### `sources/desktop/mutter/src/backends/native/meta-input-settings-native.c`
- **Purpose:** Applies user/input settings to libinput devices in native backend.
- **Key symbols/config:** many `set_*` virtual methods: send-events, matrix, accel, handedness, tap/drag, DWT, scroll/click/tap map, tablet mapping/area/aspect, stylus pressure/button map, middle-click emulation.
- **Dependencies:** `MetaInputSettings` base class, `MetaSeatImpl` task runner, libinput config APIs, device/tool native helpers.
- **Integration role:** Bridge from desktop settings/state to concrete per-device runtime configuration.
- **Risks:** Some setters assume non-null libinput device after minimal checks (most guarded, but consistency matters); async task path vs direct calls may produce ordering races if multiple settings change rapidly.
- **Study notes:** Distinguish settings that run in input thread (`meta_seat_impl_run_input_task`) from direct setters.

### `sources/desktop/mutter/src/backends/native/meta-input-settings-native.h`
- **Purpose:** Internal type declaration and constructor for native input settings object.
- **Key symbols/config:** `meta_input_settings_native_new_in_impl()`.
- **Dependencies:** private input settings base.
- **Integration role:** Instantiated by seat/input stack.
- **Risks:** Input-thread include guard enforces layering.
- **Study notes:** Minimal header; behavior is entirely in `.c`.

### `sources/desktop/mutter/src/backends/native/meta-input-thread.h`
- **Purpose:** Aggregator header defining `META_INPUT_THREAD_H_INSIDE` and including input-thread-internal modules.
- **Key symbols/config:** include-order gate for native input/private headers.
- **Dependencies:** device/tool/settings/keymap/seat impl headers.
- **Integration role:** Central internal include point for native input-thread code.
- **Risks:** Any direct include bypass may break intended visibility boundaries.
- **Study notes:** Useful map of input-thread subsystem components.

### `sources/desktop/mutter/src/backends/native/meta-keyboard-a11y-private.h`
- **Purpose:** Private constructor declaration for keyboard accessibility helper.
- **Key symbols/config:** `meta_keyboard_a11y_new(MetaSeatImpl*)`.
- **Dependencies:** public keyboard-a11y API + input-thread internals.
- **Integration role:** internal wiring point from seat/input implementation.
- **Risks:** None beyond standard private-header coupling.
- **Study notes:** Pairs with feature-heavy `.c`.

### `sources/desktop/mutter/src/backends/native/meta-keyboard-a11y.c`
- **Purpose:** Implements keyboard accessibility features: slow keys, bounce keys, sticky keys, mouse keys, and enable/toggle gestures.
- **Key symbols/config:** `meta_keyboard_a11y_process_event_in_impl()`, `apply_settings_in_impl()`, timers via `timeout_source_new()`, sticky modifier mask rewriting, keypad-driven virtual pointer/button emulation.
- **Dependencies:** `MetaSeatImpl` notifications/state locks/xkb state, Clutter events + virtual device APIs, input settings (`MetaKbdA11ySettings`).
- **Integration role:** Event filter/rewriter in input pipeline; can swallow events, delay events, or synthesize rewritten events.
- **Risks:** Timer-heavy logic and stateful masks are subtle; incorrect ordering can cause stuck modifiers/buttons or dropped key events; there is a typo in comment (“Secdule”) but functional risk is low.
- **Study notes:** Study flow by feature order in `process_event_in_impl()`; precedence matters (mousekeys/swallowing before sticky rewrite, etc.).

### `sources/desktop/mutter/src/backends/native/meta-keyboard-a11y.h`
- **Purpose:** Public-facing API for keyboard accessibility engine object.
- **Key symbols/config:** apply settings, toggle-key bell notify, event processing interface with optional rewritten event output.
- **Dependencies:** `MetaKbdA11ySettings`, Clutter events.
- **Integration role:** Called by seat/input event dispatcher and settings updater.
- **Risks:** Caller must honor contract for `out_event` ownership/handling when TRUE.
- **Study notes:** Combine with `.c` to verify when return value means “swallowed” vs “rewritten”.

### `sources/desktop/mutter/src/backends/native/meta-keymap-native-private.h`
- **Purpose:** Internal keymap update API used inside input thread.
- **Key symbols/config:** set keymap/state + layout names, get current xkb keymap, incremental state updates.
- **Dependencies:** `MetaKeymapNative`, `MetaSeatImpl`, xkb keymap/state types.
- **Integration role:** Internal bridge between xkb processing in input thread and main-thread keymap object updates.
- **Risks:** Cross-thread coordination required; misuse can desync modifiers/layout UI state.
- **Study notes:** Read with `meta_keymap_native_set_keymap_in_impl()` and queued idle updates.

### `sources/desktop/mutter/src/backends/native/meta-keymap-native.c`
- **Purpose:** `ClutterKeymap` implementation backed by xkb, with thread-safe propagation of keymap and modifier state to main thread.
- **Key symbols/config:** `calculate_modifier_state()`, `meta_keymap_native_set_keymap_in_impl()`, `meta_keymap_native_update_in_impl()`, `KEYMAP_CHANGED` signal.
- **Dependencies:** xkbcommon, `MetaSeatImpl` idle queue to main thread, Clutter keymap APIs, keymap utils.
- **Integration role:** Keeps UI-facing keymap names and lock/modifier state synchronized with backend input state.
- **Risks:** Default static keymap (`us`, `pc105`) is bootstrap only; runtime updates must arrive correctly. State-change signals depend on queued idles, so ordering with other input notifications matters.
- **Study notes:** Good example of minimal cross-thread data packaging (`UpdateKeymapData` structs).

### `sources/desktop/mutter/src/backends/native/meta-keymap-native.h`
- **Purpose:** Public type declaration for native keymap object.
- **Key symbols/config:** `META_TYPE_KEYMAP_NATIVE` + final type declaration.
- **Dependencies:** Clutter keymap and xkb utility headers.
- **Integration role:** Type visibility for components needing a concrete native keymap object.
- **Risks:** Minimal surface; operational behavior in private/public impl APIs.
- **Study notes:** Most practical APIs are in private header.

### `sources/desktop/mutter/src/backends/native/meta-kms-connector-private.h`
- **Purpose:** Internal connector property enums and low-level state/update helpers.
- **Key symbols/config:** large enums for DRM connector props and enum values (DPMS, underscan, privacy screen, scaling, orientation, colorspace, broadcast RGB), plus update/predict/create helper prototypes and HDR conversion helpers.
- **Dependencies:** DRM modeset APIs, KMS update machinery, output metadata types.
- **Integration role:** Defines connector property mapping contract used by connector implementation and update pipeline.
- **Risks:** Enum mapping must match kernel property names/semantics; drift across kernels/drivers can break property handling.
- **Study notes:** Keep this and `init_properties()` in `.c` aligned when adding new DRM properties.

### `sources/desktop/mutter/src/backends/native/meta-kms-connector.c`
- **Purpose:** Full KMS connector object implementation: discovery, property table mapping, state read/compare, hotplug stabilization, predictive state updates.
- **Key symbols/config:** `meta_kms_connector_read_state()`, `meta_kms_connector_state_changes()`, `ensure_connection_change_timeout()` (3s disconnect debounce), HDR encode/decode helpers, colorspace/rgb-range mapping.
- **Dependencies:** libdrm connector/encoder/blob APIs, `MetaKmsImplDevice`, KMS update-private APIs, output/HDR metadata structures, logging topics.
- **Integration role:** Central connector state source for monitor management, modes, privacy screen state, HDR/colorspace capability, VRR flags, and lease eligibility (`non_desktop`).
- **Risks:** Many full-resource-change triggers; noisy or unstable connector properties can cause frequent full reconfiguration. Debounce logic for disconnects is nuanced and can mask brief transients by design.
- **Study notes:** Trace lifecycle: `meta_kms_connector_new()` -> property init -> read state -> later `update_state_in_impl()`/`predict_state_in_impl()` for runtime updates.

### `sources/desktop/mutter/src/backends/native/meta-kms-connector.h`
- **Purpose:** Public connector API and exported `MetaKmsConnectorState` structure.
- **Key symbols/config:** state fields for topology, modes, physical dimensions, EDID/tile, color/HDR/rgb/max_bpc/VRR, getters for id/name/type/state and capabilities.
- **Dependencies:** output and KMS type declarations.
- **Integration role:** Read interface for higher-level backend code that derives monitor/output behavior.
- **Risks:** Exposes complex mutable state pointer from connector; consumers must treat as read-only snapshot.
- **Study notes:** `MetaKmsConnectorState` is the schema to understand what monitor pipeline can reason about.

### `sources/desktop/mutter/src/backends/native/meta-kms-crtc-private.h`
- **Purpose:** Internal CRTC property enum and control/update API definitions.
- **Key symbols/config:** CRTC props (`MODE_ID`, `ACTIVE`, LUT/CTM, `VRR_ENABLED`), state update/predict, property-id/value conversion, deadline determination, lease flag setter.
- **Dependencies:** DRM CRTC, KMS update-private machinery.
- **Integration role:** Internal contract used by CRTC implementation and components such as DRM lease manager (`meta_kms_crtc_set_is_leased`).
- **Risks:** Deadline and leasing controls are timing/ownership critical; misuse affects presentation timing and resource arbitration.
- **Study notes:** Follow into CRTC implementation file for how deadlines and VRR are computed/applied.

