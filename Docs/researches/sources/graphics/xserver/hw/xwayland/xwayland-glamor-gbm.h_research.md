# Research: sources/graphics/xserver/hw/xwayland/xwayland-glamor-gbm.h

Source group: `group-022488-cb438aa1ade9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/xserver/hw/xwayland/.gitignore`
- **Purpose:** Ignores Xwayland binary and generated Wayland protocol C/header artifacts.
- **Important symbols/config:** Entries match outputs of `wayland-scanner` (`*-client-protocol.h`, `*-protocol.c`) plus `Xwayland`.
- **Dependencies:** Tied to `meson.build` protocol generation list and local `drm.xml`.
- **Integration role:** Keeps repo clean when building in-tree; prevents churn from generated files.
- **Risks:** If protocol generation outputs are renamed/expanded without updating ignore list, build artifacts may pollute diffs.
- **Study notes:** Compare this list directly with `proto_xml` and custom `drm.xml` generation in Meson.

## FILE: `sources/graphics/xserver/hw/xwayland/drm.xml`
- **Purpose:** Defines legacy Wayland `wl_drm` protocol (`version=2`) used for DRM auth and buffer creation.
- **Important symbols/config:** `wl_drm` interface, `authenticate`, `create_buffer`, `create_planar_buffer`, `create_prime_buffer` (since v2), `capabilities` event, large DRM format enum.
- **Dependencies:** Consumed by `wayland-scanner` to generate `drm-client-protocol.h` and `drm-protocol.c`.
- **Integration role:** Used by Xwayland glamor paths as fallback/compat path when linux-dmabuf path is unavailable/incomplete.
- **Risks:** Protocol is legacy; auth and buffer import behavior differs from modern dmabuf feedback flow.
- **Study notes:** Track how `WL_DRM_FORMAT_*` values from generated header are mapped from X depths in dmabuf/glamor code.

