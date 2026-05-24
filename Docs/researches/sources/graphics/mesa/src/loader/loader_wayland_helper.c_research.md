# Research: sources/graphics/mesa/src/loader/loader_wayland_helper.c

Source group: `group-021592-d6f2140c5a64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/loader/loader.c`

- **Purpose:** Core Mesa loader runtime for GPU device discovery, driver selection, DRI extension binding, DRI_PRIME offload selection, and `.so` driver loading.
- **Important symbols/config:**
  - `loader_open_device`, `loader_get_kernel_driver_name`, `loader_get_driver_for_fd`, `loader_open_driver_lib`.
  - PRIME path: `loader_get_user_preferred_fd` supports `DRI_PRIME` as `N`, `vendor:device`, or `id_path_tag`.
  - Overrides: `MESA_LOADER_DRIVER_OVERRIDE`, `NOUVEAU_USE_ZINK`, `DRI_PRIME_DEBUG`; optional `USE_DRICONF` (`dri_driver`, `device_id`).
  - Driver mapping via included `driver_map` from `pci_id_driver_map.h`; special predicates `iris_predicate`, `nouveau_zink_predicate`.
- **Dependencies:** libdrm (`drmGetDevices2`, `drmGetDevice2`, `drmGetVersion`, `drmCommandWriteRead`), Mesa util (`os_get_option`, debug options, file helpers), `dlopen`, optional driconf/xmlconfig.
- **Integration role:** Shared foundation used by EGL/GLX/GBM-style frontends to convert OS/DRM devices into Mesa Gallium/DRI driver module loads and validated extension tables.
- **Risks/edge cases:**
  - `loader_open_render_node_platform_devices`: `result = calloc(n_drivers, num_devices)` looks size-in-bytes wrong for `int *` result (likely should scale by `sizeof(int)`), potential under-allocation/corruption risk.
  - PRIME parsing is subtle: non-numeric strings rely on `atoi(...) == 0` path to be treated as PCI tag; numeric `"0"` is explicitly invalid.
  - Multiple fallback paths (sysfs PCI ID vs full libdrm enumeration) can diverge on unusual/non-PCI devices.
  - Runtime `.so` path search can fail silently unless warning enabled.
- **Study notes:** This file is the policy center: device choice policy (PRIME, nouveau/zink switching, user override) is as important as mechanics. Follow call chain from `loader_get_driver_for_fd` and `loader_open_driver_lib` for most debugging.

## FILE: `sources/graphics/mesa/src/loader/loader.h`

- **Purpose:** Public interface for `loader.c` functionality.
- **Important symbols/config:**
  - Device/driver APIs: `loader_get_driver_for_fd`, `loader_get_pci_id_for_fd`, `loader_get_user_preferred_fd`, `loader_open_driver_lib`.
  - Logging contract: `_LOADER_FATAL.._LOADER_DEBUG`, `loader_logger`, `loader_set_logger`.
  - Extension binding contract: `struct dri_extension_match`, `loader_bind_extensions`.
- **Dependencies:** `mesa_interface.h`, POSIX types (`dev_t`, `size_t`, `bool`).
- **Integration role:** Stable boundary consumed by other Mesa loader users; defines behavior-level contracts without exposing internals.
- **Risks/edge cases:** `offset` in `dri_extension_match` is raw integer byte offset; misuse causes memory corruption.
- **Study notes:** Read alongside `loader_bind_extensions` implementation to understand expected struct layout and extension negotiation safety checks.

## FILE: `sources/graphics/mesa/src/loader/loader_dri_helper.c`

- **Purpose:** DRI helper utilities: format conversion between Gallium `pipe_format` and DRM FourCC, plus X11 RandR CRTC/refresh tracking utilities.
- **Important symbols/config:**
  - Format mappers: `loader_fourcc_to_pipe_format`, `loader_pipe_format_to_fourcc`.
  - X11 path (`HAVE_X11_PLATFORM`): `loader_init_screen_resources`, `loader_update_screen_resources`, `loader_destroy_screen_resources`.
  - Refresh calculation helpers: `gcd_u32`, `calculate_refresh_rate`.
- **Dependencies:** `drm_fourcc.h`, `mesa_interface.h`, Gallium format enums, XCB RandR/PRESENT/DRI3 (when enabled), C11 threads mutex.
- **Integration role:** Bridges image format API boundaries and supplies display timing data used by swap/present logic on X11.
- **Risks/edge cases:**
  - `loader_update_screen_resources` assumes successful RandR replies; missing/null replies are handled but can reduce CRTC set.
  - Potential memory/resource discipline issue: in the second CRTC loop, `crtc_info` for active CRTCs is not freed on the success path before `continue`/loop end (worth verifying in full file history/build checks).
  - Polling every tracked CRTC each update is correctness-oriented but can be relatively expensive.
- **Study notes:** Format table completeness directly affects cross-platform buffer import/export behavior; X11 part is primarily about robust refresh-rate detection despite RandR timestamp behavior.

## FILE: `sources/graphics/mesa/src/loader/loader_dri_helper.h`

- **Purpose:** Header for DRI helper conversion APIs and X11 screen-resource structs/APIs.
- **Important symbols/config:**
  - `loader_crtc_info`, `loader_screen_resources`.
  - Large set of `__DRI_IMAGE_FORMAT_*` macros mapped to Gallium `PIPE_FORMAT_*`.
  - Decls for FourCC conversion and X11 resource update functions.
