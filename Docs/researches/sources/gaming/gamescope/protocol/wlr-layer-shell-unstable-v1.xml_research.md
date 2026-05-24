# Research: sources/gaming/gamescope/protocol/wlr-layer-shell-unstable-v1.xml

Source group: `group-017862-cc548f87b7bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/gamescope/protocol/color-management-v1.xml`
- **Purpose:** Full-featured Wayland color-management extension for describing output color state, tagging surface content color/HDR characteristics, and exchanging immutable image-description objects.
- **Important symbols/config:** `wp_color_manager_v1` singleton; capability discovery via `supported_intent`, `supported_feature`, `supported_tf_named`, `supported_primaries_named`, terminated by `done`; core enums `render_intent`, `feature`, `primaries`, `transfer_function`.
- **Key object model:** Output path (`wp_color_management_output_v1` + `image_description_changed` + `get_image_description`), surface set path (`wp_color_management_surface_v1.set_image_description/unset_image_description`), preferred-feedback path (`wp_color_management_surface_feedback_v1.get_preferred*`), creator objects (`wp_image_description_creator_icc_v1`, `wp_image_description_creator_params_v1`), immutable result object (`wp_image_description_v1`) and introspection stream (`wp_image_description_info_v1`).
- **Dependencies/standards:** Wayland core (`wl_surface`, `wl_output`), ICC.1:2022, ITU H.273, BT.2100/BT.2408/ST2084/HLG/ST2086/CTA-861; relies on fd passing for ICC payloads.
- **Integration role:** Canonical modern protocol for HDR/SDR pipeline negotiation and compositor color transforms; designed to coexist with color-representation/YUV workflows.
- **Risks:** Large state machine complexity (ready/failed/inert paths), feature-gated request errors, strict luminance/parameter validation, immutable-copy semantics that require object churn and dedup logic via `identity`, and potential mismatch if client doesn’t track compositor-advertised support.
- **Study notes:** Map all “creation request -> does `get_information` work?” cases; document unit scales (e.g., xy *1e6, min luminance *1e4); track protocol error vs graceful `failed` cause boundaries carefully.

## FILE: `sources/gaming/gamescope/protocol/frog-color-management-v1.xml`
- **Purpose:** Experimental, intentionally minimal color/HDR protocol to get HDR game workflows running before upstream stabilization.
- **Important symbols/config:** Factory `frog_color_management_factory_v1`; per-surface object `frog_color_managed_surface`; small enum set for `transfer_function`, `primaries`, and `render_intent` (only `perceptual`).
- **Key controls:** `set_known_transfer_function`, `set_known_container_color_volume`, `set_render_intent`, `set_hdr_metadata`; compositor feedback via `preferred_metadata`.
- **Dependencies/standards:** Wayland `wl_surface`; references Khronos data-format definitions and CTA-861 HDR metadata encoding.
- **Integration role:** Transitional protocol for gamescope-native HDR behavior and runtime tuning where upstream color-management protocol may be unavailable/incomplete for target use case.
- **Risks:** Limited expressiveness, implementation-specific handling explicitly allowed, and potential divergence from upstream semantics; metadata units are packed integer encodings that are easy to misuse.
- **Study notes:** Treat this as compatibility/bridge API; compare mapping to `color-management-v1` for migration planning.

## FILE: `sources/gaming/gamescope/protocol/gamescope-action-binding.xml`
- **Purpose:** Private gamescope shortcut/action binding channel for compositor-level triggers.
- **Important symbols/config:** Manager `gamescope_action_binding_manager`; object `gamescope_action_binding`; bitfield enums `arm_flag` (`one_shot`, `no_block`) and `trigger_flag` (`keyboard`).
- **Key flow:** Configure description + triggers (`add_keyboard_trigger`, `clear_triggers`), then `arm`/`disarm`; compositor emits `triggered` with global sequence and 64-bit monotonic timestamp split hi/lo.
- **Dependencies:** Wayland private extension plus XKB keysyms array contract.
- **Integration role:** Lets privileged clients register hotkey-like actions with compositor arbitration.
- **Risks:** Private API stability not guaranteed; trigger propagation behavior depends on `no_block`; keysyms-array interpretation must match compositor expectations.
- **Study notes:** Verify one-shot lifecycle and sequence-number assumptions in client logic.

