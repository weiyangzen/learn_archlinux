# Research: sources/graphics/mesa/src/vulkan/screenshot-layer/VkLayer_MESA_screenshot.json.in

Source group: `group-021841-ad2a013920b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/vulkan/screenshot-layer/LICENSE.txt`
- **Purpose**: Documents third-party provenance and licensing for code copied/adapted from LunarG VulkanTools into Mesa’s screenshot layer.
- **Important symbols/configuration**: Not code; key legal terms are Apache-2.0 grant, patent clause, redistribution conditions, NOTICE handling.
- **Dependencies**: Legal dependency on preserving Apache license text/attribution when redistributing derivative works.
- **Integration role**: Compliance anchor for mixed-origin layer sources (Mesa template + VulkanTools portions).
- **Risks**: Packaging or downstream forks may violate terms if NOTICE/license text or modification notices are omitted.
- **Study notes**: Track which files originated from VulkanTools and ensure release artifacts include required Apache-2.0 notices.

### `sources/graphics/mesa/src/vulkan/screenshot-layer/README.rst`
- **Purpose**: User/operator guide for building and running `VK_LAYER_MESA_screenshot`.
- **Important symbols/configuration**:  
  - `VK_LOADER_LAYERS_ENABLE=VK_LAYER_MESA_screenshot`  
  - `VK_LAYER_MESA_SCREENSHOT_CONFIG` options: `help`, `log_type`, `output_dir`, `frames`, `region`, `comms`.
  - Socket protocol examples: initial `MesaScreenshotControlVersion/DeviceName/MesaVersion`, client command `:capture=<name.png>;`, optional `region=...`.
- **Dependencies**: Vulkan loader layer enabling; Mesa build with `-Dvulkan-layers=...,screenshot`.
- **Integration role**: External contract for env syntax + socket control behavior used by tooling and users.
- **Risks**: Drift between README protocol/config examples and actual parser behavior can break automation.
- **Study notes**: Cross-check docs vs `parse_screenshot_env()` and socket parser in `screenshot.cpp`/`mesa-screenshot-control.py`.

### `sources/graphics/mesa/src/vulkan/screenshot-layer/VkLayer_MESA_screenshot.json.in`
- **Purpose**: Vulkan layer manifest template consumed at build/install time.
- **Important symbols/configuration**:  
  - Layer name: `VK_LAYER_MESA_screenshot`  
  - Type: `GLOBAL`  
  - `library_path` substituted by Meson  
  - `api_version: 1.4.303`, `implementation_version: 1`.
- **Dependencies**: Vulkan loader expects this JSON in explicit layer search paths.
- **Integration role**: Registration point allowing loader to discover and load the shared object.
- **Risks**: Wrong `library_path` or stale API/version metadata prevents layer loading.
- **Study notes**: Validate installed manifest path and dev manifest generation in `meson.build`.

### `sources/graphics/mesa/src/vulkan/screenshot-layer/mesa-screenshot-control.py`
- **Purpose**: CLI client for runtime socket control of screenshot capture.
- **Important symbols/configuration**:  
  - `DEFAULT_SERVER_ADDRESS = "\0mesa_screenshot"` (abstract Unix socket).  
  - `MsgParser` protocol tokens `:`, `=`, `;`.  
  - `control()` enforces handshake fields (`MesaScreenshotControlVersion=1`, `DeviceName`, `MesaVersion`) before sending commands.  
  - Command supported: `capture [filename]`, optional `--region`.
- **Dependencies**: Python stdlib (`socket`, `select.epoll`, `argparse`, `time`); layer-side socket protocol compatibility.
- **Integration role**: Out-of-process control path to trigger captures without static frame lists.
- **Risks**: Minimal validation for `--region`/filename beyond protocol format; assumes Linux epoll/AF_UNIX behavior.
- **Study notes**: Compare parser behavior with C-side `process_char()`; protocol version mismatch fails fast.

### `sources/graphics/mesa/src/vulkan/screenshot-layer/meson.build`
- **Purpose**: Build/install rules for screenshot layer library, manifests, and control script.
- **Important symbols/configuration**:  
  - Builds `VkLayer_MESA_screenshot` from `screenshot.cpp` + `screenshot_params.c`.  
  - Links `libpng` and Mesa/Vulkan utility deps.  
  - Installs runtime JSON to `.../vulkan/explicit_layer.d`.  
  - Generates dev JSON with absolute `full_path()`.  
  - `devenv.append('VK_ADD_LAYER_PATH', meson.current_build_dir())`.
