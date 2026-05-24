## CHUNK Notes — `sources/graphics/mesa/src/nouveau/headers/nvidia/video/nvenc_drv.h` (bytes 0–262144)

### Purpose
This chunk is a hardware/firmware interface header for NVIDIA NVENC class `NV_C9B7_NVENC`.  
It defines the driver-to-microcode ABI: picture setup structs, codec-specific control blocks, status/statistics buffers, and method register contracts (offset-setting commands).

### Important symbols and configuration
- **Version/ABI guard**
  - `NV_NVENC_DRV_MAGIC_VALUE` (and legacy `NV_MSENC_DRV_MAGIC_VALUE`) encode class/version/revision compatibility.
  - Critical for driver/firmware handshake (`magic` field in top-level setup structs).

- **Top-level per-codec setup structs**
  - `nvenc_h264_drv_pic_setup_s` (512 bytes)
  - `nvenc_h265_drv_pic_setup_s` (1024 bytes with padding)
  - `nvenc_vp8_drv_pic_setup_s` (512 bytes)
  - `nvenc_av1_drv_pic_setup_s` (768 bytes)
  - `typedef nvenc_av1_drv_pic_setup_s nvenc_vp9_drv_pic_setup_s` (Orin VP9 sharing AV1 class path)

- **Per-picture control decomposition**
  - Surface layout/config (`*_surface_cfg_s`)
  - SPS/PPS or seq/frame header data (`*_sps_data_s`, `*_pps_data_s`, `nvenc_av1_seq_hdr_data_s`, `nvenc_av1_frame_hdr_data_s`)
  - Rate-control blocks (`*_rc_s`)
  - Picture-level control (`*_pic_control_s`)
  - Slice/tile control arrays (`*_slice_control_s`, `nvenc_av1_tile_control_s`)
  - ME/MD/Quant blocks (`*_me_control_s`, `*_md_control_s`, `*_quant_control_s`)
  - Weighted prediction table (`nvenc_pred_weight_table_s`)

- **Cross-cutting RC/lookahead macros**
  - `NVENC_QRES_FLAG_*`
  - `NVENC_LOOKAHEAD_INFO1`, `NVENC_LOOKAHEAD_INFO2`
  - `NVENC_RC_HRD_*`, `NVENC_RC_FIXED_PBRATIO`
  - `NVENC_VBR_INIT_BAVG`, `NVENC_RC_INIT_COMPLEXITY`

- **Status/statistics outputs**
  - Per-frame stats: `nvenc_pic_stat_s`, `nvenc_h265_pic_stat_s`, `nvenc_av1_pic_stat_s`, `nvenc_vp9_pic_stat_s`, `nvenc_vp8_stat_data_s`
  - Per-slice/tile/mpec/aq/fifo stats: `nvenc_*_slice_stat_s`, `nvenc_*_mpec_stat_s`, `nvenc_*_aq_stat_s`, `nvenc_*_stats_fifo_s`
  - Large aggregate buffers: `nvenc_stat_data_s`, `nvenc_h265_stat_data_s`, `nvenc_av1_stat_data_s`

- **Error model**
  - `ERROR_CODES` enum (timeouts, bad offsets, HW/module failures, RC errors, overflow paths).

- **Method register contract (documented, not executable code)**
  - `SetControlParams`, `SetPictureIndex`, and many `SetIn*`/`SetOut*` methods for binding physical buffer offsets (40-bit addressing split via method fields).
  - Chunk ends mid-method documentation (`SetOutMEPredData` section incomplete in this chunk).

### Dependencies
- Depends on compiler bitfield layout assumptions and exact struct packing/size comments.
- Depends on external driver command stream that programs method registers and allocates buffers with required alignment.
- Depends on codec-specific firmware understanding of offsets/indexed sub-structures.
- Implicit dependency on referenced NVENC hardware docs/spec behaviors (e.g., H.264/H.265 syntax constraints, lookahead semantics).

### Integration role
- Central ABI contract between nouveau-side NVENC command submission and NVIDIA NVENC falcon microcode.
- Shared schema for:
  - Input surfaces/reference surfaces
  - Encoding policy knobs (ME/MD/RC)
  - Runtime outputs (bitstream placement + telemetry/statistics)
- Enables multi-codec support in one class by swapping codec-specific top-level structs and control flags.

### Risks and sharp edges
- **Bitfield/packing fragility**: compiler/ABI differences can silently break HW programming.
- **Offset correctness**: many fields are byte offsets into monolithic buffers; bad values map directly to `E_*_OFFSET` failures or corruption.
- **Alignment constraints**: multiple blocks require 256B or 64B alignment; violations are high-risk.
- **Version mismatch**: wrong `magic` value can invalidate all downstream interpretation.
- **Feature flags vs. HW support**: many fields marked “not supported/reserved/deprecated”; enabling blindly can cause undefined behavior.
- **Size coupling**: comments indicate firmware DMA read granularity assumptions (e.g., padded to specific sizes).

### Study notes
- Build a map of each top-level `*_drv_pic_setup_s` to its subordinate offsets/indexed arrays first; that is the core mental model.
- Treat this header as a binary protocol spec, not normal C API.
- For deeper analysis, next chunk likely continues method register definitions and may complete command-space coverage.
