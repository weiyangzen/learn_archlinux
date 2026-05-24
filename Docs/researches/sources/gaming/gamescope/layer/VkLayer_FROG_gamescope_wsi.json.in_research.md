# Research: sources/gaming/gamescope/layer/VkLayer_FROG_gamescope_wsi.json.in

Source group: `group-017857-85825fbd6bec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/gamescope/layer/VkLayer_FROG_gamescope_wsi.cpp`

- **Purpose**
  - Core Vulkan implicit layer implementation for Gamescope WSI/XWayland bypass.
  - Intercepts instance/device/surface/swapchain/present flows to route presentation behavior through Gamescope Wayland protocol while preserving fallback XCB paths.

- **Important symbols / configuration**
  - State maps (thread-safe via `VKROOTS_DEFINE_SYNCHRONIZED_MAP_TYPE`):
    - `GamescopeInstanceData`, `GamescopeSurfaceData`, `GamescopeSwapchainData`.
  - Hook classes:
    - `VkInstanceOverrides` (instance/surface/capabilities/format extension behaviors).
    - `VkDeviceOverrides` (swapchain creation/present/HDR/display-timing behaviors).
  - Environment/config knobs:
    - Activation/context: `GAMESCOPE_WAYLAND_DISPLAY`, `WAYLAND_DISPLAY`.
    - Image count: `GAMESCOPE_WSI_MIN_IMAGE_COUNT`, `vk_wsi_override_min_image_count`, `vk_x11_override_min_image_count`, `GAMESCOPE_WSI_ENSURE_MIN_IMAGE_COUNT`, `vk_x11_ensure_min_image_count`.
    - Behavior flags: `GAMESCOPE_WSI_FORCE_BYPASS`, `GAMESCOPE_WSI_FRAME_LIMITER_AWARE`, `vk_wsi_force_swapchain_to_current_extent`, `vk_x11_ignore_suboptimal`, `GAMESCOPE_LIMITER_FILE`.
    - Process identity overrides: `MESA_DRICONF_EXECUTABLE_OVERRIDE`, `MESA_PROCESS_NAME`, `SteamAppId`.
  - Exposed layer-side device extensions: `VK_EXT_hdr_metadata`, `VK_GOOGLE_display_timing`.
  - Forces/patches:
    - Adds instance/device extensions (`WAYLAND_SURFACE`, `XCB_SURFACE`, `VK_EXT_swapchain_maintenance1`).
    - Normalizes driver-facing present mode to `MAILBOX`; emulates FIFO/latency behavior through Gamescope protocol.

- **Dependencies**
  - Vulkan layer plumbing via `vkroots`.
  - Wayland client + Gamescope custom protocol (`gamescope_swapchain_factory_v2`, `gamescope_swapchain`).
  - X11/XCB helpers for window geometry/property checks.
  - Local helpers: color conversion (`color_helpers.h`), message box fallback (`messagey.h`), struct comparisons (`vulkan_operators.hpp`).

- **Integration role**
  - Sits between app and Vulkan loader as global implicit layer.
  - Creates dual surfaces for X11 apps (Wayland primary + XCB fallback), dynamically decides bypass eligibility (`canBypassXWayland()`).
  - Injects HDR formats/capabilities selectively and forwards HDR metadata/timing info to Gamescope.
  - Detects frame-limiter mode changes and drives swapchain recreation signaling (`VK_ERROR_OUT_OF_DATE_KHR` / `VK_SUBOPTIMAL_KHR`).

- **Risks / caveats**
  - Heavy policy via env vars and per-title/app heuristics; behavior may vary by launcher/runtime.
  - `getPropertyValue<T>` usage assumes valid cardinal payload size/type; malformed X properties could misread data.
  - Timing ring logic appears off-by-one (`>= MaxPastPresentationTimes` then erase) so retained history may be `Max-1`.
  - Static cached runtime decisions (`isRunningUnderGamescope`, min image count flags) won’t react to env changes after first use.
  - Error paths include user message boxes and `abort()` in some hook-failure cases (hard failure behavior).

- **Study notes**
  - Read this file with three lifecycles in mind: instance bootstrap, surface routing, swapchain/present mutation.
  - Track where “driver-facing values” differ from “app-facing advertised capabilities” (present modes, HDR format exposure).

---

## `sources/gaming/gamescope/layer/VkLayer_FROG_gamescope_wsi.json.in`

- **Purpose**
  - Vulkan layer manifest template for generated per-CPU-family implicit layer JSON.

