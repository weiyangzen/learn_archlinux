# Research: sources/graphics/mesa/src/nouveau/headers/nvidia/video/nvdec_drv.h

Source group: `group-021697-b9a96d460c72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/nouveau/headers/nvidia/video/nvdec_drv.h`

- **Purpose**
  - Hardware-facing NVDEC interface header for Nouveau’s NVIDIA video decode path.
  - Defines the binary layout of per-codec picture parameter blocks, encryption metadata, status surfaces, and buffer-sizing macros used by driver/firmware/HW decode engines.
  - Serves as an ABI contract: field order, bit widths, and alignment are critical.

- **Important symbols/configuration**
  - Core alignment/macros: `ALIGN_UP`, `NVDEC_ALIGN`, codec IDs (`NVDEC_CODEC_*`), max MPEG2 slice count.
  - DRM/encryption configuration:
    - AES mode enums and packed flag helpers (`AES_SET_FLAG`, `AES_GET_FLAG`, `AES_GET_DRM_MODE`).
    - DRM presets (`DRM_WIDEVINE`, `DRM_MARLIN_*`, etc.).
    - Subsample map types: `nvdec_ssm_s`, `nvdec_pass2_otf_ext_s`, `nvdec_pass1_input_data_s`, `nvdec_pass1_output_data_s`.
  - Per-codec picture structs (major integration points):
    - `nvdec_hevc_pic_s` (+ `v1/v2/v3` extensions), `nvdec_vp9_pic_s`, `nvdec_av1_pic_s`.
    - Legacy paths: `nvdec_h264_pic_s`, `nvdec_vc1_pic_s`, `nvdec_mpeg2_pic_s`, `nvdec_mpeg4_pic_s`, `nvdec_vp8_pic_s`.
    - New duplicate H.264 form: `nvdec_new_h264_pic_s`.
  - Status/debug surfaces:
    - `nvdec_status_s` (+ HEVC/VP9 unions), `external_mv_s`, `nvdec_crc_s`, `nvdec_ecdma_config_s`.
  - Codec-specific context payloads:
    - VP9 entropy/context tables and counters (`nvdec_vp9EntropyProbs_t`, `nvdec_vp9EntropyCounts_t`).
    - AV1 tile/film-grain/support structs and large buffer-size macros (`AV1_*_BUF_SIZE`).

- **Dependencies and assumptions**
  - Minimal C-header dependencies (self-contained typedefs/macros), but heavy implicit dependency on:
    - NVDEC microcode expectations.
    - Hardware register/programming manuals.
    - Caller code that fills these structs with exact units (often “in 256-byte units”) and alignment guarantees (128-bit key/IV, 256-byte surfaces).
  - Uses many C bitfields; layout assumptions are compiler/ABI sensitive.

- **Integration role**
  - Consumed by decode submission code to marshal parsed bitstream metadata into HW-readable control blocks.
  - Couples parser output (SPS/PPS/frame headers/tile data/encryption state) to NVDEC execution.
  - Drives allocation sizing for scratch/filter/histogram/MV/segment/tile buffers across HEVC/VP9/AV1 pipelines.

- **Risks**
  - **ABI fragility**: changing field order/type/bitfield width can silently break decode or security paths.
  - **Bitfield portability**: compiler/endianness/packing differences can corrupt control words.
  - **Unit confusion**: many offsets are in 256-byte units, not bytes.
  - **Reserved fields**: comments indicate pending cleanup; nonzero garbage in reserved bits may trigger undefined HW behavior.
  - **Security path complexity**: SSM/pattern-mode/pass1-pass2 coupling is easy to misconfigure, especially padding/CTS/mode interactions.
  - **Duplication drift**: `nvdec_h264_pic_s` and `nvdec_new_h264_pic_s` are near-duplicates and can diverge.

- **Study notes**
  - Read this file as an interface spec, not algorithmic code.
  - Map each struct to where Nouveau fills it before kick-off; verify offsets/strides/flags against per-codec parser output.
  - Pay special attention to:
    - encryption/DRM packing macros,
    - HEVC `v1/v2/v3` extension usage by generation,
    - AV1 buffer-size macros and tile/substream handling,
    - status/error-recovery fields (`error_*`, slice EC settings).

