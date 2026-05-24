# Research: sources/multimedia/ffmpeg/libavcodec/mpegvideo_motion.c

Source group: `group-023361-0877fe58d35e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/mpegvideo_dec.c`

- **Purpose**: shared MPEG-family decode core for frame lifecycle, reference-picture management, motion compensation dispatch (including lowres), and macroblock reconstruction (MC + dequant + IDCT).
- **Important symbols/configuration**:
  - Init/lifecycle: `ff_mpv_decode_init`, `ff_mpv_decode_close`, `ff_mpeg_flush`.
  - Thread sync/context: `ff_mpeg_update_thread_context`, `ff_mpv_common_frame_size_change`.
  - Picture allocation: `alloc_picture`, `alloc_dummy_frame`, `ff_mpv_alloc_dummy_frames`.
  - Frame boundaries: `ff_mpv_frame_start`, `ff_mpv_frame_end`.
  - Reconstruction: `ff_mpv_reconstruct_mb`, `mpv_reconstruct_mb_internal`.
  - Lowres MC path: `hpel_motion_lowres`, `mpeg_motion_lowres`, `MPV_motion_lowres`, `chroma_4mv_motion_lowres`.
  - Chroma MC helpers from `H264_CHROMA_MC(...)` macro, including C fallbacks overriding some ASM slots for lowres safety.
- **Dependencies**:
  - DSP/context tables (`idsp`, `hdsp`, `qdsp`, `vdsp`, `h264chroma`), thread-progress APIs, frame pool/refstruct APIs.
  - Cross-module calls: `ff_mpv_motion`, `ff_mpeg4_decode_studio`, `ff_wmv2_add_mb`, `ff_draw_horiz_band`.
- **Integration role**:
  - Sits between codec-specific bitstream parsers and generic frame buffers; consumes parsed MB syntax (`mv`, `mv_type`, `mb_intra`, `qscale`) and writes reconstructed pixels.
  - Coordinates reference frames (`last/next/cur`) and thread-safe progress signaling.
- **Risks / fragile areas**:
  - Dense format branching (`H261/H263/MPEG1/2/MPEG4`, 420/422/444, field/frame, lowres).
  - Edge-emulation boundary math is subtle and error-prone.
  - Thread-context memcpy ranges rely on struct layout assumptions.
  - Dummy-reference allocation for non-key starts can mask upstream stream issues.
- **Study notes**:
  - Trace one frame through: `frame_start` -> `reconstruct_mb` -> `frame_end`.
  - Compare lowres vs fullres reconstruction paths to understand where behavior diverges.
  - Map `mv_type` branches to motion routines and chroma handling rules.

## `sources/multimedia/ffmpeg/libavcodec/mpegvideo_enc.c`

- **Purpose**: generic MPEG-video encoder engine covering init/validation, motion estimation, MB mode decision, DCT quantization, bitstream emission, VBV/rate control, frame reordering, and cleanup.
- **Important symbols/configuration**:
  - Public lifecycle/API: `ff_mpv_encode_init`, `ff_mpv_encode_picture`, `ff_mpv_encode_end`.
  - Core pipeline: `load_input_picture` -> `set_bframe_chain_length`/`select_input_picture` -> `encode_picture` -> `encode_thread`.
  - MB coding: `encode_mb_internal`, `encode_mb`, `encode_mb_hq`, `mpv_reconstruct_mb`.
  - Quantization: `dct_quantize_c`, `dct_quantize_trellis_c`, `dct_quantize_refine`, `clip_coeffs`, `dct_single_coeff_elimination`.
  - Rate/QP: `estimate_qp`, `update_qscale`, `init_qscale_tab`, VBV retry loop in `ff_mpv_encode_picture`.
  - Tables/matrices: `ff_convert_matrix`, `init_matrices`, `ff_write_quant_matrix`.
- **Dependencies**:
  - Broad codec-specific hooks (H.261/H.263/MPEG-1/2/4/MSMPEG4/MJPEG/SpeedHQ/RV20).
  - Shared MPV core (`ff_mpv_common_init`, duplicate contexts, picture pool/accessories).
  - Rate control and DSP subsystems (`ff_rate_control_*`, ME compare/init, FDCT/IDCT/PixelBlock/QPel DSP).
- **Integration role**:
  - Main bridge from `AVCodecContext` encode API to per-codec header writers and MB syntax emitters.
  - Handles slice-thread fanout/merge and packet assembly (including side data and CPB metadata).
- **Risks / fragile areas**:
  - Very high branch complexity across codecs and compliance constraints.
  - VBV re-encode path must correctly roll back state (`time_base`, rounding, lambda tables).
  - Buffer growth and partition bitstream management can fail under large frames.
  - Shared/non-shared input frame handling (`INPLACE_OFFSET`) is sensitive to stride/alignment.
  - Mode-RD paths (`FF_MB_DECISION_RD`, `QP_RD`, skip-RD) rely on careful context backup/restore.
- **Study notes**:
  - Read top-down from `ff_mpv_encode_picture` to understand control flow before diving into MB internals.
  - Build a map of candidate MB types to selected MV tables and motion modes.
  - Separately study “init/validation”, “motion+mode decision”, and “bitstream+VBV” phases.

## `sources/multimedia/ffmpeg/libavcodec/mpegvideo_motion.c`

- **Purpose**: shared motion-compensation implementation for MPEG-video family (halfpel/qpel, field/frame MVs, OBMC, chroma rounding, edge emulation).
- **Important symbols/configuration**:
  - Entry point: `ff_mpv_motion`.
  - Core dispatch: `mpv_motion_internal` by `mv_type` (`16x16`, `8x8`, `FIELD`, `16x8`, `DMV`).
  - Pixel ops: `hpel_motion`, `qpel_motion`, `mpeg_motion_internal`, `mpeg_motion_field`.
  - Special paths: `apply_obmc`, `apply_8x8`, `chroma_4mv_motion`, `prefetch_motion`.
- **Dependencies**:
  - DSP tables for pixel ops and qpel ops, edge emulation (`vdsp`), and optional codec-specific helpers (`ff_mpeg4_mcsel_motion`, `ff_mspel_motion`, `ff_h261_loop_filter`).
- **Integration role**:
  - Used by reconstruction logic (decoder and encoder-side reconstruction) to generate predicted luma/chroma blocks from reference frames.
  - Encapsulates format-specific chroma MV rules and interlaced-field behavior.
- **Risks / fragile areas**:
  - Boundary/clip logic differs by codec and bug-workaround flags.
  - Field/parity handling (`field_select`, `bottom_field`, `picture_structure`) is easy to mis-handle.
  - `CONFIG_SMALL` alters behavior and reachable assertions/paths.
- **Study notes**:
  - Create a matrix of `{mv_type x codec-mode x qpel/hpel}` to track which function path executes.
  - Focus on chroma MV derivation differences (H.263/H.261/MPEG1 and 420/422/444 shifts).
  - Verify edge-emulation buffer layout assumptions when tracing memory accesses.

