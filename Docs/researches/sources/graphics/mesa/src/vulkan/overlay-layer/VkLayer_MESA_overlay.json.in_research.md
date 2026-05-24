# Research: sources/graphics/mesa/src/vulkan/overlay-layer/VkLayer_MESA_overlay.json.in

Source group: `group-021824-f4f6043c29f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/vulkan/overlay-layer/README.rst`
- **Purpose:** User-facing guide for building, enabling, configuring, and controlling the Mesa Vulkan overlay layer.
- **Important symbols/config:** `VK_LOADER_LAYERS_ENABLE=VK_LAYER_MESA_overlay`, `VK_LAYER_MESA_OVERLAY_CONFIG=...`, `output_file=...`, `control=...`.
- **Dependencies:** Vulkan loader layer mechanism; optional `mesa-overlay-control.py` client for socket control.
- **Integration role:** Defines expected runtime behavior and protocol basics (capture toggling, initial control messages).
- **Risks:** Doc-level ambiguity around sample-interval vs per-frame stats can lead to misinterpretation; users must log `frame` for post-processing normalization.
- **Study notes:** Control socket uses abstract Unix namespace (`\0name`), and capture is opt-in when control mode is active.

## `sources/graphics/mesa/src/vulkan/overlay-layer/TODO`
- **Purpose:** Tracks missing overlay features/usability improvements.
- **Important items:** CPU load metric; human-readable large numbers.
- **Integration role:** Signals roadmap gaps in current telemetry UX.
- **Risks:** Current output may be hard to interpret at large scales (raw counters in millions).
- **Study notes:** Good hint for prioritizing observability polish in future changes.

## `sources/graphics/mesa/src/vulkan/overlay-layer/VkLayer_MESA_overlay.json.in`
- **Purpose:** Vulkan explicit layer manifest template.
- **Important symbols/config:** Layer name `VK_LAYER_MESA_overlay`, type `GLOBAL`, `library_path` substitution, API `1.4.303`.
- **Dependencies:** Vulkan loader reads installed JSON in `explicit_layer.d`.
- **Integration role:** Required discovery/registration artifact linking loader to shared library.
- **Risks:** Incorrect `library_path` or API mismatch breaks layer loading.
- **Study notes:** Built twice in Meson: install-time path and dev-time full-path variant.

## `sources/graphics/mesa/src/vulkan/overlay-layer/mesa-overlay-control.py`
- **Purpose:** CLI client to query overlay metadata and toggle capture over control socket.
- **Important symbols/config:** `DEFAULT_SERVER_ADDRESS="\0mesa_overlay"`, protocol keys `MesaOverlayControlVersion`, `DeviceName`, `MesaVersion`; commands `start-capture`/`stop-capture`.
- **Dependencies:** Python stdlib (`socket`, `select/epoll`, `argparse`, `time`).
- **Integration role:** External operator tool for runtime capture control without app restart.
- **Risks:** Parser uses fixed 4096-byte command/param buffers; protocol assumes initial 3 messages and version `1`; limited error recovery.
- **Study notes:** Message framing is `:cmd=param;`; timeout returns empty bytes, disconnect/error returns `None`.

## `sources/graphics/mesa/src/vulkan/overlay-layer/meson.build`
- **Purpose:** Build/install rules for overlay layer, shaders, manifest, and control CLI.
- **Important symbols/config:** `-Dvulkan-layers=...overlay`, shader `custom_target` via `glslang` to `*.spv.h`, shared lib `VkLayer_MESA_overlay`, install JSON to `share/vulkan/explicit_layer.d`.
- **Dependencies:** `prog_glslang`, Mesa Vulkan utility deps, ImGui core dep, `dep_dl`.
- **Integration role:** Produces runtime layer `.so`, manifest(s), dev env var `VK_ADD_LAYER_PATH`, and installs control script.
- **Risks:** Shader compilation toolchain availability is mandatory; link args/symbol visibility are platform-sensitive.
- **Study notes:** Adds warning suppression for `stringop-overflow`; creates separate `_dev.json` for in-build-tree testing.

