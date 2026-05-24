# Research: sources/graphics/mesa/src/vulkan/anti-lag-layer/VkLayer_MESA_anti_lag.json.in

Source group: `group-021822-c1551444643b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/vulkan/anti-lag-layer/VkLayer_MESA_anti_lag.json.in`
- **Purpose:** Vulkan implicit-layer manifest template for `VK_LAYER_MESA_anti_lag`, advertising an open-source `VK_AMD_anti_lag` implementation.
- **Important symbols/config:**  
  - Layer name/type: `VK_LAYER_MESA_anti_lag`, `GLOBAL`.  
  - Entry negotiation: `vkNegotiateLoaderLayerInterfaceVersion -> anti_lag_NegotiateLoaderLayerInterfaceVersion`.  
  - Exposed device extension: `VK_AMD_anti_lag` with entrypoint `vkAntiLagUpdateAMD`.  
  - Build-time substitution: `@library_path@`.
  - Env toggles: `ENABLE_LAYER_MESA_ANTI_LAG=1`, `DISABLE_LAYER_MESA_ANTI_LAG=1`.
- **Dependencies:** Vulkan loader implicit-layer mechanism and the shared library built from this directory.
- **Integration role:** Loader discovery surface; without this manifest, hooks in C files are not reachable.
- **Risks:** Manifest `api_version`/entrypoints can drift from compiled implementation; incorrect `library_path` breaks loading.
- **Study notes:** Compare generated install JSON vs `_dev.json` from Meson to understand runtime vs dev wiring.

### `sources/graphics/mesa/src/vulkan/anti-lag-layer/anti_lag_layer.c`
- **Purpose:** Runtime anti-lag logic and hooked queue/present/update implementations; computes and imposes CPU-side frame delay based on measured submit-to-GPU-start latency.
- **Important symbols/config:**  
  - Core flow: `anti_lag_AntiLagUpdateAMD`, `get_wait_time`, `evaluate_frame`, `begin_next_frame`, `anti_lag_disable`.  
  - Submit hooks: `anti_lag_QueueSubmit`, `anti_lag_QueueSubmit2`, `anti_lag_QueueSubmit2KHR`.  
  - Queue sensitivity marker: `anti_lag_QueuePresentKHR` sets `latency_sensitive`.  
  - Target: `TARGET_DELAY = 4ms`; safety reset if imposed delay exceeds `100ms`.  
  - Calibration: `GetCalibratedTimestampsKHR`, moving-average `delta`, periodic recalibration.
- **Dependencies:** `ringbuffer.h`, Mesa util mutex/atomics/time helpers, Vulkan query pools, command buffers, timeline semaphores, allocator helpers (`vk_multialloc`, `vk_free`).
- **Integration role:** Device-level hook executor called via function-pointer indirection from interface layer; consumes contexts initialized in `anti_lag_layer_interface.c`.
- **Risks:**  
  - Concurrency complexity (global/device mutex + per-ringbuffer locks) is sensitive to lock ordering and reentrancy assumptions.  
  - Algorithm uses global min-delay across marked queues; comments already acknowledge multi-queue inference limitations.  
  - Many `assert`-guarded invariants; release builds may mask logic regressions until behavior degrades.
- **Study notes:** Trace one frame lifecycle (`INPUT -> SUBMIT -> PRESENT -> INVALID`) and one query lifecycle (alloc, submit, readback, optional half-pool reset, free).

### `sources/graphics/mesa/src/vulkan/anti-lag-layer/anti_lag_layer.h`
- **Purpose:** Shared types/constants/API declarations for anti-lag runtime and layer interface.
- **Important symbols/config:**  
  - Capacity constants: `MAX_FRAMES=8`, `MAX_QUERIES=256`.  
  - State model: `enum frame_state` (`INVALID/INPUT/SUBMIT/PRESENT`).  
  - Context structs: `frame`, `query`, `queue_context`, `device_context` (includes dispatch table and calibration state).  
  - Exported hooks: submit variants, present, anti-lag update, loader negotiation.
- **Dependencies:** Vulkan core/layer headers, Mesa mutex utilities, local ringbuffer macros.
- **Integration role:** Contract between hook-dispatch setup (`interface.c`) and runtime logic (`anti_lag_layer.c`).
- **Risks:** Fixed-size per-frame submission counter is `uint8_t`; high submit counts per frame are intentionally capped but require consistent guard handling.
- **Study notes:** Dispatch table fields are the authoritative list of device functions this layer depends on.

