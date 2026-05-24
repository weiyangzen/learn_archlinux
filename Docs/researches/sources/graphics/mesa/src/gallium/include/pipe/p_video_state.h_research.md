# Research: sources/graphics/mesa/src/gallium/include/pipe/p_video_state.h

Source group: `group-021217-0d91b3ea5d6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/include/pipe/p_video_state.h`

**Purpose**
- Central Gallium video API state header: defines codec-neutral base descriptors plus codec-specific decode/encode/VPP parameter structs and capability bitfields.
- Acts as the contract between frontend/state tracker code and Gallium video drivers for per-frame submission, DPB/reference management, rate control, metadata, and optional advanced features.

**Important symbols and configuration**
- Global limits/macros: `PIPE_H264_MAX_*`, `PIPE_H265_MAX_*`, `PIPE_AV1_MAX_*`, ROI/move/dirty limits, default framerate/IDR constants.
- Base frame descriptor: `struct pipe_picture_desc` (profile, entrypoint, DRM/protected playback flags, input/output formats, in/out fences).
- Decode descriptors: `pipe_mpeg12_picture_desc`, `pipe_vc1_picture_desc`, `pipe_h264_picture_desc`, `pipe_h265_picture_desc`, `pipe_mjpeg_picture_desc`, `pipe_vp9_picture_desc`, `pipe_av1_picture_desc`.
- Encode descriptors: `pipe_h264_enc_picture_desc`, `pipe_h265_enc_picture_desc`, `pipe_av1_enc_picture_desc`, with sub-structs for sequence/picture/slice/rate-control/DPB.
- Cross-codec encode controls: ROI (`pipe_enc_roi`), dirty rect/map (`pipe_enc_dirty_info`), motion hints (`pipe_enc_move_info`), QP map input (`pipe_enc_qpmap_input_info`), two-pass config (`pipe_enc_two_pass_*`), raw headers (`util_dynarray raw_headers`), feedback metadata (`pipe_enc_feedback_metadata`).
- Capability reporting unions: HEVC/AV1 feature flags, block sizes, range extension, ROI, alignment, dirty/move/QP-map/motion-map/two-pass/SAQ/PSNR/sliced notifications. Many fields use `pipe_enc_feature` tristate (`NOT_SUPPORTED/SUPPORTED/REQUIRED`).

**Dependencies**
- Gallium core/types: `pipe/p_defines.h`, `pipe/p_state.h`, `pipe/p_screen.h`.
- Utility types: `util/format/u_formats.h`, `util/u_hash_table.h`, `util/u_inlines.h`, `util/u_rect.h`, `util/u_dynarray.h`.
- Relies on external core structs/enums like `pipe_video_buffer`, `pipe_resource`, `pipe_video_profile`, `pipe_video_slice_mode`, `pipe_video_feedback_metadata_type`, `pipe_format`.

**Integration role**
- Frontends fill these descriptors from parsed bitstream/app controls, then pass to driver encode/decode entrypoints.
- Drivers consume fields and capability unions to validate/translate to hardware packets.
- DPB/ref list arrays (`dpb`, `ref_list0/1`, `*_idx`) and slice arrays are the main per-frame scheduling/linkage points.
- Fences in `pipe_picture_desc` integrate video jobs into broader GPU sync timeline.

**Risks / sharp edges**
- Large fixed-size arrays (e.g., slices, headers, DPB metadata) require strict bounds checking by callers/drivers.
- Many bitfields and codec flags are spec-sensitive; mismatched interpretation can silently break stream conformance.
- Pointer ownership/lifetime is implicit for many members (`pps/sps` pointers, `pipe_video_buffer*`, raw header buffers, hash tables, resources), so lifetime bugs are possible.
- Similar-but-not-identical H.264/H.265/AV1 structures increase copy/paste and wrong-field usage risk.
- Some comments describe capability constraints that must be enforced externally; header alone does not enforce them.

**Study notes**
- Best reading order: constants/enums → `pipe_picture_desc` → decode structs per codec → shared encode helper structs (ROI/dirty/move/QP/two-pass) → per-codec encode descriptors → capability unions.
- Treat this file as API schema, not implementation: behavior comes from driver/frontend code that populates and validates these structs.

