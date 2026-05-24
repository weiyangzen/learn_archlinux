# Research: sources/gaming/mangohud/src/gpu_metrics_util.h

Source group: `group-017901-206a94eb8aca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/mangohud/src/gpu_fdinfo.cpp`
- **Purpose:** Linux GPU metrics collector using `/proc/<pid>/fdinfo` and `/sys/class/hwmon` for load, process VRAM, power, clocks, temps, fan, throttling.
- **Key symbols/config:** `GPU_fdinfo::find_fd`, `gather_fdinfo_data`, `get_gpu_load`, `get_power_usage`, `find_i915_gt_dir`, `find_xe_gt_dir`, `init_kgsl`; sampling cadence tied to `METRICS_UPDATE_PERIOD_MS`.
- **Dependencies/integration:** Uses `ghc::filesystem`, `spdlog`, Mesa `os_time_get_nano`, optional `HUDElements.g_gamescopePid`; populates `gpu_metrics` consumed by overlay/HUD.
- **Risks/study notes:** Many `std::stoull/stoi` calls on kernel text can throw; periodic fd re-scan hides stale fd issues; `find_xe_gt_dir()` initializes `has_rcs=true` (likely logic bug); `copy_metrics()` in header has no lock, so threading review is important.

### `sources/gaming/mangohud/src/gpu_fdinfo.h`
- **Purpose:** Declares GPU fdinfo backend state, sensor streams, thread lifecycle, and metric getters.
- **Key symbols/config:** `hwmon_sensor`, `GPU_throttle_status` bitmask, constructor module switch (`i915`, `xe`, `amdgpu`, `msm_drm`, `panfrost`, `panthor`), hwmon regex maps.
- **Dependencies/integration:** Depends on `gpu_metrics_util.h`, filesystem/spdlog/regex/threading; instantiated by GPU abstraction layer.
- **Risks/study notes:** Constructor does heavy I/O + starts thread; `copy_metrics()` returns shared state without mutex; module naming (`msm_dpu` vs `msm_drm`) should be verified for consistency.

### `sources/gaming/mangohud/src/gpu_metrics_util.h`
- **Purpose:** Shared GPU metric container, polling constants, aggregation macros, and throttling history helper.
- **Key symbols/config:** `struct gpu_metrics`, `METRICS_UPDATE_PERIOD_MS=500`, `METRICS_POLLING_PERIOD_MS=25`, averaging/max macros, `class Throttling`.
- **Dependencies/integration:** Used by vendor backends (`NVIDIA`, `GPU_fdinfo`, likely AMD paths) and HUD rendering.
- **Risks/study notes:** `Throttling::update()` erases front each sample (`O(n)`); macro-heavy style hides side effects; verify default constructor values vs UI expectations (`-1` vs `0` semantics).

### `sources/gaming/mangohud/src/hud_elements.cpp`
- **Purpose:** Main HUD UI rendering implementation (metrics rows, graphs, colorspace conversion, feature widgets).
- **Key symbols/config:** `HudElements::*` render methods, `sort_elements`, `legacy_elements`, `convert_colors`, `format_units`, graph/fps/fan/temp/power display branches controlled by `overlay_params`.
- **Dependencies/integration:** Heavy integration with ImGui/ImPlot, global `HUDElements`, `gpus`, CPU/memory/io/network modules, logging/fps metrics/ftrace/fex.
- **Risks/study notes:** Very stateful monolith with many globals; several divisions can hit zero (`fps`, `powerUsage`); `format_units` loop boundary deserves review; good candidate for extracting smaller components by metric domain.

### `sources/gaming/mangohud/src/hud_elements.h`
- **Purpose:** Public HUD state + function registry interface for all drawable elements.
- **Key symbols/config:** `HudElements` singleton fields (`ordered_functions`, `exec_list`, `display_server`, `colors`, `presentModes`), many static draw functions.
- **Dependencies/integration:** Central bridge between parsed config, live stats, and renderer.
- **Risks/study notes:** Large mutable public surface with little synchronization; behavior depends on global singleton discipline rather than strict ownership.

