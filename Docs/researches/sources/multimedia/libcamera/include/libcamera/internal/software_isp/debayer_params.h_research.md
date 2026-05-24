# Research: sources/multimedia/libcamera/include/libcamera/internal/software_isp/debayer_params.h

Source group: `group-025363-5ff3f04f5088`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/libcamera/include/libcamera/internal/software_isp/benchmark.h`

- **Purpose**: Declares a tiny built-in frame-time benchmark utility for software ISP paths.
- **Important symbols/config**:
  - `Benchmark(const CameraManager &, const std::string &name)`: constructor likely gates benchmarking based on runtime/global context.
  - `startFrame()` / `finishFrame()`: per-frame timing boundaries.
  - Internal measurement policy: skip first `30` frames, then measure `30` (`skipBeforeMeasure_`, `framesToMeasure_`).
  - Accumulators: `encounteredFrames_`, `frameProcessTime_`, `frameStartTime_`, `measure_`.
- **Dependencies**: `CameraManager` (forward-declared), `timespec`, `std::string`, fixed-width integer types.
- **Integration role**: Reused by CPU software ISP components (e.g., stats path includes `benchmark.h`) to produce lightweight timing data without external profiler dependency.
- **Risks/notes**:
  - Hard-coded warmup/measurement windows may not fit all workloads.
  - Header exposes no thread-safety contract; callers should assume per-instance serialized use unless implementation proves otherwise.
  - Timing source is `timespec`-based; resolution/clock source behavior depends on implementation in `.cpp`.

---

### `sources/multimedia/libcamera/include/libcamera/internal/software_isp/debayer_params.h`

- **Purpose**: Defines shared parameter bundle used by debayer/software ISP processing.
- **Important symbols/config**:
  - `struct DebayerParams` fields and defaults:
    - `combinedMatrix`: identity `3x3` color matrix (`Matrix<float,3,3>`).
    - `blackLevel`: `{0,0,0}`.
    - `gamma`: `1.0`.
    - `contrastExp`: `1.0`.
    - `gains`: `{1,1,1}`.
- **Dependencies**: internal math/vector types: `matrix.h`, `vector.h` (`RGB<T>`).
- **Integration role**: Central state object for color/tonal transforms; in `SoftwareIsp`, a `SharedMemObject<DebayerParams>` exists, indicating cross-component/process sharing (likely with IPA/debayer worker path).
- **Risks/notes**:
  - Float defaults are neutral/no-op style, good for safe startup.
  - No validation/clamping in struct itself; enforcement must happen at writers (IPA/control handling).

---

### `sources/multimedia/libcamera/include/libcamera/internal/software_isp/meson.build`

- **Purpose**: Registers software ISP internal headers into libcamera internal header set.
- **Important symbols/config**:
  - Adds: `benchmark.h`, `debayer_params.h`, `software_isp.h`, `swisp_stats.h`, `swstats_cpu.h`.
- **Dependencies**: Meson variable `libcamera_internal_headers`.
- **Integration role**: Build-system visibility/export for internal compilation units; ensures these interfaces are available to relevant libcamera internals.
- **Risks/notes**:
  - Missing a header here can cause subtle include/build breakage in downstream internal targets.

---

### `sources/multimedia/libcamera/include/libcamera/internal/software_isp/software_isp.h`

- **Purpose**: Main class declaration for the software ISP pipeline coordinator.
- **Important symbols/config**:
  - Class: `SoftwareIsp : public Object`.
  - Lifecycle/config APIs: `isValid()`, `formats()`, `sizes()`, `strideAndFrameSize()`, `configure()`, `start()`, `stop()`.
  - Buffer/request flow: `queueRequest()`, `queueBuffers()`, `process()`, `exportBuffers()`.
  - Stats/metadata hooks: `processStats()`, signals `ispStatsReady`, `metadataReady`, `setSensorControls`.
  - Cross-thread + processing state:
    - `std::unique_ptr<Debayer> debayer_`
    - `Thread ispWorkerThread_`
    - `SharedMemObject<DebayerParams> sharedParams_` + local `debayerParams_`
    - `DmaBufAllocator dmaHeap_`
    - `std::unique_ptr<ipa::soft::IPAProxySoft> ipa_`
    - input/output buffer deques.
- **Dependencies**:
  - libcamera base object/signal/thread/log APIs.
  - IPA soft interface/proxy.
  - Camera sensor/pipeline handler, DMA-buf allocator, shared memory object.
- **Integration role**: Bridge between pipeline handler/sensor controls, IPA decisioning, debayer processing, and buffer I/O signaling. This is the orchestration point for software ISP frame flow.
- **Risks/notes**:
  - Multiple async boundaries (signals + worker thread + queued buffers) imply ordering/race sensitivity.
  - `loadConfiguration()` is currently stubbed (`return 0`), so external config-file loading is intentionally not active.
  - Correct synchronization between `sharedParams_` and active processing is critical but not visible in header.

---

### `sources/multimedia/libcamera/include/libcamera/internal/software_isp/swisp_stats.h`

- **Purpose**: Defines statistics payload format exchanged between software ISP and software IPA.
- **Important symbols/config**:
  - `struct SwIspStats`:
    - `bool valid`
    - `RGB<uint64_t> sum_` (channel sums)
    - `kYHistogramSize = 64`
    - `Histogram = std::array<uint32_t, 64>`
    - `Histogram yHistogram`
  - Comment explicitly states arithmetic overflow is unchecked and wraps.
- **Dependencies**: `<array>`, fixed-width integer types, internal `RGB` vector type.
- **Integration role**: Shared schema for stats generation/consumption, likely serialized via shared memory FD in stats engine.
- **Risks/notes**:
  - Wraparound behavior can silently bias long-running/high-intensity accumulations.
  - ABI/layout stability matters if shared across components/process boundaries.

---

### `sources/multimedia/libcamera/include/libcamera/internal/software_isp/swstats_cpu.h`

- **Purpose**: Declares CPU implementation of software ISP statistics extraction from Bayer input.
- **Important symbols/config**:
  - Class `SwStatsCpu`.
  - Frame cadence control: `kStatPerNumFrames = 4` (stats every 4th frame due to exposure-delay comments).
  - Public API: `configure()`, `setWindow()`, `startFrame()`, `finishFrame()`, `processFrame()`, `isValid()`, `getStatsFD()`, `patternSize()`.
  - Inline hot-path functions `processLine0()` / `processLine2()`:
    - Skip unless `frame % 4 == 0`.
    - Window clipping + vertical subsample via `ySkipMask_`.
    - Dispatch through function pointers `stats0_` / `stats2_`.
  - Format-specific handlers:
    - `statsBGGR8Line0`, `statsBGGR10Line0`, `statsBGGR12Line0`, `statsBGGR10PLine0`, `statsGBRG10PLine0`.
  - Shared output: `SharedMemObject<SwIspStats> sharedStats_`.
  - Emits `Signal<uint32_t, uint32_t> statsReady`.
  - Includes `Benchmark bench_` for performance measurement.
- **Dependencies**:
  - `FrameBuffer`, `MappedFrameBuffer`, geometry types.
  - `BayerFormat`, shared memory wrapper, `SwIspStats`.
  - libcamera signal framework.
- **Integration role**: Produces per-frame/per-buffer luminance and channel statistics for IPA AE/AWB-like control loops, with explicit synchronization via shared memory FD and `statsReady` signal.
- **Risks/notes**:
  - Function-pointer dispatch must be correctly initialized in `configure()`; otherwise runtime faults/incorrect stats are possible.
  - Stats decimation (`every 4 frames`) trades responsiveness for stability/perf; may affect fast-changing lighting behavior.
  - Window and skip-mask logic is performance-friendly but easy to misconfigure for edge crop cases.

