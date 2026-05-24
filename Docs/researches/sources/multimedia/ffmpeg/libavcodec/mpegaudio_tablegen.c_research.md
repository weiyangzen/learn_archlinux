# Research: sources/multimedia/ffmpeg/libavcodec/mpegaudio_tablegen.c

Source group: `group-023359-38667298b954`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/mpeg4videodec.c`
- **Purpose:** Main MPEG-4 Part 2 decoder implementation (header parsing, VOP/MB decode, AC/DC prediction, GMC/sprite motion, partitioned mode, studio profile paths, thread-context updates, codec registration).
- **Important symbols/config:** `ff_mpeg4_parse_picture_header`, `decode_vol_header`, `decode_vop_header`, `mpeg4_decode_mb`, `mpeg4_decode_partitioned_mb`, `mpeg4_decode_block`, `mpeg4_decode_sprite_trajectory`, `ff_mpeg4_workaround_bugs`, `ff_mpeg4_decoder`; constants like `DC_VLC_BITS`, `SPRITE_TRAJ_VLC_BITS`, `MB_TYPE_B_VLC_BITS`.
- **Dependencies:** Heavy reuse of H.263/MPV internals (`H263DecContext`, motion predictors/decoders), VLC/RL tables from MPEG-4 and H.263 data modules, DSP backends (`idsp`, `qdsp`, `mdsp`), error resilience (`ff_er_add_slice`), thread progress APIs.
- **Integration role:** This is the central glue between bitstream parsing and macroblock reconstruction; installs decode callbacks in `decode_init`, handles DivX/Xvid quirks, and exposes public decoder entrypoints used by `ff_h263_decode_frame`.
- **Risks:** Very high complexity and many legacy/broken-stream workarounds; many `FIXME`/`PATCHWELCOME` paths (unsupported features), subtle bitreader boundary logic, overflow-sensitive sprite math, and behavior that depends on codec tags/user-data heuristics.
- **Study notes:** Trace pipeline as `parse header -> choose decode_mb path -> decode block -> reconstruct`; separately study studio profile branches and packed-B-frame reorder logic.

### `sources/multimedia/ffmpeg/libavcodec/mpeg4videodec.h`
- **Purpose:** Internal decoder state definition and exported MPEG-4 decoder helper APIs.
- **Important symbols/config:** `Mpeg4DecContext` (extends `H263DecContext`) contains sprite params, partitioning/rvlc flags, bug-detection metadata, studio-mode buffers (`block32`/`dpcm_macroblock`), and unquant function pointers.
- **Dependencies:** `get_bits.h`, `h263dec.h`, `mpegvideo.h`, `mpeg4videodsp.h`, `AVBufferRef`.
- **Integration role:** Shared contract between decoder C file and related modules; provides prototypes for partition/slice/header decode and post-frame handling.
- **Risks:** Large mutable context touched by threading/update paths; unioned studio buffers require careful interpretation based on mode.

### `sources/multimedia/ffmpeg/libavcodec/mpeg4videodefs.h`
- **Purpose:** MPEG-4 Part 2 constants used by parser/encoder/decoder.
- **Important symbols/config:** shape IDs (`RECT_SHAPE`…), VO/VOT type IDs, sprite mode IDs, markers (`MOTION_MARKER`, `DC_MARKER`), startcodes (`VOS_STARTCODE`, `VOP_STARTCODE`, etc.), `MAX_NVOP_SIZE`.
- **Dependencies:** None beyond compile-time inclusion.
- **Integration role:** Shared numeric vocabulary to keep bitstream parsing/serialization consistent.
- **Risks:** Misuse of constants directly affects bitstream compliance and resync behavior.

### `sources/multimedia/ffmpeg/libavcodec/mpeg4videodsp.c`
- **Purpose:** C fallback DSP for MPEG-4 global motion compensation (GMC).
- **Important symbols/config:** `gmc1_c` (translational), `ff_gmc_c` (general affine-like GMC), `ff_mpeg4videodsp_init` dispatching to arch-specific init.
- **Dependencies:** `mpeg4videodsp.h`, `libavutil/common.h`, optional PPC/X86 optimized init.
- **Integration role:** Decoder calls these through `Mpeg4VideoDSPContext` for sprite/GMC macroblocks.
- **Risks:** Pixel interpolation math and boundary clipping are performance-critical and correctness-sensitive.

### `sources/multimedia/ffmpeg/libavcodec/mpeg4videodsp.h`
- **Purpose:** Interface for MPEG-4 GMC DSP functions.
- **Important symbols/config:** `Mpeg4VideoDSPContext` function pointers `gmc1` and `gmc`; init functions for generic and arch-specific backends.
- **Dependencies:** Standard integer types.
- **Integration role:** Abstraction layer allowing decoder to use optimized motion compensation without changing core decode logic.
- **Risks:** ABI/function-signature mismatch would break motion compensation paths.

### `sources/multimedia/ffmpeg/libavcodec/mpeg4videoenc.c`
- **Purpose:** MPEG-4 Part 2 encoder core (headers, MB syntax, AC/DC VLC coding, partition handling, init).
- **Important symbols/config:** `Mpeg4EncContext`, unified VLC tables (`uni_DCtab_*`, `uni_mpeg4_*_rl_*`), `mpeg4_encode_mb`, `mpeg4_encode_picture_header`, `mpeg4_encode_vol_header`, `ff_mpeg4_init_partitions`, `ff_mpeg4_merge_partitions`.
- **Dependencies:** MPV encoder framework, H.263 motion coding helpers, MPEG-4 data tables, `PutBitContext`, profile/options framework.
- **Integration role:** Supplies codec callbacks and bitstream writer for `ff_mpeg4_encoder`; builds extradata (global header) and per-frame syntax.
- **Risks:** Bit-exactness depends on many handcrafted tables/escape rules; partition merging and rate-control-related qscale cleanup are subtle; format limits (dimensions/timebase) enforced.
- **Study notes:** Verify header generation against decoder expectations (`VOL/VOP`, markers, fcode/bcode), then inspect MB coding split by I/P/B paths.

### `sources/multimedia/ffmpeg/libavcodec/mpeg4videoenc.h`
- **Purpose:** Internal encoder declarations and partition size bounds.
- **Important symbols/config:** `MAX_PB2_*`, `MAX_AC_TEX_MB_SIZE`, APIs for time setup, video packet header, stuffing, partition split/merge, qscale cleanup.
- **Dependencies:** `put_bits.h`, `MPVEncContext` forward decl.
- **Integration role:** Shared helper contract for MPEG-4 encoder pipeline and packetization.
- **Risks:** Size constants affect buffer planning; underestimation would risk overrun.

### `sources/multimedia/ffmpeg/libavcodec/mpeg_er.c`
- **Purpose:** MPEG-specific bridge into FFmpeg error resilience framework.
- **Important symbols/config:** `ff_mpeg_er_init`, `ff_mpeg_er_frame_start`, internal `mpeg_er_decode_mb`.
- **Dependencies:** `error_resilience.h`, `mpegvideo`/`mpegvideodec`, picture/motion tables.
- **Integration role:** Maps `MpegEncContext` picture and MB state into `ERContext`, and reconstructs concealed MBs via `ff_mpv_reconstruct_mb`.
- **Risks:** Interlaced concealment noted as incomplete; correctness depends on synchronized motion/DC tables.

### `sources/multimedia/ffmpeg/libavcodec/mpeg_er.h`
- **Purpose:** Public-facing declarations for MPEG ER setup/start helpers.
- **Important symbols/config:** `ff_mpeg_er_init`, `ff_mpeg_er_frame_start`, inline `ff_mpv_er_frame_start_ext`.
- **Dependencies:** `mpegvideo.h`.
- **Integration role:** Convenience wrapper to set partition/timing fields before ER frame start.
- **Risks:** Caller must pass consistent `partitioned_frame/pp_time/pb_time` for stable concealment.

### `sources/multimedia/ffmpeg/libavcodec/mpegaudio.c`
- **Purpose:** Small common helper for MPEG Audio Layer II table selection.
- **Important symbols/config:** `ff_mpa_l2_select_table` chooses allocation table index from bitrate/channels/freq/lsf.
- **Dependencies:** `mpegaudio.h`.
- **Integration role:** Used by MPEG audio encode/decode logic to pick layer-2 quant/allocation behavior.
- **Risks:** Edge-condition logic affects psychoacoustic table choice and decode compatibility.

### `sources/multimedia/ffmpeg/libavcodec/mpegaudio.h`
- **Purpose:** Shared MPEG audio constants/types for encoder/decoder code.
- **Important symbols/config:** frame/channel/subband constants, fixed-point config (`FRAC_BITS`, `FIX`), scalar/type aliases, `ff_mpa_l2_select_table` declaration.
- **Dependencies:** `libavutil/internal.h`, optional float/fixed compile mode.
- **Integration role:** Normalizes math model and core limits across MPEG audio modules.
- **Risks:** Build-time `USE_FLOATS`/`FRAC_BITS` choices change numeric behavior and precision.

### `sources/multimedia/ffmpeg/libavcodec/mpegaudio_parser.c`
- **Purpose:** Stream parser for MP1/MP2/MP3/MP3ADU frame boundary detection and header-based stream parameter inference.
- **Important symbols/config:** `MpegAudioParseContext`, `SAME_HEADER_MASK`, `mpegaudio_parse`, `ff_mpegaudio_parser`.
- **Dependencies:** parser framework, `ff_mpa_decode_header`, APE/ID3v1 tag constants for flush-time suppression.
- **Integration role:** Produces complete audio frames for decoders and updates codec context (`sample_rate`, channels, bitrate, codec id).
- **Risks:** Stateful header-count heuristics may mis-detect on noisy streams; MP3ADU full parsing is explicitly unsupported.

### `sources/multimedia/ffmpeg/libavcodec/mpegaudio_tablegen.c`
- **Purpose:** Build-time generator for hardcoded MPEG audio decoder tables.
- **Important symbols/config:** `main()` calls `mpegaudio_tableinit()` and emits arrays via `tableprint` helpers.
- **Dependencies:** `libavutil/tablegen.h`, `mpegaudio_tablegen.h`, `tableprint.h`.
- **Integration role:** Produces static table source artifacts used when `CONFIG_HARDCODED_TABLES` is enabled.
- **Risks:** Generator/runtime table logic divergence would silently break decode numerics.

### `sources/multimedia/ffmpeg/libavcodec/mpegaudio_tablegen.h`
- **Purpose:** Dual-mode table provider: include hardcoded tables or compute them at init.
- **Important symbols/config:** `mpegaudio_tableinit`, `exp_table_*`, `expval_table_*`, compile switches `CONFIG_HARDCODED_TABLES`, `USE_FLOATS`, `BUILD_TABLES`.
- **Dependencies:** math (`cbrt`, constants), `libavutil/attributes.h`.
- **Integration role:** Central source for exponent/quantization lookup data in MPEG audio layer-3 style math paths.
- **Risks:** Floating vs fixed table differences and rounding (`llrint`) can affect bit-exact behavior.

### `sources/multimedia/ffmpeg/libavcodec/mpegaudiodata.c`
- **Purpose:** Defines shared static MPEG audio tables (Layer II allocation/quantization).
- **Important symbols/config:** `ff_mpa_sblimit_table`, `ff_mpa_quant_steps`, `ff_mpa_quant_bits`, allocation tables (`alloc_table_1/3/4`), `ff_mpa_alloc_tables`.
- **Dependencies:** `mpegaudiodata.h`.
- **Integration role:** Data backend for bitrate/frequency-dependent subband allocation in layer-2 processing.
- **Risks:** Table integrity is critical; corruption or index mismatch causes systematic decode/encode errors.

### `sources/multimedia/ffmpeg/libavcodec/mpegaudiodata.h`
- **Purpose:** Declarations for MPEG audio shared tables/VLC structures and common init API.
- **Important symbols/config:** bitrate/frequency tables, Huffman/VLC externs, scale-factor/band tables, `ff_mpegaudiodec_common_init_static()`, `FF_VISIBILITY_PUSH_HIDDEN`.
- **Dependencies:** `config.h`, `vlc.h`, visibility macros.
- **Integration role:** Header contract connecting multiple MPEG audio decoder components to shared lookup/state data.
- **Risks:** Requires strict consistency with compiled table definitions and initialization order.