- **Important symbols / configuration**
  - Layer name: `VK_LAYER_FROG_gamescope_wsi_@family@`.
  - Type: `GLOBAL` implicit layer.
  - Loader entrypoint mapping: `vkNegotiateLoaderLayerInterfaceVersion`.
  - Enable/disable env gates:
    - Enable when `ENABLE_GAMESCOPE_WSI=1`.
    - Disable when `DISABLE_GAMESCOPE_WSI=1`.
  - Runtime `.so` path templated via `@lib_dir@`.

- **Dependencies / integration**
  - Consumed by Vulkan loader from implicit layer directory after Meson `configure_file`.
  - Coupled to actual built library name in `meson.build`.

- **Risks**
  - Manifest/library naming mismatch or install path mismatch will make layer silently unavailable.
  - API version pin (`1.3.221`) may need maintenance relative to target driver/loader environments.

- **Study notes**
  - Treat as deployment contract: loader discovery, activation policy, and ABI entrypoint mapping.

---

## `sources/gaming/gamescope/layer/meson.build`

- **Purpose**
  - Build/install recipe for the Gamescope WSI layer shared library and generated manifest.

- **Important symbols / configuration**
  - Builds `VkLayer_FROG_gamescope_wsi_<cpu_family>` from `VkLayer_FROG_gamescope_wsi.cpp` + generated protocol client source.
  - Dependencies: `vkroots`, `xcb`, `x11-xcb`, `x11`, `wayland-client`, `glm_dep`.
  - Generates `VkLayer_FROG_gamescope_wsi.<cpu_family>.json` from `.json.in`.
  - Installs JSON to `.../vulkan/implicit_layer.d`.

- **Integration role**
  - Binds compile-time deps and runtime loader manifest installation in one place.
  - `build_machine.cpu_family()` links binary naming to manifest naming.

- **Risks**
  - Multi-arch/cross-compilation: using `build_machine` naming can be problematic if host/target divergence matters in packaging flow.
  - Missing dependency versions/features (especially protocol client src generation) breaks layer availability.

- **Study notes**
  - Verify generated `.so` basename exactly matches `library_path` in generated JSON.

---

## `sources/gaming/gamescope/layer/vulkan_operators.hpp`

- **Purpose**
  - Utility overloads for equality/inequality on Vulkan POD structs commonly compared in layer logic.

- **Important symbols**
  - `operator==` / `operator!=` for:
    - `VkImageSubresourceRange`, `VkImageSubresourceLayers`,
    - `VkExtent3D`, `VkExtent2D`,
    - `VkOffset3D`, `VkOffset2D`.

- **Dependencies / integration**
  - Header-only; used by layer code (e.g., extent comparisons in swapchain/present paths).

- **Risks**
  - Global inline operators in a shared header can create ambiguity/conflicts if included broadly with competing overloads.

- **Study notes**
  - Pure structural comparisons; no normalization/semantic checks (intentional for low-level fast checks).

---

## `sources/gaming/gamescope/layer/xcb_helpers.hpp`

- **Purpose**
  - XCB/X11 helper utilities for atom/property reads, window tree traversal, geometry queries, and obscuration heuristics used by bypass eligibility logic.

- **Important symbols / behavior**
  - RAII reply wrapper: `Reply<T>` + `ReplyDeleter`.
  - Property access:
    - `getAtom`, `getPropertyValue<T>(atom/name)` from root window (`XCB_ATOM_CARDINAL`).
  - Geometry/window helpers:
    - `getToplevelWindow`, `getWindowRect`, `getLargestObscuringChildWindowSize`.
  - Rect math helpers: `clip`, `max`.
  - Misc: `iabs(int32_t)`.

- **Dependencies / integration**
  - Depends on `Xlib-xcb`, `xcb/composite`, Vulkan types (`VkRect2D`, `VkExtent2D`).
  - Called by `GamescopeSurfaceData::canBypassXWayland()` and other surface capability adjustments.

- **Risks**
  - `getPropertyValue<T>` does not validate returned payload length before reinterpret-cast; potential out-of-bounds read on malformed/short property.
  - Assumes root screen selection via first setup root; multi-screen/X server edge cases may be underspecified.
  - Obscuration heuristic checks only specific attributes; may miss compositor-specific edge cases.

- **Study notes**
  - This file encodes key “is safe to bypass?” policy inputs; correctness here directly affects flip/bypass stability.

