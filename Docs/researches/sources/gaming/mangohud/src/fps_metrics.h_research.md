# Research: sources/gaming/mangohud/src/fps_metrics.h

Source group: `group-017900-c0de535f9c92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/mangohud/src/forkawesome.h`
- **Purpose:** Generated asset header embedding `forkawesome-webfont.ttf` as a compile-time string blob.
- **Important symbols/config:** `static const char forkawesome_compressed_data_base85[214910+1]`; `#pragma once`; comment indicates export via `binary_to_compressed_c.cpp`.
- **Dependencies:** Depends on a matching runtime/base85 decompression path elsewhere; this file itself has no includes.
- **Integration role:** Removes runtime file dependency for icon font loading by shipping the font bytes in the binary.
- **Risks:** Very large header increases compile/object size; because data is `static` in a header, including it in multiple translation units can duplicate storage.
- **Study notes:** Confirm where decompression occurs and whether this header is included in exactly one TU to avoid bloat.

### `sources/gaming/mangohud/src/fps_limiter.h`
- **Purpose:** Frame pacing helper that sleeps to enforce configured FPS caps.
- **Important symbols/config:** `fpsLimiter` with `target`, `overhead`, `fps_limits_idx`; methods `limit()`, `next_limit()`, `current_limit()`, `calc_sleep()`, `do_sleep()`.
- **Dependencies:** `overlay_params` (`get_params()->fps_limit`), Mesa `os_time_get_nano()`, `std::thread`/`std::chrono` APIs, `SPDLOG_DEBUG`.
- **Integration role:** Used at an “early” or “late” call site (`use_early`) to apply timing control per frame.
- **Risks:** Header relies on transitive includes for `std::this_thread`, `std::chrono`, and logging macro; fragile if include order changes. `current_limit()` returns `int` from float source (precision truncation). Timing formula should be validated for intended stage semantics.
- **Study notes:** Trace call order of `limit(is_early)` in render loop and verify `frame_start - frame_end` matches intended “work” interval.

### `sources/gaming/mangohud/src/fps_metrics.h`
- **Purpose:** Collects frametimes and computes metrics (AVG + configured percentile-like values), optionally on a worker thread.
- **Important symbols/config:** `metric_t`; `fpsMetrics` state (`frametimes`, `metrics`, `max_size=10000`); methods `update()`, `update_thread()`, `reset_metrics()`, `copy_metrics()`, `calculate()`.
- **Dependencies:** STL threading/synchronization/algorithms, Mesa time include, `spdlog`.
- **Integration role:** Backing store for overlay FPS statistics via global `std::unique_ptr<fpsMetrics> fpsmetrics`.
- **Risks:** Concurrency hygiene is weak: `resetting/run/terminate/thread_init` are non-atomic and not consistently synchronized; `reset_metrics()` busy-spins (`while (run){}`); potential percentile index underflow for very small sample sizes (`val * size - 1`).
- **Study notes:** Check expected metric input format (`AVG`, `"0.1"`, `"0.97"`, etc.) and validate percentile math against desired “1% low / 0.1% low” interpretation.

### `sources/gaming/mangohud/src/ftrace.cpp`
- **Purpose:** Runtime ftrace consumer: reads `/sys/kernel/tracing/trace_pipe`, parses tracepoint lines, accumulates values for plots/labels.
- **Important symbols/config:** `FTrace::ftrace_thread()`, `handle_ftrace_entry()`, `get_field_value()`, `update()`, `get_plot_values()`, global `FTrace::object`.
- **Dependencies:** Linux tracing FS + `open/read/poll/close`, `string_utils::str_tokenize`, `overlay_params::ftrace_options`, `spdlog`, Mesa `UNREACHABLE`.
- **Integration role:** Provides tracepoint-driven HUD data (histograms, line graphs, labels) under `HAVE_FTRACE`.
- **Risks:** Field parser is best-effort text parsing; may break on unusual trace formats. Numeric parse uses `strtoull(..., 16)`, which can misinterpret plain decimal fields. Thread stop is polling-based (up to ~500ms shutdown latency).
- **Study notes:** Verify configured tracepoint field formats and whether base-16 parsing is intentional for your trace sources.

### `sources/gaming/mangohud/src/ftrace.h`
- **Purpose:** FTrace interface/types for tracepoint collection and visualization buffers.
- **Important symbols/config:** `TracepointType`, `Tracepoint` (`PLOT_DATA_CAPACITY=200`, plot range/value storage), class `FTrace` and global `object`.
- **Dependencies:** `HAVE_FTRACE`, STL containers/threading, `overlay_params`.
- **Integration role:** Defines the data model shared by collector thread and renderer (`get_plot_values` callback style).
- **Risks:** `CollectionValue::f` is `float`; long-running high-rate counts/sums can lose precision. `unordered_map<shared_ptr<Tracepoint>, ...>` identity depends on pointer instance stability.
- **Study notes:** Check plot capacity/range update cadence against desired smoothing and time window length.

### `sources/gaming/mangohud/src/gpu.cpp`
- **Purpose:** Discovers DRM render nodes, maps them to drivers/PCI IDs, builds GPU objects, and resolves active/selected GPUs.
- **Important symbols/config:** `GPUS::GPUS(...)`, `get_driver()`, `get_pci_device_address()`, `GPU::gpu_text()`, `GPU::vram_text()`, global `std::unique_ptr<GPUS> gpus`.
- **Dependencies:** `ghc::filesystem`, `/sys/class/drm` and `/sys/bus/pci` layout, `read_line`, `overlay_params`, logging.
- **Integration role:** Central GPU inventory/selection bootstrap for all GPU metric providers.
- **Risks:** `idx++` only advances in one branch (`gpu_list.size() == 1`), so active-flag behavior for other cases is non-obvious. `std::all_of(..., ::isdigit)` should ideally cast to `unsigned char`. FS canonical/symlink ops can throw if sysfs state is unexpected.
- **Study notes:** Compare `is_active` usage vs `selected_gpus()` usage; selection paths are not identical and can diverge in logs/UI behavior.

### `sources/gaming/mangohud/src/gpu.h`
- **Purpose:** GPU abstraction over backend providers (NVIDIA/AMDGPU/fdinfo) plus multi-GPU selection utilities.
- **Important symbols/config:** `class GPU` (`nvidia`, `amdgpu`, `fdinfo`, `get_metrics()`, `pause()/resume()`, `throttling()`), `class GPUS` (`active_gpu()`, `selected_gpus()`, `get_metrics()`), supported driver list.
- **Dependencies:** Vendor-specific backends (`amdgpu.h`, `nvidia.h`, `gpu_fdinfo.h`), `overlay_params`, optional NVML (`HAVE_NVML`).
- **Integration role:** Uniform API layer consumed by overlay code for metrics and throttling updates.
- **Risks:** `get_metrics()` overwrites `metrics` if multiple providers are ever non-null; safe today only if provider exclusivity holds. `active_gpu()` reads without lock while other methods lock; likely fine if topology is immutable post-init.
- **Study notes:** Confirm backend exclusivity assumptions per driver and whether fdinfo should ever merge with vendor metrics instead of replacing them.