- **Dependencies:** `mesa_interface.h`, `u_formats.h`, C11 threads, optional XCB headers under `HAVE_X11_PLATFORM`.
- **Integration role:** Shared type/constant definition point for callers doing DRI image handling and display-resource refresh queries.
- **Risks/edge cases:** Macro mapping correctness is critical; mismatched format constants propagate into import/export failures or color/layout bugs.
- **Study notes:** Treat this as ABI-adjacent contract data: changes ripple across DRI image users.

## FILE: `sources/graphics/mesa/src/loader/loader_wayland_helper.c`

- **Purpose:** Wayland-side loader helpers for queue dispatch with timeout compatibility shims, buffer/surface wrapping, and presentation-time feedback + tracing.
- **Important symbols/config:**
  - Compat fallbacks when Wayland lacks newer APIs: `wl_display_dispatch_queue_timeout`, `wl_display_create_queue_with_name`.
  - Runtime dispatch helper: `loader_wayland_dispatch(end_time)`.
  - Wrappers/lifecycle: `loader_wayland_wrap_buffer`, `loader_wayland_wrap_surface`, destroy counterparts.
  - Presentation feedback pipeline: `loader_wayland_wrap_presentation`, `loader_wayland_presentation_feedback`, callbacks for `presented`/`discarded`.
  - Perfetto integration: `mesa_trace_flow`, `MESA_TRACE_*`, per-surface latency counter + presentation intervals.
- **Dependencies:** Wayland client API, generated `presentation-time` protocol bindings, Mesa util time helpers, list utilities, perf tracing utilities.
- **Integration role:** Provides reusable synchronization/presentation telemetry plumbing for Wayland backends without duplicating protocol/queue handling logic.
- **Risks/edge cases:**
  - Allocation failure paths in `loader_wayland_wrap_surface` can leak wrapper if later `asprintf` fails (needs caller-aware cleanup discipline).
  - Outstanding feedback objects require explicit teardown (`loader_wayland_presentation_destroy`) to avoid callback-data lifetime hazards.
  - Timeout/ppoll loops must correctly handle EINTR/EPIPE; code explicitly tries to preserve protocol-error visibility.
- **Study notes:** This file is event-lifecycle heavy; verify ownership of wrapper objects and callback data first when debugging Wayland present timing issues.

## FILE: `sources/graphics/mesa/src/loader/loader_wayland_helper.h`

- **Purpose:** Public structs/APIs for Wayland helper layer.
- **Important symbols/config:**
  - State structs: `loader_wayland_buffer`, `loader_wayland_surface(_analytics)`, `loader_wayland_presentation`.
  - API for wrapping/destroying objects and requesting presentation feedback.
  - Feature-compat declarations guarded by `HAVE_WL_DISPATCH_QUEUE_TIMEOUT` / `HAVE_WL_CREATE_QUEUE_WITH_NAME`.
- **Dependencies:** Wayland client headers, generated presentation protocol header, Mesa list/timespec/tracing headers.
- **Integration role:** Defines the contract used by Wayland-facing Mesa components to attach presentation callbacks and tracing metadata to wl buffers/surfaces.
- **Risks/edge cases:** Struct fields expose ownership-sensitive pointers (`char *name`, wrapper proxies, callback function pointers); misuse can cause double-free/use-after-free.
- **Study notes:** API assumes callers manage lifecycle order carefully: buffer/surface/presentation teardown ordering matters.

## FILE: `sources/graphics/mesa/src/loader/meson.build`

- **Purpose:** Build wiring for loader static libs and Wayland protocol codegen.
- **Important symbols/config:**
  - Conditional `with_platform_wayland` block generates protocol C/H (`scan_xml`) for several Wayland protocols; only `presentation-time` source is compiled into `libloader_wayland_helper`.
  - `libloader` static library includes `loader_dri_helper.c`, `loader.c`, generated `sha1_h`.
  - `loader_c_args` sets `-DUSE_DRICONF`.
- **Dependencies:** `idep_mesautil`, `dep_libdrm`, `dep_thread`, `dep_xcb`, `dep_xcb_xrandr`, `dep_wayland_client`; include dirs `inc_*`.
- **Integration role:** Central build-time feature gating; decides whether Wayland helper exists and which optional codepaths (`USE_DRICONF`) are compiled.
- **Risks/edge cases:** Build-option skew (e.g., disabling wayland/x11/libdrm) changes available APIs/behavior at runtime; static libs are `build_by_default: false` and rely on upper-level targets.
- **Study notes:** When behavior differs across platforms, inspect Meson options first; many runtime branches map directly to compile-time feature flags here.

## FILE: `sources/graphics/mesa/src/loader/pci_id_driver_map.h`

- **Purpose:** Internal compile-time PCI vendor/chip-to-driver mapping table used by loader policy.
- **Important symbols/config:**
  - Per-driver chip arrays generated from `pci_ids/*.h`.
  - `driver_map[]` entries include vendor ID, driver name, optional explicit chip list, optional predicate callback.
  - Special predicates declared for Intel Iris (`iris_predicate`) and nouveau vs zink selection (`nouveau_zink_predicate`).
- **Dependencies:** Included only from `loader.c` (`__IS_LOADER` guard), requires `ARRAY_SIZE` macro and generated PCI ID headers.
- **Integration role:** Primary lookup table for `loader_get_pci_driver`; embodies vendor-specific routing policy before kernel-driver fallback.
- **Risks/edge cases:** Ordering matters for overlapping vendor entries (Intel/AMD/NVIDIA), and predicate logic can redirect to different drivers across kernel/GPU generations.
- **Study notes:** Treat as policy data, not just constants; updating this table changes default driver choice behavior system-wide.

