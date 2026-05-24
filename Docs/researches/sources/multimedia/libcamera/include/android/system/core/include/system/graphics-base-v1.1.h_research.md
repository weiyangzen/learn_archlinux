# Research: sources/multimedia/libcamera/include/android/system/core/include/system/graphics-base-v1.1.h

Source group: `group-025358-5c1b6a40494b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/include/android/system/core/include/system/camera.h`

- Purpose: Legacy Android Camera1 system-facing C header defining callback flags, message IDs, command IDs, error codes, camera facing/detection enums, and face metadata structs.
- Important symbols/configuration:
  - Frame callback flags: `CAMERA_FRAME_CALLBACK_FLAG_*` (enable/one-shot/copy-out bitmask semantics).
  - Callback message mask: `CAMERA_MSG_*` (`PREVIEW_FRAME`, `VIDEO_FRAME`, `PREVIEW_METADATA`, etc.).
  - Commands: `CAMERA_CMD_*` including orientation, face detection, ping, video buffer count, and `CAMERA_CMD_SET_VIDEO_FORMAT`.
  - Fatal errors: `CAMERA_ERROR_RELEASED`, `CAMERA_ERROR_DISABLED`, `CAMERA_ERROR_SERVER_DIED`.
  - Face metadata: `camera_face_t`, `camera_frame_metadata_t`.
- Dependencies: `<cutils/native_handle.h>`, `<hardware/hardware.h>`, `<hardware/gralloc.h>`, C ABI guards (`__BEGIN_DECLS`/`__END_DECLS`).
- Integration role: Contract between Camera service/framework client and HAL behavior for Camera1-era control and callback payload semantics; ties into graphics/gralloc via video format+dataspace command.
- Risks:
  - Zero-copy preview mode can corrupt consumer data if processing lags frame production.
  - Command timing constraints (`SET_VIDEO_BUFFER_COUNT`/`SET_VIDEO_FORMAT` before recording) can return `INVALID_OPERATION`.
  - Coordinate-space confusion: face rectangles are sensor-relative and unaffected by display orientation/mirroring command.
  - `faces` pointer ownership/lifetime is external; misuse can cause stale pointer bugs.
- Study notes:
  - Face coordinates use normalized `[-1000, 1000]`; unsupported landmarks use `(-2000, -2000)`.
  - Camera1 API assumptions are legacy; modern stacks often route through Camera2/Camera HAL3 adapters.

## `sources/multimedia/libcamera/include/android/system/core/include/system/graphics-base-v1.0.h`

- Purpose: Auto-generated HIDL-exported constants for graphics common v1.0 (pixel formats, transforms, dataspaces, color modes/transforms, HDR types).
- Important symbols/configuration:
  - `android_pixel_format_t` includes core formats (`RGBA_8888`, `BLOB`, `IMPLEMENTATION_DEFINED`, `YCBCR_420_888`, etc.).
  - `android_transform_t` uses bitwise composition (`ROT_180 = FLIP_H|FLIP_V`, `ROT_270` composite).
  - `android_dataspace_t` defines packed standard/transfer/range bitfields with explicit shifts/masks and legacy `V0_*` aliases.
  - `android_color_mode_t`, `android_color_transform_t`, `android_hdr_t`.
- Dependencies: Pure C enum header with `extern "C"` guards; generated from `android.hardware.graphics.common@1.0`.
- Integration role: Canonical numeric ABI for gralloc/HWC/camera/media components exchanging buffers and color metadata.
- Risks:
  - Dataspace values are bit-packed; incorrect masking/composition causes silent color pipeline mismatches.
  - Mixing legacy `V0_*` aliases with newer constants can create compatibility bugs.
  - `IMPLEMENTATION_DEFINED` requires producer-consumer agreement; assumptions about concrete layout are unsafe.
- Study notes:
  - Treat these integers as ABI constants, not negotiable runtime enums.
  - Dataspace correctness is as important as pixel format for HDR/WCG correctness.

## `sources/multimedia/libcamera/include/android/system/core/include/system/graphics-base-v1.1.h`

