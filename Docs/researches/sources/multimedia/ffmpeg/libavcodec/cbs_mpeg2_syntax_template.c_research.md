# Research: sources/multimedia/ffmpeg/libavcodec/cbs_mpeg2_syntax_template.c

Source group: `group-023316-e872f3803032`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/cbs_mpeg2.h`
- **Purpose:** Declares MPEG-2 coded-bitstream (CBS) raw syntax structs, start-code/extension constants, and per-stream parser context.
- **Important symbols/config:** `MPEG2_START_*`, `MPEG2_EXTENSION_*`, `MPEG2_START_IS_SLICE()`, raw structs like `MPEG2RawSequenceHeader`, `MPEG2RawSlice`, `MPEG2RawExtensionData`, and `CodedBitstreamMPEG2Context`.
- **Dependencies:** `libavutil/buffer.h` (`AVBufferRef`) for ownership of variable-length payloads (user data, slice payload, extra info).
- **Integration role:** Data contract between MPEG-2 syntax readers/writers and generic CBS framework; captures both fixed fields and codec state derived across headers.
- **Risks:** Multiple optional buffers require strict ref/unref discipline; context fields (`horizontal_size`, scalability flags, offsets count) must be kept coherent across header parse order.
- **Study notes:** Read this first to map every syntax element name used by template macros in `cbs_mpeg2_syntax_template.c`.

### `sources/multimedia/ffmpeg/libavcodec/cbs_mpeg2_syntax_template.c`
- **Purpose:** Implements MPEG-2 syntax element read/write routines via macro templating (`READ`/`WRITE` expansion in wrapper TU).
- **Important symbols/config:** `FUNC(sequence_header)`, `FUNC(extension_data)`, `FUNC(slice_header)`, `FUNC(extra_information)`, and context updates in `CodedBitstreamMPEG2Context`.
- **Dependencies:** CBS bit I/O helper macros (`ui`, `uir`, `marker_bit`, `nextbits`, `CHECK`, etc.) provided by includer.
- **Integration role:** Converts raw bitstream fields into `MPEG2Raw*` structs and back; drives extension dispatch by `extension_start_code_identifier`.
- **Risks:** Unsupported extensions return `AVERROR_PATCHWELCOME`; state-dependent parsing (slice extension fields, picture display offsets) can break if previous headers were absent/malformed.  
- **Study notes:** Notable oddity: chroma intra quant matrix branch writes `intra_quantiser_matrix[i]` (not chroma array), worth verifying against spec/intent.

### `sources/multimedia/ffmpeg/libavcodec/cbs_sei.c`
- **Purpose:** Core CBS SEI engine shared across H.264/H.265/H.266: templated read/write glue plus SEI message list management APIs.
- **Important symbols/config:** `SEI_FUNC` macro family, `ff_cbs_sei_alloc_message_payload`, `ff_cbs_sei_add_message`, `ff_cbs_sei_find_message`, descriptor tables (`cbs_sei_common_types`, `cbs_sei_h274_types`).
- **Dependencies:** `cbs_h264.h`, `cbs_h265.h`, `cbs_h266.h`, `refstruct` APIs, CBS unit insertion/allocation helpers.
- **Integration role:** Handles SEI NAL placement (prefix/suffix), allocates payload structs by descriptor, and dispatches per-type parse/write callbacks from template-generated functions.
- **Risks:** Message deletion is O(n) per delete (`memmove`); correctness depends on payload_ref ownership conventions; prefix/suffix validity flags exist in descriptors but add-path relies on caller discipline.
- **Study notes:** File is dual-pass template instantiation (read then write) plus runtime container utilities; treat as control plane around `cbs_sei_syntax_template.c`.

### `sources/multimedia/ffmpeg/libavcodec/cbs_sei.h`
- **Purpose:** Public internal header for SEI raw payload structs, descriptor ABI, and message-list helper APIs.
- **Important symbols/config:** `SEIRawMessage`, `SEIRawMessageList`, `SEIMessageState`, `SEIMessageTypeDescriptor`, `SEI_MESSAGE_TYPE_END`.
- **Dependencies:** `cbs.h`, `sei.h`, `GetBitContext`/`PutBitContext` forward decls.
- **Integration role:** Shared type schema used by codec-specific SEI units (H264/H265/H266) and generic SEI parser/writer.
- **Risks:** Payload pointers can be raw or refcount-backed (`payload_ref`, `data_ref`), so callers must match allocation/free path exactly.
- **Study notes:** `prefix`/`suffix` capability lives in descriptors and should be checked when adding new message types.

### `sources/multimedia/ffmpeg/libavcodec/cbs_sei_syntax_template.c`
- **Purpose:** Syntax implementations for common/H.274 SEI payload bodies plus generic message/message-list framing.
- **Important symbols/config:** `SEI_FUNC(...)` handlers (filler, user_data, decoded_picture_hash, film_grain, etc.), `FUNC(message)`, `FUNC(message_list)`.
- **Dependencies:** Macro-provided bit read/write primitives, `ff_cbs_sei_find_type`, `ff_cbs_h2645_read_more_rbsp_data`.
- **Integration role:** Encodes/decodes payload bytes, extension bits/trailing bits, and iterates variable-length SEI messages in RBSP.
- **Risks:** Two-pass write path for payload sizing is subtle; malformed payload sizes are rejected but edge cases around extension/trailing bits are easy to regress.
- **Study notes:** Unknown payload types are preserved as opaque bytes, which is useful for passthrough compatibility.

### `sources/multimedia/ffmpeg/libavcodec/cbs_vp8.c`
- **Purpose:** VP8 CBS implementation with uncompressed-header bit parsing and custom boolean decoder for compressed header.
- **Important symbols/config:** `CBSVP8BoolDecoder`, `cbs_vp8_bool_decoder_read_*`, `cbs_vp8_read_unit`, `ff_cbs_type_vp8`.
- **Dependencies:** `cbs_vp8_syntax_template.c`, external `ff_vp8_token_update_probs`, generic CBS fragment/unit APIs.
- **Integration role:** Splits packet to one unit, decodes VP8 headers, then exposes remaining partition data via `VP8RawFrame.data`.
- **Risks:** Writer/assembler unimplemented (`AVERROR_PATCHWELCOME`), so round-trip editing is read-only; bool decoder math is bit-precise and fragile to off-by-one bugs.
- **Study notes:** Header parsing is split between little-endian bitreader (frame tag) and bool decoder (compressed header).

### `sources/multimedia/ffmpeg/libavcodec/cbs_vp8.h`
- **Purpose:** VP8 raw header/frame structs and basic constants for start code and frame type.
- **Important symbols/config:** `VP8RawFrameHeader` (segmentation, LF deltas, probs, MV probs), `VP8RawFrame`.
- **Dependencies:** `cbs.h`, `AVBufferRef`.
- **Integration role:** Canonical in-memory representation filled by VP8 CBS parser.
- **Risks:** Large probability/update matrices increase initialization/consistency burden.
- **Study notes:** Field naming closely tracks VP8 spec sections; useful mapping reference for template macros.

### `sources/multimedia/ffmpeg/libavcodec/cbs_vp8_syntax_template.c`
- **Purpose:** VP8 syntax decode template for frame tag and compressed header trees.
- **Important symbols/config:** `update_segmentation`, `mode_ref_lf_deltas`, `quantization_params`, `update_token_probs`, `update_mv_probs`.
- **Dependencies:** Bool-coder macros (`bc_f`, `bc_b`, `bc_ss`, etc.) and `ff_vp8_token_update_probs`.
- **Integration role:** Encodes VP8 conditional field presence and probability-table updates into/from `VP8RawFrameHeader`.
- **Risks:** Heavy nested conditionals; a wrong presence flag cascades parse desync.
- **Study notes:** Good place to compare against spec pseudocode for entropy/prob update flow.

### `sources/multimedia/ffmpeg/libavcodec/cbs_vp9.c`
- **Purpose:** VP9 CBS implementation, including read/write helpers, superframe split/assemble, and persistent decoder state flush.
- **Important symbols/config:** `cbs_vp9_read_s/write_s`, `read/write_increment`, `read/write_le`, `cbs_vp9_split_fragment`, `cbs_vp9_assemble_fragment`, `ff_cbs_type_vp9`.
- **Dependencies:** `cbs_vp9_syntax_template.c`, CBS unit APIs, AVBuffer APIs.
- **Integration role:** Converts VP9 frames/superframes to/from units; supports write path (unlike VP8).
- **Risks:** Superframe marker heuristics and size math must stay exact; multi-frame assembly paths are sensitive to bounds and size-length calculation.
- **Study notes:** State reset via `cbs_vp9_flush` is required to avoid cross-stream contamination.

### `sources/multimedia/ffmpeg/libavcodec/cbs_vp9.h`
- **Purpose:** VP9 constants, raw syntax structs, reference-frame state, and CBS private context definition.
- **Important symbols/config:** `VP9RawFrameHeader`, `VP9RawSuperframeIndex`, `CodedBitstreamVP9Context`, constants for tiles/segments/refs/colorspace.
- **Dependencies:** `cbs.h`, `AVBufferRef`.
- **Integration role:** Shared contract for VP9 syntax template and codec-level CBS callbacks.
- **Risks:** Context contains evolving state (refs, loop filter/segmentation deltas); incorrect lifecycle handling causes decode/write divergence.
- **Study notes:** Constant enums map directly to VP9 spec terminology, aiding code/spec tracing.

### `sources/multimedia/ffmpeg/libavcodec/cbs_vp9_syntax_template.c`
- **Purpose:** VP9 frame/superframe syntax read/write template with contextual inference/state updates.
- **Important symbols/config:** `color_config`, `frame_size_with_refs`, `segmentation_params`, `tile_info`, `uncompressed_header`, `superframe_index`.
- **Dependencies:** Macro read/write wrappers and `CodedBitstreamVP9Context`.
- **Integration role:** Implements major VP9 header logic and updates persistent reference/segmentation/filter state across frames.
- **Risks:** Inferred fields differ in strictness (write path mostly warns, not hard-fails); incorrect context updates can corrupt following frames.
- **Study notes:** The state update block after header parse mirrors VP9 `setup_past_independence` and per-frame delta propagation.

### `sources/multimedia/ffmpeg/libavcodec/ccaption_dec.c`
- **Purpose:** EIA-608 closed-caption subtitle decoder producing ASS subtitle rectangles.
- **Important symbols/config:** `CCaptionSubContext`, dual `Screen` buffers, modes (`POPON/PAINTON/ROLLUP/TEXT`), charset override tables, options `real_time`, `real_time_latency_msec`, `data_field`.
- **Dependencies:** ASS helpers (`ff_ass_subtitle_header`, `ff_ass_add_rect2`), `AVBPrint`, codec subtitle APIs.
- **Integration role:** Parses CC data triplets, maintains caption screen state/styling, and emits timed subtitle events.
- **Risks:** CEA-708 is explicitly skipped (`PATCHWELCOME`), so mixed streams lose data; command dedup (`prev_cmd`) must match spec behavior to avoid dropped intended repeats.
- **Study notes:** Rendering pipeline is `process_cc608` -> screen mutation -> `capture_screen` -> ASS tags with per-char style/color/bg mapping.

### `sources/multimedia/ffmpeg/libavcodec/cdgraphics.c`
- **Purpose:** Decoder for CD+G graphics command packets into `PAL8` frames.
- **Important symbols/config:** instruction constants (`CDG_INST_*`), `CDGraphicsContext` (`hscroll/vscroll/alpha/cleared`), tile and scroll helpers.
- **Dependencies:** `bytestream2`, frame buffer helpers (`ff_reget_buffer`, `ff_get_buffer`, `av_frame_replace`).
- **Integration role:** Maintains persistent indexed framebuffer and palette, applying each CDG command incrementally.
- **Risks:** Strict packet-size expectations; out-of-range tile coords and malformed scroll data return errors; only recognized commands mutate output.
- **Study notes:** Scroll handling uses temporary frame + copy/fill wrapper for preset/copy rollover semantics.

### `sources/multimedia/ffmpeg/libavcodec/cdtoons.c`
- **Purpose:** CDToons PAL8 decoder with sprite cache, referenced sprite composition, embedded diff blocks, and palette sprites.
- **Important symbols/config:** `CDToonsSprite` lifecycle (`active`, frame range), `CDToonsContext.sprites[1200]`, `cdtoons_render_sprite`.
- **Dependencies:** `bytestream`, `av_fast_padded_malloc`, frame allocation/ref APIs.
- **Integration role:** Frame decode loads new sprite resources, draws embedded diffs or referenced sprites, applies palette updates, retires expired sprites.
- **Risks:** Corrupt metadata can trigger many bounds checks/failures; missing referenced sprites during seeks produce warnings and partial output.
- **Study notes:** Palette handling is sprite-driven (`palette_id`) and first palette entry is forced transparent.

### `sources/multimedia/ffmpeg/libavcodec/cdxl.c`
- **Purpose:** Commodore CDXL decoder supporting planar/chunky input and specific encoding modes (palette, HAM6/HAM8, raw RGB24).
- **Important symbols/config:** format flags (`BIT_PLANAR`, `CHUNKY`, `BIT_LINE`), `CDXLVideoContext`, conversion helpers (`bitplanar2chunky`, `cdxl_decode_ham6/8`).
- **Dependencies:** `get_bits`, `bytestream`, palette/intreadwrite utilities, dynamic buffer helpers.
- **Integration role:** Parses CDXL header, validates mode combination, selects output pix_fmt, decodes into destination frame.
- **Risks:** Many unsupported combinations return `PATCHWELCOME`; malformed sizes/palette lengths rejected; HAM decode relies on correct nibble/bit semantics.
- **Study notes:** `encoding` plus `bpp` plus `format` jointly decide decode path; this is the key gating logic.

### `sources/multimedia/ffmpeg/libavcodec/celp_filters.c`
- **Purpose:** Core CELP/ACELP signal-processing filters (fixed and float), including LP synthesis variants and circular operations.
- **Important symbols/config:** `ff_celp_convolve_circ`, `ff_celp_circ_addf`, `ff_celp_lp_synthesis_filter`, optimized `ff_celp_lp_synthesis_filterf`, `ff_celp_filter_init`.
- **Dependencies:** `celp_filters.h`, `av_clip_int16`, `FFSWAP`, optional MIPS init.
- **Integration role:** Reusable DSP primitives used by speech decoders (e.g., G.729/AMR-family components).
- **Risks:** Requires caller-provided history samples before buffer pointer; fixed-point overflow behavior depends on `stop_on_overflow` and shift/round parameters.
- **Study notes:** Float LP synthesis has a manually optimized unrolled path with assumptions (`filter_length` even, >=4).

### `sources/multimedia/ffmpeg/libavcodec/celp_filters.h`
- **Purpose:** Public internal API for CELP filter context and function prototypes.
- **Important symbols/config:** `CELPFContext` function pointers for LP synthesis and LP zero synthesis; declarations for circular convolution/add and fixed/float LP functions.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Allows architecture-specific override via init while providing generic fallback implementations.
- **Risks:** Contract requires negative-index history regions (`out[-filter_length]`, `in[-filter_length]`); misuse leads to memory errors.
- **Study notes:** Header comments are detailed and effectively define preconditions for safe use.

### `sources/multimedia/ffmpeg/libavcodec/celp_math.c`
- **Purpose:** CELP math helpers: fixed-point `exp2` (bitexact mode), `log2` Q15 approximation, int16 dot product, and context init.
- **Important symbols/config:** `ff_exp2` (guarded by `G729_BITEXACT`), `tab_log2`, `ff_log2_q15`, `ff_dot_product`, `ff_celp_math_init`.
- **Dependencies:** `libavutil/float_dsp.h` (`ff_scalarproduct_float_c`), `intmath`, `mathops`, optional MIPS init.
- **Integration role:** Shared numeric kernels for CELP codecs where deterministic fixed-point behavior matters.
- **Risks:** `ff_exp2` availability depends on build flag; approximation tables/constants differ for bitexact vs non-bitexact builds.
- **Study notes:** `ff_log2_q15` uses leading-bit normalization + table interpolation; good target for precision/bitexact regression tests.

### `sources/multimedia/ffmpeg/libavcodec/celp_math.h`
- **Purpose:** Declarations for CELP math context and scalar helpers.
- **Important symbols/config:** `CELPMContext.dot_productf`, `ff_exp2`, `ff_log2_q15`, `ff_dot_product`, `bidir_sal`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Shared header for CELP decoders and architecture-specific math backends.
- **Risks:** `bidir_sal` shifts unsigned values both directions based on signed offset; callers must avoid undefined large-shift cases.
- **Study notes:** Keep fixed-point scale conventions in mind (`Q15`, `1<<20`) when integrating with codec math paths.

