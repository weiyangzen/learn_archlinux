# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/video/nvenc_drv.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/nouveau/headers/nvidia/video/nvenc_drv.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/nouveau/headers/nvidia/video/nvenc_drv.h/chunk-09072cd0c3ab-00001-of-00002_research.md` |
| 2 | 262144-275485 | `Docs/researches/chunks/sources/graphics/mesa/src/nouveau/headers/nvidia/video/nvenc_drv.h/chunk-09072cd0c3ab-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-09072cd0c3ab-00001-of-00002`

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

### Chunk 2: `chunk-09072cd0c3ab-00002-of-00002`

## `sources/graphics/mesa/src/nouveau/headers/nvidia/video/nvenc_drv.h` (chunk `00002/00002`)

### Purpose
This chunk is the tail of an autogenerated NVENC hardware-interface header for class `NV_C9B7`. It documents MMIO/pushbuffer method IDs and shared constants used by Nouveau’s NVENC path, especially reference-frame address setup and encoder-side error/telemetry sizing.

### Important symbols / configuration
- Reference picture setters (`SetInRefPic0` … `SetInRefPic15`):
  - Macros `NV_C9B7_NVENC_SETIN_REFPIC{N}` at `0x400`..`0x43c` (stride `0x4`).
  - Field macro `..._OFFSET 31:0`.
  - Comments state these carry the upper 32 bits of a 40-bit buffer offset (implies lower bits are supplied elsewhere).
- Motion-estimation output predictor data:
  - `NV_C9B7_NVENC_SETOUT_MEPRED_DATA 0x0000073c`.
- Shared sizing constants:
  - `TEB_BUF_SIZE (256 * 1024)`.
  - `HIST_BLOCK_SIZE 192`.
  - Codec hist sizes: `H264_HIST_BLOCK_SIZE 224`, `H265/VP9` aliased to same, `AV1` currently aliased and explicitly marked “subject to change”.
- Error codes (H.264 application-specific):
  - `NvC9B7EncErrorH264ApptimerExpired 0x30000001`
  - `...InvalidInput 0x30000002`
  - `...HwerrInterrupt 0x30000003`
  - `...BadMagic 0x30000004`
- Appendix “KEY” legend explains access/type suffix notation used across the header (`-W-4R`, `UF`, etc.).

### Dependencies
- Depends on external command submission logic that writes these method IDs to NVENC class `C9B7`.
- Implies companion definitions (not in this chunk) for:
  - lower bits of 40-bit addresses,
  - object/class setup,
  - codec-specific command streams and status parsing.

### Integration role
- Acts as the contract layer between Nouveau driver code and NVENC firmware/hardware method interface.
- Driver code building encode jobs must map reference surfaces and write the matching `SETIN_REFPIC*` methods in DPB/reference order expected by firmware.
- Constants (`TEB_BUF_SIZE`, `*_HIST_BLOCK_SIZE`) likely size shared buffers and stats payload parsing in encode pipeline code.

### Risks / gotchas
- 40-bit address split is easy to misprogram; wrong high/low pairing can silently reference wrong memory.
- `SetInRefPic0..15` count/order must match codec DPB semantics; off-by-one mapping can cause corruption or degraded motion estimation.
- `AV1_HIST_BLOCK_SIZE` explicitly unstable; hardcoding parser layouts against this may break with firmware/header updates.
- Error namespace shown is H.264-only here; consumers must not overgeneralize these codes to all codecs.

### Study notes
- Next read targets: call sites writing `NV_C9B7_NVENC_SETIN_REFPIC*`, and any macros/functions handling 40-bit GPU VA packing.
- Verify how `TEB_BUF_SIZE` and `*_HIST_BLOCK_SIZE` are consumed (allocation vs parser assumptions).
- Cross-check whether newer classes (non-`C9B7`) duplicate or diverge in ref-pic method layout and hist sizing.