- Purpose: Auto-generated incremental graphics constants for v1.1 extending v1.0.
- Important symbols/configuration:
  - New formats: depth/stencil family and `HAL_PIXEL_FORMAT_YCBCR_P010`.
  - New dataspaces: BT.2020 ITU limited-range variants, including PQ/HLG.
  - New color modes: `BT2020`, `BT2100_PQ`, `BT2100_HLG`.
  - Render intents: colorimetric/enhance and tone-map variants.
- Dependencies: C ABI header generated from `android.hardware.graphics.common@1.1`.
- Integration role: Adds HDR/depth-era capabilities without redefining v1.0 base constants.
- Risks:
  - Runtime support may lag compile-time constants on older vendor stacks.
  - Limited/full range confusion in BT.2020 constants can produce tone mapping errors.
- Study notes:
  - v1.1 is additive; consumers should gate usage by capability negotiation, not constant presence alone.

## `sources/multimedia/libcamera/include/android/system/core/include/system/graphics-base.h`

- Purpose: Thin umbrella header that includes v1.0 and v1.1 graphics base constants.
- Important symbols/configuration: No new symbols; inclusion order is `graphics-base-v1.0.h` then `graphics-base-v1.1.h`.
- Dependencies: Depends entirely on included generated headers.
- Integration role: Single include point for clients needing unified graphics constant surface.
- Risks:
  - Version-mixing assumptions can still fail at runtime even if compile succeeds.
- Study notes:
  - Useful boundary marker: “base constants only,” no struct/layout APIs.

## `sources/multimedia/libcamera/include/android/system/core/include/system/graphics-sw.h`

- Purpose: Declares software-only pixel formats not present in HAL base definitions.
- Important symbols/configuration:
  - `android_pixel_format_sw_t`: `YCBCR_422_888`, `YCBCR_444_888`, `FLEX_RGB_888`, `FLEX_RGBA_8888`.
  - Compatibility macros for legacy `YCbCr` capitalization.
- Dependencies: Standalone enum header.
- Integration role: Fills format gaps for software/CPU paths and flexible-format APIs.
- Risks:
  - Values may be unsupported in hardware paths; callers must not assume gralloc/HAL acceptance.
- Study notes:
  - Primarily complements flexible layout handling in `graphics.h`.

## `sources/multimedia/libcamera/include/android/system/core/include/system/graphics.h`

- Purpose: Primary system graphics C header combining base constants with buffer layout structs and compatibility typedefs/macros.
- Important symbols/configuration:
  - Type aliases: `android_pixel_format`, `android_transform`, `android_dataspace`, etc.
  - Thread priority hint: `HAL_PRIORITY_URGENT_DISPLAY (-8)`.
  - Layout structs:
    - `android_ycbcr` for `*_888` planar/semi-planar mapping.
    - Flexible plane/layout model: `android_flex_component_t`, `android_flex_plane_t`, `android_flex_format_t`, `android_flex_layout_t`.
    - `android_depth_points` flexible array payload for depth-in-blob (`HAL_DATASPACE_DEPTH`).
    - HDR metadata structs: `android_smpte2086_metadata`, `android_cta861_3_metadata`.
- Dependencies: `<stddef.h>`, `<stdint.h>`, plus `graphics-base.h` and `graphics-sw.h`.
- Integration role: ABI contract for buffer lock/unlock consumers (gralloc, camera, image pipelines) to interpret memory layout and color/HDR metadata.
- Risks:
  - Stride/increment/subsampling misuse can cause out-of-bounds reads/writes.
  - `h_increment`/`v_increment` can be negative; code assuming positive contiguous layout is fragile.
  - Flexible array (`xyzc_points[]`) requires strict size validation to avoid overflow.
  - Reserved fields are forward-compat placeholders and should remain zeroed.
- Study notes:
  - Header bridges old compatibility names and newer format/dataspace model.
  - Correct interpretation requires pairing pixel format + dataspace + plane metadata, not format alone.

