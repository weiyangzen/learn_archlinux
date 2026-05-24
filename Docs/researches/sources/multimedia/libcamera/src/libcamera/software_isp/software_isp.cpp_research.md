# Research: sources/multimedia/libcamera/src/libcamera/software_isp/software_isp.cpp

Source group: `group-025458-cc5144409b11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/libcamera/software_isp/TODO.md`
- **Purpose**: Backlog for `software_isp` architectural and feature debt across CPU and GPU paths.
- **Key items**:
  - Stats sharing redesign (current copy-to-shared-memory vs ring-buffered stats buffers + buffer index signaling).
  - Potential removal/refactor of `SwStatsCpu::statsReady` signal ownership.
  - Move ISP params to per-frame buffers (hardware-ISP-like model).
  - `DebayerCpu` responsibility split/naming cleanup (debayer + gains/gamma + stats coupling).
  - Decouple IPA naming from pipeline naming in build wiring.
  - Doxygen cleanup around generated soft IPA interface docs.
  - Correctness pipeline concerns: black level / gains should move earlier (pre-debayer) for cleaner math.
  - GPU backlog: denoise/DPC/LSC/lens flare, dmabuf texture upload, dedicated `processFrame()` thread, multi-pass shader chain, 24-bit output compute shader.
- **Integration role**: Documents expected future refactors that directly affect `Debayer*`, `SwStatsCpu`, IPA contracts, and Meson/IPA naming.
- **Risks**: Current implementation may be performant but structurally coupled; TODOs highlight correctness-vs-optimization tension and synchronization gaps.
- **Study notes**: Treat this file as design intent; many concrete code tradeoffs in adjacent files map directly to these notes.

### FILE: `sources/multimedia/libcamera/src/libcamera/software_isp/benchmark.cpp`
- **Purpose**: Lightweight frame-time measurement utility for Software ISP components.
- **Important symbols/config**:
  - `Benchmark::startFrame()/finishFrame()`.
  - Config keys: `software_isp.measure.skip`, `software_isp.measure.number` from `GlobalConfiguration`.
  - Uses `CLOCK_MONOTONIC_RAW`; logs aggregate and per-frame microseconds.
- **Dependencies**: `CameraManager` internals for config access, libcamera logging.
- **Integration role**: Embedded in debayer/stats classes (`bench_`) to measure hot-path cost without external profiler dependency.
- **Risks**: Non-atomic counters/timers assume single-threaded use per `Benchmark` instance; logging only at last measured frame can hide transient spikes.
- **Study notes**: Measurement gate logic increments `encounteredFrames_` inside condition; verify expected off-by-one behavior when tuning skip/count.

### FILE: `sources/multimedia/libcamera/src/libcamera/software_isp/debayer.cpp`
- **Purpose**: Base `Debayer` implementation and API docs; shared helpers for CPU/GPU implementations.
- **Important symbols**:
  - Abstract API: `configure`, `formats`, `sizes`, `strideAndFrameSize`, `process`, `start/stop`, `getStatsFD`.
  - Shared helper: `dmaSyncBegin(...)` builds `DmaSyncer` list for input/output planes.
  - Validation helper: `isStandardBayerOrder(...)`.
- **Dependencies**: `DmaSyncer`, `FrameBuffer`, `BayerFormat`, `Benchmark`.
- **Integration role**: Contract boundary used by `SoftwareIsp` for polymorphic CPU/GPU debayer backends.
- **Risks**: Shared state fields (`inputConfig_`, `outputConfig_`, formats/sizes) are public in class, raising mutation-safety concerns.
- **Study notes**: Doxygen comments are rich and describe intent for thread-context `start/stop` (notably EGL lifecycle).

### FILE: `sources/multimedia/libcamera/src/libcamera/software_isp/debayer.h`
- **Purpose**: Declares `Debayer` abstract interface and common configuration/state structures.
- **Important symbols/configuration**:
  - `DebayerInputConfig` (`patternSize`, `bpp`, `stride`, `outputFormats`).
  - `DebayerOutputConfig` (`bpp`, `stride`, `frameSize`).
  - Signals: `inputBufferReady`, `outputBufferReady`.
  - `frameSize()` accessor for allocator sizing.