### `sources/gaming/mangohud/src/imgui_utils.h`
- **Purpose:** Helper wrappers for creating/saving/restoring ImGui (+ optional ImPlot) contexts.
- **Key symbols/config:** `imgui_contexts`, `create_imgui_contexts`, `destroy_imgui_contexts`, `get_current_imgui_contexts`, `make_imgui_contexts_current`.
- **Dependencies/integration:** Used where MangoHud needs context switching across threads/surfaces.
- **Risks/study notes:** Compile-time gating uses `IMPLOT_API`; ensure it matches build defines on all targets.

### `sources/gaming/mangohud/src/iostats.cpp`
- **Purpose:** Reads `/proc/<pid>/io` and computes per-second read/write throughput in MiB/s.
- **Key symbols/config:** `getIoStats(iostats&)`, `g_io_stats`, `HUDElements.g_gamescopePid` fallback to `self`.
- **Dependencies/integration:** Used by overlay update loop; rendered by `HudElements::io_stats`.
- **Risks/study notes:** No explicit handling for counter wrap or permission denials beyond logging; first sample has undefined diff until `last_update` set.

### `sources/gaming/mangohud/src/iostats.h`
- **Purpose:** Defines IO stats state model and public updater API.
- **Key symbols/config:** `struct iostats` with `curr/prev/diff/per_second` and `last_update`.
- **Dependencies/integration:** Shared by overlay and HUD.
- **Risks/study notes:** Plain struct/global design is simple but thread-safety depends on caller discipline.

### `sources/gaming/mangohud/src/keybinds.cpp`
- **Purpose:** Polls input combos and applies runtime actions (toggle HUD/logging/preset/FPS limiter/reload/upload/reset metrics).
- **Key symbols/config:** `check_keybinds`, debounce windows (`100ms` poll gate, `400ms` key delay), globals for last-press timestamps.
- **Dependencies/integration:** Uses `keys_are_pressed`, `overlay_params`, `logger`, `fps_limiter`, config parser.
- **Risks/study notes:** Shared timestamp reuse (`last_f12_press`) couples unrelated actions; repeated polling can miss short combos under load.

### `sources/gaming/mangohud/src/keybinds.h`
- **Purpose:** Cross-platform key state helper (`X11`, `Wayland`, Windows).
- **Key symbols/config:** `keys_are_pressed(const std::vector<KeySym>&)` with backend-specific implementations.
- **Dependencies/integration:** Called from keybind poller and potentially other hotkey consumers.
- **Risks/study notes:** Backend fallbacks differ (Wayland then X11); keycode translation edge cases on X11 should be tested with non-US layouts.

### `sources/gaming/mangohud/src/logging.cpp`
- **Purpose:** Runtime frame/metric logging, CSV output, summary generation, optional upload helpers.
- **Key symbols/config:** `Logger` methods (`start_logging`, `stop_logging`, `try_log`, `writeToFile`, `calculate_benchmark_data`), `writeSummary`, `exec`, upload helpers.
- **Dependencies/integration:** Tied to overlay update cadence and `currentLogData`; uses fps metrics module for percentile summaries.
- **Risks/study notes:** Command execution/upload path is shell-based; threading model has suspicious `log_thread` shadowing/global use; file IO and global state synchronization need audit.

### `sources/gaming/mangohud/src/logging.h`
- **Purpose:** Declares logging data model and `Logger` API.
- **Key symbols/config:** `logData`, `Logger` lifecycle controls, validation CV, globals (`logger`, `currentLogData`, `fps`, `frametime`).
- **Dependencies/integration:** Consumed by overlay/hud benchmarking and upload flows.
- **Risks/study notes:** Many extern globals increase coupling; ownership/lifetime of logging state is distributed.

