# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/dxva/gstdxvampeg2decoder.cpp

Source group: `group-024393-440534258533`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../dxva-prelude.h`
- **Purpose:** Shared export/import prelude for the DXVA library API symbols.
- **Important symbols/config:** `GST_DXVA_API` resolves to `GST_API_EXPORT` when `BUILDING_GST_DXVA` is set, otherwise `GST_API_IMPORT`.
- **Dependencies:** `gst/gst.h` for core GStreamer macros.
- **Integration role:** Included by public DXVA headers to keep symbol visibility consistent across shared-library builds.
- **Risks/study notes:** Misconfigured `BUILDING_GST_DXVA` can break symbol export on Windows/shared builds.

### FILE: `.../gstdxva.h`
- **Purpose:** Top-level DXVA include aggregator for the mini-library.
- **Important symbols/config:** Compile-time unstable-API warning unless `GST_USE_UNSTABLE_API` is defined.
- **Dependencies:** Includes `dxva-prelude.h`, `gstdxvatypes.h`, `gstdxvautils.h`, and `gst/gst.h`.
- **Integration role:** Entry include for consumers/internal users of DXVA helper APIs.
- **Risks/study notes:** API explicitly marked unstable; downstream ABI/API churn is expected.

### FILE: `.../gstdxvaav1decoder.cpp`
- **Purpose:** Abstract AV1 DXVA decode bridge from `GstAV1Decoder` callbacks to DXVA submission structures.
- **Important symbols/config:** `GstDxvaAV1DecoderPrivate`, `DXVA_PicParams_AV1`, tile list (`DXVA_Tile_AV1`), `GstDxvaDecodingArgs`, class vfuncs (`configure`, `start_picture`, `end_picture`, etc.).
- **Dependencies:** GStreamer AV1 codec base classes, `gstdxvatypedef.h` DXVA structs, GLib containers (`GPtrArray`), C++ vectors.
- **Integration role:** Converts parsed AV1 sequence/frame/tile state into DXVA buffers, handles negotiation and forwards execution to backend-specific subclass methods.
- **Risks/study notes:** Supports only profile 0 and non-monochrome; heavy field-by-field mapping is correctness-sensitive; `g_assert` on required vfuncs can hard-fail; 128-byte bitstream padding mutates last tile size.

### FILE: `.../gstdxvaav1decoder.h`
- **Purpose:** Public/semipublic abstract class contract for AV1 DXVA decoder implementations.
- **Important symbols/config:** GObject type macros, class vfunc table (configure/new/duplicate/get_picture_id/start/end/output), `gst_dxva_av1_decoder_get_type`.
- **Dependencies:** `gstav1decoder.h`, `gstdxvatypes.h`, `dxva-prelude.h`.
- **Integration role:** Defines subclass interface used by platform backends (e.g., D3D11/D3D12-specific elements).
- **Risks/study notes:** Vfunc completeness is mandatory at runtime (`g_assert` in .cpp); interface stability tied to unstable DXVA lib.

### FILE: `.../gstdxvah264decoder.cpp`
- **Purpose:** Abstract H.264 DXVA bridge from parsed SPS/PPS/slices into DXVA H.264 parameter/slice buffers.
- **Important symbols/config:** `DXVA_PicParams_H264`, `DXVA_Qmatrix_H264`, `DXVA_Slice_H264_Short`, helper mapping functions from SPS/PPS/slice header.
- **Dependencies:** `GstH264Decoder`, DPB APIs, `gstdxvatypedef.h`, C++ vectors.
- **Integration role:** Negotiates output format (currently 8-bit 4:2:0 only), tracks stream changes, builds reference lists and IQ matrices, submits via subclass `end_picture`.
- **Risks/study notes:** Non-4:2:0 or higher bit-depth rejected; DPB/reference packing limited to DXVA constraints; bitstream padded to 128-byte boundary by extending last slice size.

### FILE: `.../gstdxvah264decoder.h`
- **Purpose:** Abstract class definition for H.264 DXVA backend implementations.
- **Important symbols/config:** Vfuncs include `duplicate_picture` (for field handling), `get_picture_id`, `configure`, `end_picture`.
- **Dependencies:** `gsth264decoder.h`, DXVA common types.
- **Integration role:** Contract layer between codec parser state machine and hardware-specific execution path.
- **Risks/study notes:** Header exposes callback ABI surface; mismatch with implementation expectations can crash/assert.

### FILE: `.../gstdxvah265decoder.cpp`
- **Purpose:** Abstract HEVC/H.265 DXVA adapter translating SPS/PPS/slice/DPB state into DXVA HEVC packets.
- **Important symbols/config:** `DXVA_PicParams_HEVC`, `DXVA_Qmatrix_HEVC`, `DXVA_Slice_HEVC_Short`, `submit_iq_data` gate for optional scaling list submission.
- **Dependencies:** `GstH265Decoder`, DPB/reference sets, `gstdxvatypedef.h`.
- **Integration role:** Handles renegotiation on resolution/bitdepth/interlace/chroma changes, fills reference picture sets (ST/LT), and dispatches assembled decode args to subclass.
- **Risks/study notes:** Unsupported chroma formats rejected; interlace inference depends on VUI/profile flags; reference-index mapping is subtle and easy to break; mandatory vfunc asserts.

### FILE: `.../gstdxvah265decoder.h`
- **Purpose:** Abstract HEVC DXVA class API.
- **Important symbols/config:** Vfuncs for configure/new/start/end/output plus `get_picture_id`.
- **Dependencies:** `gsth265decoder.h`, DXVA type/prelude headers.
- **Integration role:** Backend extension point for concrete Windows hardware decoders.
- **Risks/study notes:** No `duplicate_picture` here (unlike H.264/VP9); implementers must match expected lifecycle semantics from .cpp.

### FILE: `.../gstdxvampeg2decoder.cpp`
- **Purpose:** Abstract MPEG-2 DXVA bridge mapping sequence/picture/slice data to legacy DXVA MPEG-2 structs.
- **Important symbols/config:** `DXVA_PictureParameters`, `DXVA_QmatrixData`, `DXVA_SliceInfo`, helpers `_pack_f_codes`, `_pack_pce_elements`, optional `disable_postproc`.
- **Dependencies:** `GstMpeg2Decoder`, MPEG parser structs, `gstdxvatypedef.h`.
- **Integration role:** Negotiates NV12 output, manages field/frame handling and refs, computes per-slice macroblock counts at submit time, forwards to subclass.
- **Risks/study notes:** Only Main/Simple profile accepted; slice MB count reconstruction depends on monotonic offsets; optional postproc disable is backend compatibility knob (notably D3D12 comment).

### FILE: `.../gstdxvampeg2decoder.h`
- **Purpose:** Abstract class contract for MPEG-2 DXVA decoder backends.
- **Important symbols/config:** Standard vfunc table plus exported `gst_dxva_mpeg2_decoder_disable_postproc`.
- **Dependencies:** `gstmpeg2decoder.h`, common DXVA types.
- **Integration role:** Public control surface for backend behavior tweak (`disable_postproc`) and decode lifecycle callbacks.
- **Risks/study notes:** `disable_postproc` is side-effectful state; callers should invoke before active decoding starts.

### FILE: `.../gstdxvatypedef.h`
- **Purpose:** Local DXVA type/struct definitions used cross-platform (including non-Windows builds) for codec parameter packing.
- **Important symbols/config:** Windows-like primitive typedefs under non-Windows, `#pragma pack(push, ..., 1)`, full struct definitions for H264/HEVC/MPEG2/VP8/VP9/AV1 picture/slice/IQ data.
- **Dependencies:** `windows.h` on Windows; GLib macros (`G_BEGIN_DECLS`/`G_END_DECLS`).
- **Integration role:** Core ABI bridge enabling the decoders to construct exact DXVA memory layouts without pulling Windows SDK headers everywhere.
- **Risks/study notes:** Packed bitfields are compiler/ABI-sensitive; any layout mismatch will cause decode failures; this file is high-impact and should be validated against Microsoft DXVA specs when modified.