- **Dependencies**: libcamera object/signal system, stream geometry, internal Bayer/DMA/software ISP headers.
- **Integration role**: Central backend interface consumed by `SoftwareIsp`.
- **Risks**: Several members exposed as public data; derived classes and callers can tightly couple to internal layout.
- **Study notes**: `process()` in header takes `const DebayerParams &`; cpp docs mention by-value for threaded copy, suggesting interface evolution and potential doc drift.

### FILE: `sources/multimedia/libcamera/src/libcamera/software_isp/debayer_cpu.cpp`
- **Purpose**: CPU debayer implementation with multi-threaded line processing and interleaved stats collection.
- **Important symbols/config**:
  - `DebayerCpuThread` worker threads (`process2` for 2-line pattern, `process4` for 4-line pattern).
  - Format setup: `getInputConfig`, `getOutputConfig`, `setDebayerFunctions`, `setupStandardBayerOrder`.
  - Macro/template kernel families for 8/10/12-bit and CSI2 packed RAW10.
  - Runtime config keys: `software_isp.copy_input_buffer`, `software_isp.threads`.
  - LUT pipeline: `updateGammaTable`, `updateLookupTables` with optional CCM path.
- **Dependencies**: `SwStatsCpu`, `MappedFrameBuffer`, `GlobalConfiguration`, libcamera threading/sync primitives.
- **Integration role**: Default fallback backend (and only backend when EGL path unavailable); emits output/input-ready signals; forwards stats via `SwStatsCpu`.
- **Risks**:
  - Function-pointer kernel dispatch + macro-heavy kernels are hard to audit/maintain.
  - Thread completion bitmask uses `1 << threads_.size()`; safe only while max threads stays small (currently clamped to 8).
  - Border handling/special-case logic is correctness-sensitive.
  - Input memcpy policy defaults to always-true; performance may vary significantly by platform.
- **Study notes**: Strong focus on cache locality (debayer + stats line-by-line) explains architectural coupling called out in TODO.

### FILE: `sources/multimedia/libcamera/src/libcamera/software_isp/debayer_cpu.h`
- **Purpose**: CPU debayer class declaration and internal processing/lut/state layout.
- **Important symbols**:
  - Kernel function-pointer type `debayerFn` and dispatch slots `debayer0_..debayer3_`.
  - Template kernel declarations per bit-depth/packing.
  - LUT structures: `LookupTable`, `CcmLookupTable`, `gammaTable_`, `gammaLut_`.
  - Thread coordination: `workPending_`, mutex/CV, thread vector.
- **Dependencies**: `Debayer` base, `SwStatsCpu`, Bayer/debayer parameter internals, libcamera threading primitives.
- **Integration role**: Encapsulates CPU execution strategy and exposes required `Debayer` overrides.
- **Risks**: Large mutable internal state reused across frames; any future async refactor must preserve ordering between param updates and worker execution.
- **Study notes**: Header comments clearly document sliding-window source-line strategy; useful when tracing `process2/process4`.

### FILE: `sources/multimedia/libcamera/src/libcamera/software_isp/debayer_egl.cpp`
- **Purpose**: GPU/EGL shader-based debayer backend.
- **Important symbols/config**:
  - Shader setup: `initBayerShaders`, `getShaderVariableLocations`, `setShaderVariableValues`.
  - Runtime render path: `debayerGPU` (create input texture, render-to-dmabuf output texture, draw, sync).
  - Supported formats: standard Bayer 8/10 + CSI2 packed 10/12 handling paths; output is 32bpp RGB variants.
  - Output stride aligned to 256 bytes.
- **Dependencies**: internal `eGL` helper, GLES/EGL APIs, generated shader blobs (`glsl_shaders.h`), `SwStatsCpu`.
- **Integration role**: Optional accelerated backend selected by `SoftwareIsp` when built and configured for GPU mode.
- **Risks**:
  - Heavy GL state/uniform correctness dependence; subtle mismatch can cause silent image corruption.
  - Error paths set frame error but do not always mirror CPU cleanup semantics.
  - Stats still CPU-side (`stats_->processFrame`) after GPU rendering, limiting total offload.
- **Study notes**: Uses projection matrix scaling/cropping to map input/output; verify dimensions carefully when debugging crop artifacts.

### FILE: `sources/multimedia/libcamera/src/libcamera/software_isp/debayer_egl.h`
- **Purpose**: Declares EGL debayer backend and GL resource/state members.
- **Important symbols**:
  - Lifecycle: `configure`, `start`, `process`, `stop`.
  - Shader-related fields: program/shader IDs, uniform/attribute locations.
  - EGL image handles: `eglImageBayerIn_`, `eglImageBayerOut_`.
  - Geometry/format state: `window_`, `width_`, `height_`, `glFormat_`, `bytesPerPixel_`, `shaderStridePixels_`.
