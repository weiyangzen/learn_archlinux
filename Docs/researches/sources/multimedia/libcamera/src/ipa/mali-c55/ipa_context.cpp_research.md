# Research: sources/multimedia/libcamera/src/ipa/mali-c55/ipa_context.cpp

Source group: `group-025397-70317b0c3b27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/src/ipa/mali-c55/ipa_context.cpp`
- **Purpose**: Documentation-only translation unit describing the IPA state model for Mali-C55 (session config, active state, per-frame context, global context).
- **Important symbols/configuration**:
  - Documents semantics of `IPASessionConfiguration`, `IPAActiveState`, `IPAFrameContext`, `IPAContext`.
  - Clarifies lifecycle boundaries: `configure()/start()` for immutable session config, `queueRequest()/prepare()/process()` flow for mutable state.
- **Dependencies**: Includes `ipa_context.h`; no runtime logic.
- **Integration role**: Serves as design contract for algorithm authors; explains ownership/write rules across algorithms.
- **Risks**:
  - Behavior depends on comments staying aligned with actual implementation in `ipa_context.h` and `mali-c55.cpp`.
  - No compile-time enforcement of “single-writer per state field” rule.
- **Study notes**:
  - Use this as the conceptual map before reading AGC/AWB algorithms.
  - Pay attention to where manual vs auto values are copied (`queueRequest` vs `prepare/process`).

## `sources/multimedia/libcamera/src/ipa/mali-c55/ipa_context.h`
- **Purpose**: Defines all shared IPA state containers for Mali-C55.
- **Important symbols/configuration**:
  - `IPASessionConfiguration`: sensor + AGC invariants (line duration, black level, gain/exposure bounds).
  - `IPAActiveState`:
    - AGC has `automatic` and `manual` tuples (`exposure`, `sensorGain`, `ispGain`), plus mode flags (`autoEnabled`, `constraintMode`, `exposureMode`, `temperatureK`).
    - AWB stores `rGain`/`bGain`.
  - `IPAFrameContext : FrameContext`: per-request AGC/AWB values.
  - `IPAContext`: owns `configuration`, `activeState`, `FCQueue<IPAFrameContext> frameContexts`, and algorithm-contributed `ctrlMap`.
  - Fixed-point types: `UQ<5,8>` and `UQ<4,8>` for ISP-facing gains.
- **Dependencies**:
  - `libcamera` controls/types, internal `BayerFormat`, `libipa/fc_queue.h`, `libipa/fixedpoint.h`.
- **Integration role**:
  - Primary ABI between core IPA module and algorithm plugins.
  - `frameContexts` ring buffer supports request-indexed temporal state.
- **Risks**:
  - Precision/overflow risk in fixed-point gain representation if ranges are mis-sized.
  - No synchronization primitives visible; assumes single-threaded or externally serialized algorithm access.
- **Study notes**:
  - Track which fields are sensor-domain (`double gain`, exposure lines/time) vs ISP-domain (`UQ` gains).
  - `ctrlMap` is key for algorithm-extended control surfacing.

## `sources/multimedia/libcamera/src/ipa/mali-c55/mali-c55.cpp`
- **Purpose**: Main IPA module implementation (`IPAMaliC55`) handling lifecycle, controls translation, buffer mapping, and algorithm dispatch.
- **Important symbols/configuration**:
  - `kMaxFrameContexts = 16`.
  - `init()`: creates `CameraSensorHelper`, parses YAML tuning, runs `createAlgorithms`, publishes controls.
  - `configure()`: resets context, updates session config + controls, calls each algorithm `configure`.
  - Request pipeline:
    - `queueRequest()` → per-frame control staging via algorithms.
    - `fillParams()` → builds `MaliC55Params`, calls `prepare()`, emits `paramsComputed`.
    - `processStats()` → maps stats buffer, captures applied sensor controls, calls `process()`, emits `statsProcessed`, then `setControls()`.
  - `updateSessionConfiguration()` converts V4L2 control bounds to shutter/gain constraints and black level scaling (`<< 4` from 16-bit to 20-bit ISP field).
  - `updateControls()` publishes `FrameDurationLimits`, `ExposureTime`, `AnalogueGain`, merged with `context_.ctrlMap`.
  - External IPA entry points: `ipaModuleInfo`, `ipaCreate()`.