### FILE: `.../gstdxvatypes.h`
- **Purpose:** Common DXVA-facing GStreamer types/enums shared by all decoder wrappers.
- **Important symbols/config:** `GstDxvaDecodingArgs` buffer bundle, `GstDxvaCodec` enum, `gst_dxva_resolutions` static table.
- **Dependencies:** `gst/gst.h`, `dxva-prelude.h`.
- **Integration role:** Uniform argument carrier from codec adapters to concrete backend decode submission code.
- **Risks/study notes:** `gst_dxva_resolutions` is a fixed list and may become stale relative to newer hardware capabilities.

### FILE: `.../gstdxvautils.cpp`
- **Purpose:** Utility conversion for DXVA codec enum to human-readable string.
- **Important symbols/config:** `gst_dxva_codec_to_string`.
- **Dependencies:** `gstdxvautils.h`.
- **Integration role:** Logging/diagnostic helper shared by plugins.
- **Risks/study notes:** Uses `g_assert_not_reached()` on unknown enum; unexpected values crash in debug/assert-enabled environments.

### FILE: `.../gstdxvautils.h`
- **Purpose:** Public declaration of DXVA utility helpers.
- **Important symbols/config:** Exported `gst_dxva_codec_to_string`.
- **Dependencies:** `gstdxvatypes.h`, `dxva-prelude.h`.
- **Integration role:** Thin API surface for codec-name rendering.
- **Risks/study notes:** Minimal; stability follows unstable DXVA lib policy.