### `sources/gaming/mangohud/src/mangohud.json.in`
- **Purpose:** Vulkan implicit layer manifest template for MangoHud.
- **Key symbols/config:** Layer name, `library_path`, `vkGetInstanceProcAddr`/`vkGetDeviceProcAddr`, env toggles `MANGOHUD`/`DISABLE_MANGOHUD`.
- **Dependencies/integration:** Materialized by Meson `configure_file` into `.../implicit_layer.d`.
- **Risks/study notes:** Path correctness (`@ld_libdir_mangohud_abs@`) is critical for runtime discovery.

### `sources/gaming/mangohud/src/mangohud.version`
- **Purpose:** Linker version script controlling symbol exports.
- **Key symbols/config:** Exports Vulkan entrypoints, GL/EGL hooks, `dlsym` helpers; hides everything else (`local: *`).
- **Dependencies/integration:** Applied via linker args in Meson.
- **Risks/study notes:** Export list must track hook surface changes; missing exports break injection.

### `sources/gaming/mangohud/src/memory.cpp`
- **Purpose:** Reads system/process memory and RAM temperature telemetry.
- **Key symbols/config:** `update_meminfo`, `update_mem_temp`, `update_procmem`; globals `memused`, `swapused`, `proc_mem_*`.
- **Dependencies/integration:** Called by overlay updater; displayed by RAM/procmem HUD elements and logger.
- **Risks/study notes:** Parsing assumes stable procfs formats; temp sensor detection is hardcoded (`spd5118`) and may miss platforms.

### `sources/gaming/mangohud/src/memory.h`
- **Purpose:** Declares memory telemetry globals and update functions.
- **Key symbols/config:** extern metric globals + three updater APIs.
- **Dependencies/integration:** Shared across overlay and HUD.
- **Risks/study notes:** Global mutable state implies race risk if update/render scheduling changes.

### `sources/gaming/mangohud/src/meson.build`
- **Purpose:** Core build orchestration for MangoHud libraries, shaders, optional features, and installed artifacts.
- **Key symbols/config:** `pre_args` feature flags (`HAVE_X11`, `HAVE_WAYLAND`, `HAVE_NVML`, etc.), `vklayer_files`, shared/static lib targets, configured manifest/scripts.
- **Dependencies/integration:** Governs compile/link composition for Vulkan layer, OpenGL shim, mangoapp, mangohudctl.
- **Risks/study notes:** Large option matrix can create fragile combinations; version-script + hidden visibility make ABI debugging sensitive.

### `sources/gaming/mangohud/src/net.cpp`
- **Purpose:** Enumerates network interfaces and computes TX/RX throughput.
- **Key symbols/config:** `Net::Net`, `Net::update`, `calculateThroughput`, `safe_stoll`; config-driven interface selection via `params->network`.
- **Dependencies/integration:** Rendered in `HudElements::network`; updated from overlay periodic loop.
- **Risks/study notes:** First-sample throughput quality depends on `previousTime`; counter reset/negative deltas are not explicitly clamped.

### `sources/gaming/mangohud/src/net.h`
- **Purpose:** Network telemetry class definition and constants.
- **Key symbols/config:** `NETDIR`, `TXFILE`, `RXFILE`, `networkInterface` fields with byte counters/Bps.
- **Dependencies/integration:** Uses filesystem + file utilities; owned by `HUDElements`.
- **Risks/study notes:** `extern std::unique_ptr<Net> net;` coexists with `HUDElements.net`; verify no stale duplicate ownership paths.

### `sources/gaming/mangohud/src/notify.cpp`
- **Purpose:** Inotify-based live config reload worker.
- **Key symbols/config:** `start_notifier`, `stop_notifier`, worker `fileChanged` reacting to `IN_MODIFY`/`IN_DELETE_SELF`.
- **Dependencies/integration:** Calls `parse_overlay_config`, updates shared `overlay_params`.
- **Risks/study notes:** `quit` is non-atomic; nonblocking `read` error paths are minimal; replace-on-save editors handled via short sleep and re-watch logic.

### `sources/gaming/mangohud/src/notify.h`
- **Purpose:** Declares notifier thread state and start/stop APIs.
- **Key symbols/config:** `notify_thread { fd, wd, params, quit, mutex, thread }`.
- **Dependencies/integration:** Used by config subsystem.
- **Risks/study notes:** Thread coordination is manual and lightly synchronized.

