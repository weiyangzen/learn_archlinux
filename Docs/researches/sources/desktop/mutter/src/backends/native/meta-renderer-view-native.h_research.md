# Research: sources/desktop/mutter/src/backends/native/meta-renderer-view-native.h

Source group: `group-011635-5c2ac40af224`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/mutter/src/backends/native/meta-renderer-native.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/backends/native/meta-renderer-native.c)
- **Purpose:** Core native renderer implementation for Mutter on KMS/DRM, integrating Cogl winsys, EGL context/display setup, GBM/EGL-device/surfaceless modes, per-view framebuffer creation, and modeset orchestration.
- **Important symbols/config:** `MetaRendererNative` state (`primary_gpu_kms`, `gpu_datas`, mode-set queues, power-save flip queue); `MetaWinsysEgl` custom winsys wrapper; `MetaRendererNativeMode`; env toggles `MUTTER_DEBUG_USE_KMS_MODIFIERS`, `MUTTER_DEBUG_SEND_KMS_MODIFIERS`, `MUTTER_DEBUG_MULTI_GPU_FORCE_COPY_MODE`; compile-time `HAVE_EGL_DEVICE`.
- **Dependencies:** Heavy coupling to `MetaKms*`, `MetaRenderDevice*`, `MetaOnscreenNative`, `MetaCrtcKms`, Cogl EGL internals, EGL/GBM/DRM helpers, and color/monitor backend services.
- **Integration role:** Implements `MetaRendererClass` hooks (`create_cogl_renderer`, `create_view`, `rebuild_views`, `resume`) and Cogl winsys callbacks (connect/config/context/DMA-buf/modifier querying), then drives KMS mode updates and notifies KMS when modes are set.
- **Risks:** Complex lifecycle around detached/lingering onscreens and delayed GPU-data cleanup; synchronous modeset posting can surface runtime failures late; multi-GPU secondary EGL context setup has fragile extension/vendor assumptions; manual fd/export paths require strict error/close discipline.
- **Study notes:** Trace init path `meta_renderer_native_initable_init()` -> GPU data creation -> primary GPU choice -> modifier policy; then trace view rebuild + `meta_renderer_native_queue_modes_reset()` + `meta_renderer_native_post_mode_set_updates()` to understand presentation and mode transitions.

## [sources/desktop/mutter/src/backends/native/meta-renderer-native.h](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/backends/native/meta-renderer-native.h)
- **Purpose:** Public/native-facing declaration of the renderer-native type and its key control/query APIs.
- **Important symbols/config:** `MetaRendererNative`, `MetaRendererNativeMode` (`GBM`, `SURFACELESS`, optional `EGL_DEVICE`), frame lifecycle hooks (`prepare/before_redraw/finish_frame`), mode/modifier feature queries.
- **Dependencies:** Pulls in renderer base type, KMS/GPU native types, GBM/EGL-related types, and monitor manager native headers.
- **Integration role:** Contract consumed by other backend/native components for GPU selection, primary device access, modeset control, and GBM format selection.
- **Risks:** Exposes feature booleans whose semantics depend on runtime probing and env overrides; callers must not assume all modes support DMA-buf export.
- **Study notes:** Keep this header aligned with behavior in `.c`, especially around mode enum variants and modifier capability reporting.

## [sources/desktop/mutter/src/backends/native/meta-renderer-view-native.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/backends/native/meta-renderer-view-native.c)
- **Purpose:** Native renderer view subclass that customizes frame creation and scheduling behavior per stage view.
- **Important symbols/config:** `MetaRendererViewNative`; `update_frame_clock_deadline_evasion()` uses `meta_crtc_native_get_deadline_evasion()` to tune frame clock slack; overrides `new_frame` with `meta_frame_native_new()`.
- **Dependencies:** `MetaCrtcNative`, `MetaFrameNative`, `ClutterStageView`/`ClutterFrameClock`, and base `MetaRendererView`.
- **Integration role:** Connects CRTC timing characteristics to the frame clock so rendering deadlines adapt to output/backend constraints.
- **Risks:** Deadline evasion is refreshed on construct and schedule_update only; correctness depends on those call sites being sufficient when CRTC timing changes.
- **Study notes:** Pair with frame clock scheduling paths and CRTC timing policy to understand latency vs missed-frame tradeoffs.

## [sources/desktop/mutter/src/backends/native/meta-renderer-view-native.h](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/backends/native/meta-renderer-view-native.h)
- **Purpose:** Type declaration header for `MetaRendererViewNative`.
- **Important symbols/config:** `META_TYPE_RENDERER_VIEW_NATIVE`, final-type declaration derived from `MetaRendererView`.
- **Dependencies:** Only depends on `backends/meta-renderer-view.h`.
- **Integration role:** Minimal public type bridge used by renderer-native when instantiating per-output views.
- **Risks:** Very low; mostly ABI/type registration surface.
- **Study notes:** Functionality lives entirely in the `.c`; header is intentionally thin.

## [sources/desktop/mutter/src/backends/native/meta-seat-impl.c](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/backends/native/meta-seat-impl.c)
- **Purpose:** Native input core: owns input thread/context, initializes libinput, translates libinput events into Clutter events, maintains pointer/touch/tablet/key state, and handles keyboard/a11y/repeat/touch-mode policy.
- **Important symbols/config:** `MetaSeatImpl` runtime state; event pipeline (`dispatch_libinput` -> `process_events` -> `process_base_event`/`process_device_event`); repeat config (`repeat_delay`, `repeat_interval`); scroll conversion (`DISCRETE_SCROLL_STEP`, v120 accumulation); signals (`touch-mode`, a11y, bell, pointer-position-changed).
- **Dependencies:** libinput + udev + xkbcommon + Clutter; backend device access through `MetaDevicePool`; integrates with input settings, keyboard a11y, barriers, pointer constraints, keymap management.
- **Integration role:** Central bridge between kernel/input stack and Mutter’s event system, with asynchronous task handoff between main thread and dedicated input thread.
- **Risks:** High concurrency complexity (rwlock-protected state plus queued tasks); subtle seat-wide dedup logic for key/button presses/releases; mixed absolute/relative coordinate transforms across scaled/unscaled viewports; shutdown/release/reclaim ordering must remain correct to avoid stuck devices or leaked sources.
- **Study notes:** Start with lifecycle (`meta_seat_impl_setup/start/prepare_shutdown`), then audit key paths: key event update + xkb + repeat timer, pointer constraint flow, tablet tool mapping, and touch-mode transitions tied to device hotplug/switch events.

## [sources/desktop/mutter/src/backends/native/meta-seat-impl.h](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/src/backends/native/meta-seat-impl.h)
- **Purpose:** Internal API surface for `MetaSeatImpl` used by the native input-thread subsystem.
- **Important symbols/config:** Full `MetaSeatImpl` struct layout (threading fields, device/key state, repeat state, viewport/pointer constraint state), plus function contracts for event injection, keymap/repeat control, device release/reclaim, viewport and pointer operations.
- **Dependencies:** Requires inclusion via `meta-input-thread.h` (`META_INPUT_THREAD_H_INSIDE` guard), and depends on libinput, Clutter, xkb utils, barrier/pointer-constraint/keymap/input-settings native components.
- **Integration role:** Defines cross-module control points for driving input behavior from backend/native and higher-level seat/native logic.
- **Risks:** Large exposed struct increases coupling and makes field-level invariants important; callers must respect input-thread ownership model for mutating operations.
- **Study notes:** Use this header as the map of capabilities, then verify each API’s thread-affinity and locking assumptions in the `.c` implementation.