## FILE: `sources/gaming/gamescope/protocol/gamescope-control.xml`
- **Purpose:** Main private control plane for gamescope runtime features (display info, refresh strategy, screenshots, looks/LUTs, perf query).
- **Important symbols/config:** `gamescope_control` version `6`; feature discovery via `feature_support` event and `feature` enum (`done`, `reshade_shaders`, `display_info`, `pixel_filter`, `mura_correction`, `look`, `perf_query`, etc.).
- **Key requests/events:** `set_app_target_refresh_cycle`, `take_screenshot`/`screenshot_taken`, `display_sleep`, `set_look`/`unset_look`, `request_app_performance_stats`/`app_performance_stats`, plus `active_display_info`.
- **Dependencies:** Wayland private protocol; fd-based LUT upload (`.cube`).
- **Integration role:** Central orchestration interface for tooling/SteamOS-style system components to steer compositor behavior.
- **Risks:** Feature-gated behavior across protocol `since` versions; many bitfields with conflicting flags (e.g., sleep vs wake) and policy-dependent semantics.
- **Study notes:** Build a per-feature version matrix from `feature_support` + interface `since` tags before issuing requests.

## FILE: `sources/gaming/gamescope/protocol/gamescope-input-method.xml`
- **Purpose:** Private subset input-method protocol for text composition and (v3) pointer/button injection for Steam Input workflows.
- **Important symbols/config:** Manager `gamescope_input_method_manager` v3; per-seat singleton `gamescope_input_method`; lifecycle events `unavailable`, state sync event `done(serial)`.
- **Key flow:** Client sets pending state (`set_string`, `set_action`) then `commit(serial)`; serial must match latest compositor `done`; v3 adds pointer requests (`pointer_motion`, `pointer_warp`, `pointer_wheel`, `pointer_button`).
- **Dependencies:** Wayland `wl_seat`; UTF-8 byte-indexing conventions; Linux button codes.
- **Integration role:** Bridges virtual keyboard/text actions and controller-driven pointer emulation into compositor text-input path.
- **Risks:** Seat exclusivity constraints, inert/unavailable handling, strict serial synchronization, and mixed text/pointer semantics in one object increasing misuse risk.
- **Study notes:** Distinguish protocol naming inconsistencies in comments (`gamescope_text_input` references) from actual interface names.

## FILE: `sources/gaming/gamescope/protocol/gamescope-pipewire.xml`
- **Purpose:** Advertise a PipeWire node ID suitable for main-output capture.
- **Important symbols/config:** Single interface `gamescope_pipewire` v1; event `stream_node(node_id)`.
- **Dependencies:** PipeWire node namespace; Wayland roundtrip behavior noted for synchronization.
- **Integration role:** Minimal discovery hook for recording/streaming clients needing compositor-provided capture endpoint.
- **Risks:** Single-shot/event-timing assumptions; if client skips initial roundtrip it may race consumption.
- **Study notes:** Validate node lifetime/change behavior in compositor code (not specified here).

## FILE: `sources/gaming/gamescope/protocol/gamescope-private.xml`
- **Purpose:** Debug-oriented private command/log protocol with explicitly unstable ABI.
- **Important symbols/config:** `gamescope_private.execute(cvar_name, value)` request; events `log(text)` and `command_executed`.
- **Dependencies:** Internal gamescope cvar system.
- **Integration role:** Remote control/debug channel for setting runtime knobs and receiving textual logs.
- **Risks:** No stability guarantees; security/safety sensitive if exposed beyond trusted tooling; stringly-typed command surface.
- **Study notes:** Treat as dev-only interface; require strict access control in production environments.

## FILE: `sources/gaming/gamescope/protocol/gamescope-reshade.xml`
- **Purpose:** Private protocol to load/enable/configure ReShade FX effects inside gamescope.
- **Important symbols/config:** `set_effect(path)`, `enable_effect`, `disable_effect`, `set_uniform_variable(key, value)`; readiness event `effect_ready(effect_path)`.
- **Dependencies:** Filesystem path access to FX files; uniform payload typed as raw `array`.
- **Integration role:** Runtime post-processing integration for clients/tools that manage visual effects.
- **Risks:** Path validity and trust boundary issues; loose uniform typing can cause schema mismatch; implied effect state machine (load -> configure -> enable) must be respected.
- **Study notes:** Document expected binary layout for `value` arrays in client bindings.