### FILE: `.../gstdxvavp8decoder.cpp`
- **Purpose:** Abstract VP8 DXVA adapter that translates frame/parser state into `DXVA_PicParams_VP8` plus one short slice descriptor.
- **Important symbols/config:** Reference frame mapping (alt/golden/last), segmentation/copy helpers, 128-byte bitstream padding in `end_picture`.
- **Dependencies:** `GstVp8Decoder`, `GstVp8Parser`, `gstdxvatypedef.h`.
- **Integration role:** End-to-end per-frame packing path for VP8 hardware decode; delegates actual device submission/output to subclass vfuncs.
- **Risks/study notes:** No explicit profile gating in shown code; correctness hinges on parser-derived probabilities/segmentation fields and reference IDs returned by backend.

### FILE: `.../gstdxvavp8decoder.h`
- **Purpose:** Abstract VP8 DXVA class interface.
- **Important symbols/config:** Vfuncs for configure/new/get_picture_id/start/end/output.
- **Dependencies:** `gstvp8decoder.h`, DXVA common headers.
- **Integration role:** Backend contract for VP8 hardware decode integration.
- **Risks/study notes:** Missing or inconsistent vfunc implementations will fail via assertions in call sites.

### FILE: `.../gstdxvavp9decoder.cpp`
- **Purpose:** Abstract VP9 DXVA adapter mapping frame header/DPB state to `DXVA_PicParams_VP9`.
- **Important symbols/config:** `last_frame_width/height/show_frame` tracking for `use_prev_in_find_mv_refs`, duplicate-picture hook, segmentation/loop filter/reference copy helpers.
- **Dependencies:** `GstVp9Decoder`, VP9 DPB APIs, `gstdxvatypedef.h`.
- **Integration role:** Negotiates NV12 (profile 0) or P010 (profile 2), builds per-picture params and one slice descriptor, then submits through subclass callbacks.
- **Risks/study notes:** Unsupported VP9 profiles rejected; motion-vector reuse flag has stateful logic and can regress if frame-state bookkeeping changes.

### FILE: `.../gstdxvavp9decoder.h`
- **Purpose:** Abstract VP9 DXVA class API.
- **Important symbols/config:** Includes `duplicate_picture` vfunc in addition to standard configure/start/end/output hooks.
- **Dependencies:** `gstvp9decoder.h`, DXVA common headers.
- **Integration role:** Defines backend implementation seam for VP9 decode path.
- **Risks/study notes:** API surface parallels AV1/H264 patterns; maintain callback contract consistency across decoders.

### FILE: `.../meson.build`
- **Purpose:** Build script for the DXVA gst-lib (`gstdxva-<api_version>`), docs/GIR metadata, and dependency override.
- **Important symbols/config:** `dxva_sources`, `dxva_headers`, compile args (`GST_USE_UNSTABLE_API`, `BUILDING_GST_DXVA`, log domain), `cpp_std=c++11`, non-Windows early `subdir_done()` when GIR off.
- **Dependencies:** Links against `gstvideo_dep` and `gstcodecs_dep`; optional `gnome.generate_gir`.
- **Integration role:** Produces shared library, registers `gstdxva_dep` for internal use, and intentionally keeps headers non-installed (non-public API comment).
- **Risks/study notes:** Platform gating means non-Windows builds may skip DXVA library unless GIR generation path is active; this affects cross-platform source indexing and CI expectations.