- **Dependencies**: Meson/Ninja toolchain, `libpng`, Mesa internal dep variables (`idep_vulkan_util`, etc.).
- **Integration role**: Connects source to deployable Vulkan explicit layer and helper CLI install.
- **Risks**: Dependency mismatch (notably `libpng`) or wrong install dirs can make layer unavailable.
- **Study notes**: Verify dev workflow relies on `VK_ADD_LAYER_PATH`; runtime packaging relies on installed manifest path.

### `sources/graphics/mesa/src/vulkan/screenshot-layer/screenshot.cpp`
- **Purpose**: Core Vulkan layer implementation that intercepts presentation flow and emits PNG screenshots with low frame-time impact.
- **Important symbols/configuration**:  
  - Data models: `instance_data`, `device_data`, `queue_data`, `swapchain_data`.  
  - Hooked Vulkan entrypoints: `Create/DestroyInstance`, `Create/DestroyDevice`, `GetDeviceQueue(2)`, `Create/DestroySwapchainKHR`, `GetSwapchainImagesKHR`, `AcquireNextImageKHR`, `QueuePresentKHR`.  
  - Object map utilities (`map_object/find/unmap`) for dispatch-associated state.  
  - Capture pipeline: image layout transitions + copy/blit (optional 2-step optimal→linear path), CPU map, async PNG encode via `util_queue`.  
  - Socket control path: abstract socket accept/read, parse `capture` + `region` commands.
- **Dependencies**: Vulkan loader interfaces and dispatch tables; Mesa util libs (`hash_table`, `u_queue`, sockets, logging helpers); `libpng`; pthread mutex.
- **Integration role**: Runtime interception layer between app and driver, adding screenshot side effects while preserving present semantics via semaphore chaining.
- **Risks**:  
  - Global/static synchronization/state (`globalLock`, global semaphores, static frame counter) may be fragile with multi-device/queue concurrency.  
  - Manual memory/resource lifetime is complex despite `WriteFileCleanupData`; error paths require scrutiny.  
  - Region and filename inputs come from env/socket; malformed inputs can cause behavior surprises (though some guards exist).  
  - Hash mapping of swapchain images by numeric index key is non-obvious and worth correctness review.
- **Study notes**: Trace `QueuePresentKHR` end-to-end first; then inspect image format fallback logic and semaphore handoff correctness under multiswapchain scenarios.

### `sources/graphics/mesa/src/vulkan/screenshot-layer/screenshot_params.c`
- **Purpose**: Parses `VK_LAYER_MESA_SCREENSHOT_CONFIG`, handles logging, frame-list/range parsing, region parsing, and helper utilities.
- **Important symbols/configuration**:  
  - Global log level `LOG_TYPE`; `LOG()` routing to stdout/stderr.  
  - `parse_screenshot_env()` two-pass parse (first finds `log_type`, second parses all keys).  
  - `parse_frames()` supports individual frames (`/`) plus range (`start-count-interval`) and `all`.  
  - `getRegionFromInput()` validates 4 float percentages and bounds.
- **Dependencies**: `screenshot_params.h`, C stdlib, filesystem dir checks (`opendir`) for `output_dir`, socket header include.
- **Integration role**: Canonical config parser consumed by `screenshot.cpp` during instance creation.
- **Risks**:  
  - `parse_output_dir()` uses `assert(dir)` (hard abort on invalid path).  
  - Parser accepts permissive delimiters and can fail mid-parse with partial state.  
  - `destroy_frame_list()` does not free list object itself (caller expectations must be clear).
- **Study notes**: Validate all user-facing README examples against actual parser edge cases (`/` then `-`, empty segments, invalid floats).

### `sources/graphics/mesa/src/vulkan/screenshot-layer/screenshot_params.h`
- **Purpose**: Public/shared definitions for screenshot layer configuration, logging, frame list, and region types.
- **Important symbols/configuration**:  
  - `SCREENSHOT_PARAMS` macro list defines supported keys (`comms`, `control`, `frames`, `log_type`, `output_dir`, `region`, `help`).  
  - Buffer limits: `LARGE_BUFFER_SIZE=16384`, `STANDARD_BUFFER_SIZE=256`.  
  - Types: `enum LogType`, `struct frame_list`, `struct ImageRegion`, `struct screenshot_params`.
- **Dependencies**: C/C++ compatibility wrapper (`extern "C"`); consumed by both C and C++ translation units.
- **Integration role**: Contract layer between parser (`screenshot_params.c`) and runtime layer logic (`screenshot.cpp`).
- **Risks**: Macro-driven param enum/order coupling can break if edited inconsistently across parser/use sites.
- **Study notes**: Keep macro list and parser handlers synchronized; verify buffer sizes against path/command composition in `screenshot.cpp`.