## FILE: `sources/gaming/gamescope/protocol/gamescope-swapchain.xml`
- **Purpose:** Private high-control swapchain protocol for gamescope, including present-mode, HDR metadata, timing telemetry, and X11-content override.
- **Important symbols/config:** Factory `gamescope_swapchain_factory_v2`; object `gamescope_swapchain`; requests `swapchain_feedback`, `set_present_mode`, `set_hdr_metadata`, `set_present_time`, `override_window_content`; events `past_present_timing`, `refresh_cycle`, `retired`.
- **Dependencies:** Vulkan enums/ABI (`VkFormat`, `VkColorSpaceKHR`, `VkPresentModeKHR`, etc.), Xwayland ID mapping, CLOCK_MONOTONIC split timestamps.
- **Integration role:** Primary advanced presentation/control path replacing older `gamescope_xwayland`; tailored to SteamOS latency/tearing/HDR needs.
- **Risks:** Strong coupling to Vulkan numeric contracts, protocol-private semantics, and complex timing interpretation; includes opinionated upstream divergence that may reduce portability.
- **Study notes:** Build conversion helpers for hi/lo 64-bit fields; verify per-commit reset behavior for `set_present_time`.

## FILE: `sources/gaming/gamescope/protocol/gamescope-xwayland.xml`
- **Purpose:** Legacy private override protocol for mapping X11 windows to Wayland surface content submission.
- **Important symbols/config:** `gamescope_xwayland.override_window_content(surface, x11_window)`.
- **Dependencies:** Xwayland `WL_SURFACE_ID` client-message mapping.
- **Integration role:** Deprecated predecessor of `gamescope-swapchain` (explicitly marked superseded).
- **Risks:** Migration/compatibility burden for old clients; narrower functionality than replacement protocol.
- **Study notes:** Prefer new integrations against `gamescope-swapchain`; keep only for backward compatibility.

## FILE: `sources/gaming/gamescope/protocol/meson.build`
- **Purpose:** Build-time protocol codegen pipeline for upstream + staging + private XML protocols.
- **Important symbols/config:** Resolves `wayland-scanner` path from dependency; pulls `wayland-protocols` `pkgdatadir`; `protocols` list includes upstream, staging, frog, gamescope-private, wlroots, and local XML files.
- **Generation flow:** For each XML, generate `*-protocol.c` (`private-code`), `*-protocol.h` (`server-header`), `*-client-protocol.h` (`client-header`); aggregate into `protocols_server_src` and `protocols_client_src`.
- **Dependencies:** Meson `fs` module, `wayland-scanner`, `wayland-protocols` package.
- **Integration role:** Single source of truth for protocol compilation coverage; controls which interfaces become available to client/server builds.
- **Risks:** Ordering/addition mistakes can silently omit interfaces; dependence on unreleased protocol files (e.g., local staging XMLs) can affect reproducibility.
- **Study notes:** When adding protocol versions, update this list and ensure generated headers are consumed consistently by both build targets.

## FILE: `sources/gaming/gamescope/protocol/wlr-layer-shell-unstable-v1.xml`
- **Purpose:** wlroots layer-shell unstable protocol vendored for layered desktop surfaces (panels, overlays, wallpapers, etc.).
- **Important symbols/config:** `zwlr_layer_shell_v1` v4 and `zwlr_layer_surface_v1` v4; layer enum (`background`, `bottom`, `top`, `overlay`), anchor bitfield, keyboard interactivity modes, configure/ack cycle.
- **Dependencies:** Core Wayland + `xdg_popup`; unstable wlroots protocol semantics.
- **Integration role:** Supports shell-like components within gamescope ecosystem where layer placement and exclusive zones are needed.
- **Risks:** Unstable protocol versioning; strict state/role rules (initial null commit, configure ack discipline) can trigger protocol errors.
- **Study notes:** Pay attention to double-buffered state on all placement/interactivity setters and `since`-gated additions (v2/v3/v4).

## FILE: `sources/gaming/gamescope/protocol/xdg-toplevel-icon-v1.xml`
- **Purpose:** Staging protocol to set per-toplevel window icons via icon name or wl_shm pixel buffers.
- **Important symbols/config:** Manager `xdg_toplevel_icon_manager_v1`; icon object `xdg_toplevel_icon_v1`; immutable-after-`set_icon` contract; compositor preferred sizes via `icon_size` events then `done`.
- **Key constraints:** `add_buffer` requires square `wl_shm` buffers; `set_name` follows XDG icon theme lookup; errors `invalid_buffer`, `immutable`.
- **Dependencies:** `xdg_toplevel`, `wl_buffer`/`wl_shm`, XDG icon theme spec.
- **Integration role:** Enhances window switcher/taskbar fidelity for individual windows, separate from app-level launcher icons.
- **Risks:** Buffer lifetime requirements are strict; mixed name-vs-buffer compositor policy may vary; immutable transition can surprise clients if mutation attempted late.
- **Study notes:** Implement icon object as “build once then assign”; keep buffer retention ownership explicit until icon object destruction.

