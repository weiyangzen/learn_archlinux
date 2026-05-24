# Research: sources/multimedia/libcamera/src/libcamera/pipeline/rpi/pisp/meson.build

Source group: `group-025445-47068cc328aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/pisp/meson.build`

- **Purpose**: Adds PiSP pipeline source to libcamera build and wires required external deps.
- **Important symbols/configuration**:
  - `libcamera_internal_sources += files(['pisp.cpp'])`
  - `librt = cc.find_library('rt', required : true)`
  - `libpisp_dep = dependency('libpisp', fallback : ['libpisp', 'libpisp_dep'])`
  - `libcamera_deps += [libpisp_dep, librt]`
  - `subdir('data')` for pipeline data/config assets.
- **Dependencies**:
  - Hard dependency on POSIX realtime library (`librt`).
  - Dependency on `libpisp`, with Meson fallback subproject support.
- **Integration role**:
  - Build-system entry point that makes PiSP handler (`pisp.cpp`) part of libcamera’s internal pipeline set.
- **Risks**:
  - Build/runtime portability depends on availability/ABI compatibility of `libpisp` and `librt`.
  - Fallback path implies subproject layout must match expected `['libpisp', 'libpisp_dep']`.
- **Study notes**:
  - Confirm how `subdir('data')` artifacts are consumed at runtime (tuning/config lookup path).


## `sources/multimedia/libcamera/src/libcamera/pipeline/rpi/pisp/pisp.cpp`

- **Purpose**: Full Raspberry Pi PiSP pipeline handler implementation (device match/register, stream validation/configuration, buffer lifecycle, IPA handoff, FE/BE config, software post-processing fallbacks).
- **Important symbols/configuration**:
  - Core classes: `PipelineHandlerPiSP`, `PiSPCameraData` (extends RPi base classes).
  - Device enums: `Cfe` (`Output0`, `Embedded`, `Stats`, `Config`) and `Isp` (`Input`, outputs, TDN/Stitch, `Config`).
  - Config knobs (`platformPipelineConfigure`):  
    `num_cfe_config_stats_buffers`, `num_cfe_config_queue`, `disable_tdn`, `disable_hdr`.
  - Feature flags and behaviors:
    - `StreamFlag::Needs16bitEndianSwap`, `Needs14bitUnpack`, `Needs32bitConv`.
    - Software downscale power-of-two logic (`calculateSwDownscale`).
    - Optional backend config dump via `LIBCAMERA_RPI_PISP_CONFIG_DUMP`.
  - Format/path helpers:
    - Bayer/media-bus mapping (`BayerToMbusCodeMap`, `bayerToMbusCode`, `mbusCodeUnpacked16`).
    - PiSP format conversion (`toPiSPImageFormat`), stride optimization (`computeOptimalStride`), CSC setup.
- **Dependencies**:
  - Linux/V4L2 and DMA-BUF ioctls.
  - libcamera internals (`RPi::PipelineHandlerBase`, `RPi::Stream`, delayed controls, request state machine).
  - `libpisp` FE/BE APIs, variant detection, stride/format utilities, logging/version.
  - IPA integration via shared-memory objects (`SharedMemObject<FrontEnd/BackEnd>`).
- **Integration role**:
  - Matches media graph (`rp1-cfe` + `pispbe`) and registers camera(s).
  - Configures CFE/CSI2/FE routing and ISP BE output/crop/CSC/downscaler state.
  - Bridges FE stats + sensor controls to IPA (`prepareIsp/processStats` flow).
  - Handles buffer ping-pong for TDN/Stitch recurrent nodes and returns completed app buffers.
- **Risks**:
  - **Potential logic bug**: in TDN disable path, stream erase predicate checks `Isp::TdnInput` twice; likely intended to remove both input and output.
  - Duplicate map entry in `BayerToMbusCodeMap` (RGGB/PISP1 repeated) suggests maintenance drift.
  - Heavy use of `ASSERT(0)` and format-specific assumptions can hard-fail on unsupported formats.
  - In-place CPU conversions/downscale (including assembly paths) can be bandwidth-heavy and affect latency.
  - Comments explicitly warn stats correctness issues for 16-bit endian-swap and 14-bit unpack sensor modes.
  - Some operations assume specific buffer counts (`tdn/stitch` ping-pong uses XOR with 1), so allocation/config mismatches could break runtime.
- **Study notes**:
  - Trace state machine around `tryRunPipeline()`, `prepareIspComplete()`, and dequeue handlers to understand request-to-frame completion ordering.
  - Verify how `handleControlLists` and delayed controls align with `delayContext` for per-frame control correctness.
  - Review FE/BE global enable bits and per-output crop/CSC setup to map hardware blocks to requested streams.
  - Validate interaction between hardware max downscale and software fallback for each pixel format path.