## FILE: `sources/graphics/xserver/hw/xwayland/meson.build`
- **Purpose:** Build recipe for Xwayland target, including source list, Wayland protocol codegen, optional features, install metadata.
- **Important symbols/config:** `srcs`, `scanner_argument` (`private-code` vs `code` by scanner version), `proto_xml` list, `build_xwayland_glamor`, `build_ei`, `build_xv`, pkgconfig `xwayland_vars`.
- **Dependencies:** `wayland-scanner`, `wayland-protocols`, optional `gbm`, `libdrm`, `libdecor`, EI/portal deps, xserver internal libs.
- **Integration role:** Central feature gate controlling whether glamor, dmabuf, drm lease, xv, and generated protocol files are compiled.
- **Risks:** Protocol path/version assumptions (`stable/unstable/staging`) and feature flag combinations can break builds on older distros/toolchains.
- **Study notes:** This file is the quickest map of runtime capability surface exposed in pkg-config variables (`have_*` flags).

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-cursor.c`
- **Purpose:** Implements X cursor realization/update pipeline for Wayland pointer and tablet tool cursors.
- **Important symbols/config:** `DELAYED_X_CURSOR_TIMEOUT=5ms`, `xwl_seat_set_cursor`, `xwl_tablet_tool_set_cursor`, frame callback throttling (`needs_update`), delayed visibility timer logic.
- **Dependencies:** Xorg pointer stack (`miPointer*`, `cursorstr`), xwayland shm/pixmap helpers, Wayland pointer/tablet protocols.
- **Integration role:** Bridges X cursor state to Wayland `wl_surface`+`wl_buffer`; handles per-seat and per-tablet cursor surfaces.
- **Risks:** Timing-sensitive logic (frame callback + delayed show/hide) may cause perceived cursor lag/flicker edge cases; hotspot scaling uses integer division by global scale.
- **Study notes:** Follow lifecycle: set cursor -> create shm pixmap -> attach -> commit -> compositor release callback destroys pixmap ref.

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-cursor.h`
- **Purpose:** Public API for cursor module.
- **Important symbols/config:** Decls for frame callback clearing, seat/tablet cursor setters, release, and screen init.
- **Dependencies:** `xwayland-types.h`, `xwayland-input.h`.
- **Integration role:** Used by seat/input/screen code to hook cursor behavior into device lifecycle.
- **Risks:** Interface is small; mismatch between caller assumptions and delayed-update semantics in `.c` is the main behavioral risk.
- **Study notes:** Keep this paired with `xwayland-input` structures (`xwl_cursor`, `xwl_seat`, `xwl_tablet_tool`).

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-cvt.c`
- **Purpose:** Generates XRandR `RRMode` objects via `libxcvt` timings.
- **Important symbols/config:** `xwayland_cvt()`, helper `xwayland_modeinfo_from_cvt()`, explicit width/height override after `libxcvt` rounding.
- **Dependencies:** `libxcvt`, RandR internals (`xRRModeInfo`, `RRModeGet`).
- **Integration role:** Supplies modelines for mode-setting/emulation features in Xwayland outputs.
- **Risks:** Intentionally modifies CVT result dimensions while keeping timings; correctness depends on consumers tolerating increased blanking semantics.
- **Study notes:** The width/height fix addresses client-visible dimension mismatch when width not divisible by 8.

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-cvt.h`
- **Purpose:** Declares CVT helper exported to other Xwayland modules.
- **Important symbols/config:** `RRModePtr xwayland_cvt(int HDisplay, int VDisplay, float VRefresh, Bool Reduced, Bool Interlaced);`
- **Dependencies:** `dix.h`, `randrstr.h`.
- **Integration role:** Lightweight API boundary around mode generation logic.
- **Risks:** Mostly API signature stability (parameter semantics must match callers).
- **Study notes:** No state here; behavior is entirely in `.c`.

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-dmabuf.c`
- **Purpose:** Manages linux-dmabuf formats/modifiers and v4 feedback (global + per-window), exposing capabilities to glamor/DRI3 paths.
- **Important symbols/config:** `xwl_dmabuf_feedback` lifecycle, `xwl_glamor_get_formats/modifiers`, `xwl_glamor_is_modifier_supported`, `wl_drm_format_for_depth`, v3 vs v4 protocol branch logic, tranche merge logic.
- **Dependencies:** Wayland dmabuf protocols, libdrm device identity helpers, xwayland window/buffer/glamor modules.
- **Integration role:** Decides which format+modifier combinations are legal for buffer allocation/import and whether window scanout is possible.
- **Risks:** Complex state machine around feedback re-send (`feedback_done`, `unprocessed_feedback_pending`) and tranche merging; bugs here can force suboptimal copies or invalid buffer params.
- **Study notes:** `format` event handler is intentionally empty; modifier-based data is the meaningful source for modern flows.

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-dmabuf.h`
- **Purpose:** Shared dmabuf data model and API surface.
- **Important symbols/config:** `xwl_format`, `xwl_device_formats`, `xwl_dmabuf_feedback`, format table entry struct matching compositor shared table layout.
- **Dependencies:** `xf86drm.h`, X types, generated dmabuf protocol types via transitive includes.
- **Integration role:** Contract between dmabuf logic and glamor/window management.
- **Risks:** Struct layout/ownership errors (especially mapped table and `drmDevice*`) can cause leaks or stale capability use.
- **Study notes:** `unprocessed_feedback_pending` indicates a “capability changed” signal for upper layers (Present/suboptimal copy handling).

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-drm-lease.c`
- **Purpose:** Implements RandR DRM leasing on top of Wayland `wp_drm_lease_*` protocols.
- **Important symbols/config:** lease request/finish callbacks, client suspend/resume flow (`IgnoreClient`/`AttendClient`), per-output lease bookkeeping, connector property `CONNECTOR_ID`.
- **Dependencies:** RandR internals, xwayland output/screen code, Wayland drm-lease protocol, optional libdrm mode enumeration (`WITH_LIBDRM`).
- **Integration role:** Enables VR/direct-display style output leasing from X clients when compositor advertises lease devices/connectors.
- **Risks:** Multi-device output selection is rejected; async lease fd arrival handling is subtle; withdrawn connectors require careful cleanup to avoid dangling output objects.
- **Study notes:** `xwl_randr_request_lease()` rewinds request sequencing and blocks client until lease result callback.

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-drm-lease.h`
- **Purpose:** Declares drm-lease data structures and public functions.
- **Important symbols/config:** `xwl_drm_lease_device`, `xwl_drm_lease`, queued device struct, request/get/terminate APIs.
- **Dependencies:** RandR/X atom types, list helpers, generated `drm-lease-v1-client-protocol.h`.
- **Integration role:** Shared interface between registry/output management and RandR lease hooks.
- **Risks:** Lifetime coupling between Wayland objects and RandR objects is implicit; misuse can cause stale pointers.
- **Study notes:** `xwl_queued_drm_lease_device` hints at deferred registry handling elsewhere.

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-glamor-gbm.c`
- **Purpose:** Core GBM/EGL backend for Xwayland glamor: pixmap BO allocation/import/export, wl_buffer creation, DRI3 integration, sync (implicit/explicit), DRM auth/device setup.
- **Important symbols/config:** `xwl_gbm_private`, `xwl_pixmap`, `gbm_format_for_depth`, `xwl_glamor_gbm_create_pixmap_internal`, dmabuf vs wl_drm buffer creation paths, DRI3 syncobj ops, `xwl_glamor_gbm_init_egl/init_screen`.
- **Dependencies:** GBM/EGL/OpenGL(glamor), libdrm, Wayland `wl_drm` + linux-dmabuf + linux-drm-syncobj, Xorg DRI3 hooks.
- **Integration role:** Performance-critical graphics path backing most accelerated Xwayland rendering and presentation.
- **Risks:** Very high complexity around fd ownership, multi-plane modifier handling, syncobj/eventfd fencing, and fallback paths; regressions can appear as black windows, hangs, tearing, or leaks.
- **Study notes:** Initialization has two main routes: legacy `wl_drm` auth or dmabuf-v4 main-device discovery (render node). Failures disable glamor at runtime.

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-glamor-gbm.h`
- **Purpose:** Public GBM backend interface.
- **Important symbols/config:** init functions, main-device getter, explicit syncpoint APIs for window buffers.
- **Dependencies:** `xf86drm.h`, xwayland types.
- **Integration role:** Used by higher glamor and window-buffer layers.
- **Risks:** Call order matters (init_gbm -> registry binding -> init_egl -> init_screen).
- **Study notes:** Syncpoint APIs are DRI3/explicit-sync oriented and should be read with corresponding `.c` fallback behavior.

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-glamor-xv.c`
- **Purpose:** Implements XVideo adaptor on top of glamor textured-video helpers.
- **Important symbols/config:** single adaptor (`ADAPTOR_NAME`), `NUM_PORTS=16`, format list (15/16/24 TrueColor), put-image clipping path.
- **Dependencies:** Xv extension internals, glamor Xv helper APIs, GL texture limits.
- **Integration role:** Optional XV support when built with `build_xv`; integrates into screen close/init lifecycle.
- **Risks:** Legacy API surface; memory/resource management around adaptor/ports/attributes must stay consistent with Xv cleanup paths.
- **Study notes:** Most heavy lifting is delegated to `glamor_xv_*`; this layer mainly wires Xwayland screen/adaptor resources.

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-glamor.c`
- **Purpose:** Top-level glamor orchestration for Xwayland screen: capability checks, EGL/glamor init, registry interface hookup, fence helpers, resource wrapping.
- **Important symbols/config:** `xwl_glamor_init`, `xwl_glamor_init_wl_registry`, `xwl_glamor_has_wl_interfaces`, `XWAYLAND_NO_GLAMOR` env gate, `xwl_glamor_check_flip`.
- **Dependencies:** glamor core, EGL, dmabuf/wl_drm/syncobj protocol modules, present/window/buffer modules.
- **Integration role:** Central coordinator that enables/disables accelerated rendering and attaches backend hooks to screen methods.
- **Risks:** Partial-init failures require clean fallback; interface availability rules (`wl_drm` absent but dmabuf v4 present) are subtle and affect startup behavior.
- **Study notes:** `CreateScreenResources` wrapping differs in rootless vs rooted mode and is key to pixmap backing behavior.

## FILE: `sources/graphics/xserver/hw/xwayland/xwayland-glamor.h`
- **Purpose:** Public glamor API and mode flags for Xwayland.
- **Important symbols/config:** `xwl_glamor_mode_flags` (`GL`, `GLES`, default both), exported init/registry/pixmap/fence/syncobj helpers.
- **Dependencies:** Wayland client headers, libdrm, DRI3, GBM header API.
- **Integration role:** Compile-time contract for modules using accelerated paths and protocol bindings.
- **Risks:** APIs are conditionally available under `XWL_HAS_GLAMOR`; callers must respect build-time feature guards.
- **Study notes:** Good index for tracing call graph into `xwayland-glamor.c`, `xwayland-glamor-gbm.c`, and dmabuf/sync paths.

