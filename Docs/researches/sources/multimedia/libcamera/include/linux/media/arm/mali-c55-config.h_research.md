# Research: sources/multimedia/libcamera/include/linux/media/arm/mali-c55-config.h

Source group: `group-025371-f1e1505c8594`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/include/linux/media/arm/mali-c55-config.h`

### Purpose
UAPI header defining the Mali-C55 ISP userspace interface for:
- Capability reporting (`V4L2_CID_MALI_C55_CAPABILITIES`, `MALI_C55_GPS_*` feature bits).
- 3A statistics memory layout (`mali_c55_stats_buffer` and nested structs).
- Parameter block schema/enums for per-frame ISP configuration (AE/AWB/gain/mesh shading).
- Aggregate bound for parameter payload sizing (`MALI_C55_PARAMS_MAX_SIZE`).

### Important symbols and configuration
- Capability control:
  - `V4L2_CID_MALI_C55_CAPABILITIES`
  - `MALI_C55_GPS_*` bits (WDR, compression, CNR, scalers, etc.).
- Zoning/statistics:
  - `MALI_C55_MAX_ZONES = 15*15` (fixed hardware upper bound).
  - Packed stats formats:
    - `mali_c55_ae_1024bin_hist` (custom exponent/mantissa 16-bit packing).
    - `mali_c55_ae_5bin_hist` (missing center bin must be derived).
    - `mali_c55_awb_average_ratios` (Q4.8 ratios + pixel counts).
    - `mali_c55_af_statistics` (7-bit exponent/9-bit mantissa packed values).
  - `mali_c55_stats_buffer` includes reserved/undefined gaps that must be ignored.
- Parameter block typing and payload structs:
  - `enum mali_c55_param_block_type` drives interpretation of `v4l2_isp_params_block_header`.
  - AE histogram config (`mali_c55_params_aexp_hist`) with decimation/offset/plane/tap selection.
  - AE zone weighting (`mali_c55_params_aexp_weights`).
  - AWB gains/config (`mali_c55_params_awb_gains`, `mali_c55_params_awb_config`).
  - Digital gain (`mali_c55_params_digital_gain`, Q5.8).
  - Mesh shading:
    - `MALI_C55_NUM_MESH_SHADING_ELEMENTS = 3072`
    - table payload (`mali_c55_params_mesh_shading_config`)
    - blending selection (`mali_c55_params_mesh_shading_selection`).
- Buffer sizing:
  - `MALI_C55_PARAMS_MAX_SIZE` sums all possible block structs (including repeated struct types for different block IDs).

### Dependencies
- Kernel UAPI types: `<linux/types.h>`.
- V4L2 controls namespace: `<linux/v4l2-controls.h>`.
- Generic ISP param block header: `<linux/media/v4l2-isp.h>` (`struct v4l2_isp_params_block_header`).
- Contract relies on ABI-stable layout (`__attribute__((packed))` on key structs).

### Integration role
Acts as the ABI contract between userspace (e.g., camera stack/libcamera pipeline code) and kernel Mali-C55 driver:
- Userspace composes parameter blocks with correct `header.type` and fixed-point/range-constrained fields.
- Driver parses/apply blocks and emits statistics buffers in this exact layout.
- Control plane and data plane are both represented here (V4L2 control ID + stats/params memory formats).

### Risks and sharp edges
- ABI/layout sensitivity:
  - Packed structs and reserved regions mean any misalignment or accidental reinterpretation can corrupt parsing.
- Nonstandard numeric encodings:
  - Multiple custom float-like packings; decoding mistakes can silently skew AE/AF logic.
- Enum/value misuse:
  - `header.type` must match payload struct; mismatch is easy to introduce in block-building code.
- Sampling config pitfalls:
  - AE skip/offset combinations can unintentionally drop Bayer channels (explicitly documented).
- Bounds/validation:
  - Zone counts, weights, mesh dimensions/page selections require strict range checks.
- Potential doc inconsistency:
  - `scale_bottom/scale_top` comments repeat value `4` in progression; callers should verify actual accepted values in driver implementation.

### Study notes
- Treat this file as authoritative wire-format spec, not algorithm implementation.
- When implementing parsers/builders, model each block as:
  1. typed header,
  2. validated ranges,
  3. explicit fixed-point conversion helpers.
- Add dedicated tests for:
  - stats decoding (all packed formats),
  - AE/AWB zone indexing (raster order),
  - mesh table packing/unpacking and alpha blending inputs,
  - total payload sizing against `MALI_C55_PARAMS_MAX_SIZE`.