## `sources/graphics/mesa/src/vulkan/overlay-layer/overlay.cpp`
- **Purpose:** Core Vulkan layer implementation: intercepts Vulkan calls, collects stats, renders ImGui overlay, optional CSV-like logging/control socket.
- **Important symbols/config:**
  - Object maps: `vk_object_to_data`, `FIND`, `map_object/unmap_object`.
  - State structs: `instance_data`, `device_data`, `queue_data`, `command_buffer_data`, `swapchain_data`, `overlay_draw`.
  - Hooks: `overlay_*` wrappers for instance/device/swapchain/submit/present/acquire/draw/dispatch/bind pipeline/CB lifecycle.
  - Control protocol: `:capture=0|1;`, server sends version/device/mesa strings.
  - Query stats: `overlay_query_flags`, `OVERLAY_QUERY_COUNT=11`.
- **Dependencies:** Vulkan layer ABI/dispatch tables, Mesa util libs (`os_socket`, `os_time`, hash/list/ralloc), ImGui, generated SPIR-V headers, `overlay_params`.
- **Integration role:** Sits between app and driver via `vkGet*ProcAddr`, augments command flow to gather counters/timing and overlays draw pass before present.
- **Risks:**
  - Complex sync/queue-family transitions around present/graphics queues can be fragile.
  - Query-pool lifetime is refcounted via global map; bugs here can leak/destroy incorrectly.
  - Static parsing state in `process_char` is not per-instance/client, potentially problematic under concurrency/multi-instance patterns.
  - Large function scope and many manual Vulkan resource lifecycles increase maintenance/regression risk.
- **Study notes:** Capture semantics intentionally separate “enabled” vs “started” to avoid pre-capture noise; supports no-display logging mode and socket-gated capture.

## `sources/graphics/mesa/src/vulkan/overlay-layer/overlay.frag`
- **Purpose:** Fragment shader for overlay rendering.
- **Important symbols/config:** `sampler2D sTexture`; multiplies vertex color by sampled font/UI texture.
- **Dependencies:** Pipeline descriptor set/binding `set=0,binding=0`.
- **Integration role:** Final color blending stage for ImGui primitives.
- **Risks:** Minimal; correctness tied to descriptor/image layout setup in C++ pipeline code.
- **Study notes:** Straight passthrough modulation shader.

## `sources/graphics/mesa/src/vulkan/overlay-layer/overlay.vert`
- **Purpose:** Vertex shader for ImGui draw data.
- **Important symbols/config:** Inputs `aPos/aUV/aColor`; push constants `uScale/uTranslate`; output clip-space position.
- **Dependencies:** Push constant layout and vertex attribute bindings in pipeline setup.
- **Integration role:** Projects 2D ImGui coordinates into Vulkan clip space.
- **Risks:** Any mismatch with host-side push constants/attribute formats breaks rendering.
- **Study notes:** Uses lightweight affine transform instead of matrix.

## `sources/graphics/mesa/src/vulkan/overlay-layer/overlay_params.c`
- **Purpose:** Parses `VK_LAYER_MESA_OVERLAY_CONFIG` into runtime `overlay_params`.
- **Important symbols/config:** `parse_overlay_env`, token parser `parse_string`, defaults (fps/device/format/frame_timing enabled; 500ms sampling; 300x300 window).
- **Dependencies:** `overlay_params.h`; `strdup/strtol`; stderr for help/errors.
- **Integration role:** Central config ingestion used at instance creation.
- **Risks:** Duplicate include of `<string.h>` (minor hygiene); permissive parsing with silent numeric coercions can hide invalid inputs.
- **Study notes:** Delimiters include `, : ; =`; bare key implies boolean `1`.

## `sources/graphics/mesa/src/vulkan/overlay-layer/overlay_params.h`
- **Purpose:** Defines overlay config schema, enabled-stat enum, and parser API.
- **Important symbols/config:** `OVERLAY_PARAMS` macro list (drives enum/name/parser expansion), `overlay_param_enabled`, `overlay_params` struct fields.
- **Dependencies:** Shared by C/C++ (`extern "C"` guard), consumed by parser and overlay runtime.
- **Integration role:** Single source of truth for supported counters/options.
- **Risks:** Macro-driven pattern requires synchronized handling across parser/UI/logging; adding params incorrectly can create partial feature wiring.
- **Study notes:** Custom params include `fps_sampling_period`, `output_file`, `position`, `no_display`, `control`, `help`; enabled array indexed by generated enum.