### `sources/graphics/mesa/src/vulkan/anti-lag-layer/anti_lag_layer_interface.c`
- **Purpose:** Vulkan layer plumbing: instance/device creation interception, capability checks, extension/feature exposure, function-pointer hooking, per-device/queue context setup and teardown.
- **Important symbols/config:**  
  - Object maps: `instance_list`, `device_list`, keyed by loader-dispatchable handle first word (`object_to_key`).  
  - Enable decision: `should_enable_layer` requires app-requested anti-lag and that underlying driver does **not** already expose it.  
  - Capability gate: `is_anti_lag_supported` checks timestamp support, calibrated timestamps, timeline semaphores, host query reset, required time domains.  
  - Hook maps: `instance_funcptr_map`, `device_funcptr_map`; negotiated via `anti_lag_NegotiateLoaderLayerInterfaceVersion`.
  - Queue init: creates command/query pools, timeline semaphore, pre-recorded timestamp command buffers for all `MAX_QUERIES`.
- **Dependencies:** Vulkan loader link-info structs, Mesa alloc/util macros, `anti_lag_layer.h` runtime contracts.
- **Integration role:** Bridge between Vulkan loader and runtime algorithm; injects needed extensions/features at device creation and returns wrapped proc addresses.
- **Risks:**  
  - `anti_lag_DestroyDevice` asserts `data && data->ctx`; if layer was not enabled (`ctx==NULL` path exists), this assertion path looks inconsistent and may be brittle.  
  - Temporarily mutating app-provided feature structs in-place (then restoring) relies on strict non-concurrent assumptions during `vkCreateDevice`.  
  - Extension auto-injection logic is complex and easy to regress when Vulkan feature/extension matrix changes.
- **Study notes:** Read `anti_lag_CreateDevice` as the central orchestration path; most policy and compatibility handling lives there.

### `sources/graphics/mesa/src/vulkan/anti-lag-layer/meson.build`
- **Purpose:** Build/install recipe for the anti-lag Vulkan layer shared library and manifests.
- **Important symbols/config:**  
  - Sources: `anti_lag_layer.c`, `anti_lag_layer_interface.c`.  
  - Output lib: `VkLayer_MESA_anti_lag` with hidden symbols and hardening link args (`-Bsymbolic-functions`, `-z,relro`).  
  - Manifest generation: installed implicit-layer JSON with runtime SONAME path and a `_dev.json` using full build path.
  - Dev env: appends `VK_ADD_IMPLICIT_LAYER_PATH` to build dir.
- **Dependencies:** Mesa Vulkan util deps (`idep_vulkan_util`, `idep_mesautil`) and include dirs.
- **Integration role:** Ensures loader-visible metadata and binary are produced coherently for both install and in-tree development.
- **Risks:** If `library_path` assumptions differ across platforms/packaging, layer discovery can fail.
- **Study notes:** `_dev.json` + `VK_ADD_IMPLICIT_LAYER_PATH` is the quickest local test path without full install.

### `sources/graphics/mesa/src/vulkan/anti-lag-layer/ringbuffer.h`
- **Purpose:** Small macro-based fixed-capacity ringbuffer utility with optional mutex helpers, used for frames and per-queue query tracking.
- **Important symbols/config:**  
  - Declaration macro: `RINGBUFFER_DECLARE(name, type, N)`.  
  - Ops: `ringbuffer_init/alloc/free/first/last/next/index` and lock helpers.  
  - Invariant helper: `__ringbuffer_add_wrap` updates head/size with asserts.
- **Dependencies:** `util/macros.h`, `simple_mtx_t` from including translation units.
- **Integration role:** Core data structure for anti-lag state machines; correctness of frame/query recycling depends on FIFO semantics here.
- **Risks:**  
  - Macro API assumes caller discipline (e.g., `ringbuffer_free` only on tail element).  
  - No internal emptiness checks in `first/last`; misuse can produce invalid access.  
  - Locking is external/policy-based, so race safety depends entirely on call-site conventions.
- **Study notes:** Treat as intrusive queue over preallocated arrays; design avoids allocation overhead in hot paths.

