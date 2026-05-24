# Research: sources/multimedia/libcamera/src/android/yuv/post_processor_yuv.cpp

Source group: `group-025380-a12692628fd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/libcamera/src/android/yuv/post_processor_yuv.cpp`

**Purpose**
Implements an Android camera post-processor that downsizes NV12 frames using `libyuv` (`NV12Scale`) without changing pixel format.

**Important symbols / configuration**
- `PostProcessorYuv::configure(inCfg, outCfg)`
  - Enforces constraints:
    - input/output pixel formats must match
    - no upscaling (`inCfg.size < outCfg.size` rejected)
    - only `formats::NV12` supported
  - Precomputes per-plane stride/length via `calculateLengths()`.
- `PostProcessorYuv::process(streamBuffer)`
  - Validates source/destination plane counts and sizes (`isValidBuffers()`).
  - Maps source buffer read-only using `MappedFrameBuffer`.
  - Calls `libyuv::NV12Scale(..., kFilterBilinear)`.
  - Emits `processComplete` with `Success` or `Error`.
- `isValidBuffers()`
  - Requires exactly 2 planes for source and destination (NV12 Y + UV).
  - Checks plane lengths against precomputed required sizes.
- `calculateLengths()`
  - Uses `PixelFormatInfo::info(formats::NV12)` to compute destination stride and plane sizes.
  - Uses `inCfg.stride` as source stride for both planes.

**Dependencies**
- External: `libyuv/scale.h` (`libyuv::NV12Scale`).
- libcamera APIs: logging (`LOG_DEFINE_CATEGORY`, `LOG`), pixel format/geometry, `PixelFormatInfo`, `MappedFrameBuffer`, `FrameBuffer`, `StreamConfiguration`.
- Android pipeline types: `PostProcessor`, `Camera3RequestDescriptor::StreamBuffer`, `CameraBuffer`.

**Integration role**
Acts as a concrete `PostProcessor` backend in the Android path for NV12 downscaling before delivering to destination stream buffers. It provides asynchronous completion signaling via `processComplete.emit(...)`.

**Risks / edge cases**
- Functional scope is narrow: no format conversion, no upscaling, NV12-only.
- Potential diagnostics issue: destination-size error log prints `sourceLength_` as expected size (likely copy/paste bug), which can mislead debugging.
- Source stride assumption: one `inCfg.stride` applied to both planes; if producer layout differs, validation/scaling may be incorrect.
- No fallback path if `NV12Scale` fails; request is hard-failed.

**Study notes**
- Check where `configure()` is called to ensure stream combinations are filtered early.
- Confirm whether Android/libcamera guarantees source UV stride equals Y stride for NV12 in this pipeline.
- Compare with other post-processors for consistency in error reporting and stride handling.


### FILE: `sources/multimedia/libcamera/src/android/yuv/post_processor_yuv.h`

**Purpose**
Declares `PostProcessorYuv`, a `PostProcessor` implementation specialized for NV12 scaling.

**Important symbols / configuration**
- Public overrides:
  - `configure(...)`
  - `process(...)`
- Private helpers:
  - `isValidBuffers(...) const`
  - `calculateLengths(...)`
- Internal state cached after configure:
  - `sourceSize_`, `destinationSize_`
  - `sourceLength_[2]`, `destinationLength_[2]`
  - `sourceStride_[2]`, `destinationStride_[2]`

**Dependencies**
- Inherits from `../post_processor.h` (`PostProcessor` interface and related Android camera types).
- Uses `libcamera::Size`, `libcamera::StreamConfiguration`, `libcamera::FrameBuffer`.

**Integration role**
Defines the contract/state needed by the Android post-processing framework to run per-request NV12 resizing using prevalidated configuration and precomputed plane metadata.

**Risks / design notes**
- Fixed 2-plane arrays encode NV12 assumption at type level; extending to other planar formats needs structural changes.
- Mutable cached config state implies object should be configured before processing and used with consistent stream config.