- **Dependencies**: EGL/GLES headers and internal `egl.h`, mapped framebuffer utilities, `SwStatsCpu`.
- **Integration role**: API-compatible peer of `DebayerCpu`.
- **Risks**: GL extension/prototype macros and GLES version assumptions can be platform-fragile.
- **Study notes**: `ccmEnabled` is accepted in interface but currently not used in `configure`; behavior is shader-driven regardless.

### FILE: `sources/multimedia/libcamera/src/libcamera/software_isp/meson.build`
- **Purpose**: Build-time gating for Software ISP and optional GPU acceleration.
- **Important symbols/configuration**:
  - `softisp_enabled = pipelines.contains('simple')`.
  - GPU option gate via `get_option('softisp-gpu')`, EGL/GLES deps, header check.
  - Defines `HAVE_DEBAYER_EGL` and adds `debayer_egl.cpp` + `../egl.cpp` when available.
- **Dependencies**: Meson options, EGL/GLES system dependencies.
- **Integration role**: Controls whether runtime can choose CPU vs GPU backend.
- **Risks**: `mesa_works` based on header/dependency checks may not fully validate runtime EGL capability.
- **Study notes**: CPU path sources are always included when SoftISP enabled; GPU is additive.

### FILE: `sources/multimedia/libcamera/src/libcamera/software_isp/software_isp.cpp`
- **Purpose**: Orchestrator tying IPA, debayer backend, buffers, threading, and signals into a full software ISP pipeline block.
- **Important symbols/config**:
  - Constructor sets up allocator, shared params, stats, backend selection (`software_isp.mode` cpu/gpu), IPA init/config wiring.
  - Worker thread: `ispWorkerThread_`; debayer object moved to this thread.
  - Buffer flow: `queueBuffers` → `process` (`ipa_->computeParams`, queued debayer invoke) → input/output ready handlers.
  - Lifecycle: `start`/`stop` with thread and IPA coordination; cancelation of queued buffers on stop.
- **Dependencies**: `PipelineHandler`, `CameraSensor`, IPA proxy (`ipa::soft`), `DebayerCpu/EGL`, shared memory objects, allocator.
- **Integration role**: Main entry point used by simple pipeline to run SoftISP frame processing and control loop.
- **Risks**:
  - Queue ordering assumptions (`ASSERT(queued*Buffers_.front() == buffer)`) rely on strict in-order completion.
  - Stats signal path still tied to `SwStatsCpu::statsReady`.
  - Validity depends on several early constructor steps; partial-init failure paths return with null `debayer_`.
- **Study notes**: Implements mode fallback logic: tries GPU when available and not explicitly `cpu`, otherwise CPU.

### FILE: `sources/multimedia/libcamera/src/libcamera/software_isp/swstats_cpu.cpp`
- **Purpose**: CPU statistics engine for luminance histogram and RGB sums from Bayer input, supporting line-interleaved and full-frame usage.
- **Important symbols/config**:
  - Frame lifecycle: `startFrame`, `finishFrame`, `processFrame`.
  - Configuration: `configure` chooses stats kernels and pattern behavior by Bayer format/packing.
  - Windowing: `setWindow` aligns window to pattern and `xShift_`.
  - Sampling controls: `ySkipMask_`, per-format stat functions (`statsBGGR*`, `statsGBRG10PLine0`), `kStatPerNumFrames`.
  - Shared output: writes to `sharedStats_` and emits `statsReady(frame, bufferId)`.
- **Dependencies**: `BayerFormat`, `MappedFrameBuffer`, shared memory stats object, `Benchmark`.
- **Integration role**: Supplies IPA-readable stats for auto control; invoked either interleaved from CPU debayer threads or per-frame from EGL path.
- **Risks**:
  - Current shared-memory write strategy is single target object; synchronization model is noted as future refactor area.
  - Sampling skips and pattern-aligned window adjustments can bias stats if misconfigured.
  - If mmap fails in `processFrame`, code logs and returns without explicit `finishFrame` signal update in that path.
- **Study notes**: `sumShift_` normalizes higher bit-depth sums back toward 8-bit scale; histogram scaling similarly uses divisors in macros.