### `sources/gaming/mangohud/src/nvapi.cpp`
- **Purpose:** Windows NVAPI probe/sample path (currently minimal and partially stub-like).
- **Key symbols/config:** `checkNVAPI`, `nvapi_util`, dynamic lookup via `nvapi_QueryInterface` magic IDs.
- **Dependencies/integration:** Windows-only; intended GPU usage extraction.
- **Risks/study notes:** Contains correctness issues (bool return with `2`, duplicated NULL check, local `gpuHandles` shadowing, no cleanup); appears non-primary compared to NVML/XNVCTRL path.

### `sources/gaming/mangohud/src/nvidia.cpp`
- **Purpose:** NVIDIA backend collecting metrics via NVML and/or XNVCtrl, with background sampling and throttling state.
- **Key symbols/config:** `NVIDIA::get_instant_metrics_nvml`, `get_instant_metrics_xnvctrl`, `get_samples_and_copy`, `find_nv_x11`.
- **Dependencies/integration:** Feeds `gpu_metrics` used by HUD/logger; integrates with `Throttling` history and gamescope PID override.
- **Risks/study notes:** Multi-backend fallback is robust but complex; thread synchronization and API failure fallbacks should be stress-tested on mixed driver setups.

### `sources/gaming/mangohud/src/nvidia.h`
- **Purpose:** Declares NVIDIA backend class and optional NVML/XNVCTRL helpers.
- **Key symbols/config:** `throttling`, `copy_metrics`, PID-aware `get_proc_vram`, pause/resume thread controls.
- **Dependencies/integration:** Part of GPU abstraction; compile-time feature gates by `HAVE_NVML`/`HAVE_XNVCTRL`.
- **Risks/study notes:** Conditional compilation makes behavior highly build-dependent; verify metric fields initialized on all branches.

### `sources/gaming/mangohud/src/overlay.cpp`
- **Purpose:** Core runtime orchestrator: logging init, periodic metric updates, frametime tracking, ImGui rendering, positioning, benchmark panel.
- **Key symbols/config:** `update_hud_info_with_frametime`, `update_hw_info`, `render_imgui`, `position_layer`, `hw_info_updater` thread, many globals (`graph_data`, `frametime_data`, `benchmark`).
- **Dependencies/integration:** Central integration point for CPU/GPU/memory/net/io/logging/fpsmetrics/ftrace/fex/hud elements.
- **Risks/study notes:** High global-state coupling + multi-thread interactions; update scheduling can drop work (`try_to_lock` path); fan/proton helper paths merit targeted bug review.

### `sources/gaming/mangohud/src/overlay.frag`
- **Purpose:** Fragment shader for HUD draw pass.
- **Key symbols/config:** Outputs `fColor = vertexColor * textureAlpha`; samples `sTexture` red channel as alpha.
- **Dependencies/integration:** Built to SPIR-V in Meson and used by Vulkan overlay pipeline.
- **Risks/study notes:** Assumes font/texture format compatible with alpha-in-red convention.

### `sources/gaming/mangohud/src/overlay.h`
- **Purpose:** Public overlay types, globals, and API declarations.
- **Key symbols/config:** `swapchain_stats`, `EngineTypes`, `benchmark_stats`, `engine_name()` mapping and option-dependent label behavior.
- **Dependencies/integration:** Shared header tying renderer, HUD, logging, config, and control socket functions.
- **Risks/study notes:** Many extern globals and mutable config toggles in helper functions increase hidden side effects.

### `sources/gaming/mangohud/src/overlay.vert`
- **Purpose:** Vertex shader for HUD draw pass.
- **Key symbols/config:** Push constants `uScale/uTranslate`; transforms 2D vertices to clip space and forwards UV/color.
- **Dependencies/integration:** Paired with `overlay.frag` in compiled shader targets.
- **Risks/study notes:** Minimal risk; verify push-constant layout matches pipeline definitions.