- **Dependencies**:
  - Kernel Mali-C55 config structs, V4L2 controls, libcamera IPA/module interfaces, YAML parser, algorithm framework, camera sensor helper, local `params.h`/`ipa_context.h`.
- **Integration role**:
  - Bridges libcamera control model ↔ sensor register domain ↔ ISP parameter blocks.
  - Central orchestrator for all Mali-C55 IPA algorithms.
- **Risks**:
  - Potential unchecked control lookup dereferences (`find(...)->second`) assume required V4L2 controls always exist.
  - Unit/precision sensitivity in frame duration and exposure conversions (mixed integer/double; microsecond scaling path).
  - `bufferId` lookup via `buffers_.at()` will throw/assert on missing mapping.
  - `setControls()` applies only exposure + analogue gain; other sensor controls must be handled elsewhere.
- **Study notes**:
  - Validate control units end-to-end (lines, seconds, microseconds, gain code).
  - Audit algorithm ordering effects in `queueRequest/prepare/process`.
  - Verify whether `frameContexts` depth (16) is enough for pipeline latency.

## `sources/multimedia/libcamera/src/ipa/mali-c55/meson.build`
- **Purpose**: Build/install definition for the Mali-C55 IPA shared module.
- **Important symbols/configuration**:
  - Module name: `ipa_mali_c55`.
  - Sources: `ipa_context.cpp`, `mali-c55.cpp` + `mali_c55_ipa_algorithms`.
  - Links against `libipa`, depends on `libcamera_private`.
  - Optional signing target when `ipa_sign_module` is enabled.
- **Dependencies**:
  - Meson subdirs `algorithms` and `data`; build vars from upper scope (`ipa_includes`, `ipa_install_dir`, signing tools/keys).
- **Integration role**:
  - Produces deployable IPA plugin (`.so`) and optional signature artifact.
- **Risks**:
  - Signing path is conditional; deployment/runtime policy may fail if signatures are expected but not generated.
  - Algorithm source list correctness depends on `subdir('algorithms')` exports.
- **Study notes**:
  - Check parent Meson for signing policy and IPA loading requirements.
  - Confirm install dir matches runtime IPA discovery path.

## `sources/multimedia/libcamera/src/ipa/mali-c55/module.h`
- **Purpose**: Type alias wiring Mali-C55-specific types into generic `ipa::Module` template.
- **Important symbols/configuration**:
  - `using Module = ipa::Module<IPAContext, IPAFrameContext, IPACameraSensorInfo, MaliC55Params, mali_c55_stats_buffer>;`
- **Dependencies**:
  - Kernel Mali-C55 stats/config header, generated IPA interface header, `libipa/module.h`, local context/params headers.
- **Integration role**:
  - Gives `IPAMaliC55` access to common algorithm container/lifecycle behavior through inheritance.
- **Risks**:
  - Template parameter mismatches would manifest as compile-time errors but semantic mismatches (wrong stats/params interpretation) are harder to catch.
- **Study notes**:
  - Read `libipa/module.h` to understand algorithm registration/iteration semantics used in `mali-c55.cpp`.

## `sources/multimedia/libcamera/src/ipa/mali-c55/params.h`
- **Purpose**: Strongly-typed wrapper for writing Mali-C55 ISP parameter blocks into V4L2 params buffers.
- **Important symbols/configuration**:
  - `enum class MaliC55Blocks` enumerates supported ISP blocks (BLS, AE histograms/weights, digital gain, AWB gains/config, mesh shading).
  - `details::block_type<>` specializations map each enum ID to:
    - Concrete `mali_c55_params_*` struct type.
    - Corresponding `mali_c55_param_block_type` tag.
  - `MaliC55Params : V4L2Params<param_traits>` sets `V4L2_ISP_PARAMS_VERSION_V1`.
- **Dependencies**:
  - Kernel Mali-C55 config API, V4L2 headers, `libipa/v4l2_params.h`.
- **Integration role**:
  - Used by `fillParams()`/algorithm `prepare()` to populate binary ISP params safely via typed block access.
- **Risks**:
  - Enum-to-kernel block mapping drift if kernel headers change.
  - Version pinning to `V4L2_ISP_PARAMS_VERSION_V1` may need updates for newer kernels/ABI revisions.
- **Study notes**:
  - Confirm all algorithm-used blocks are listed here.
  - Verify padding/alignment assumptions of kernel structs when writing into mapped buffers.

