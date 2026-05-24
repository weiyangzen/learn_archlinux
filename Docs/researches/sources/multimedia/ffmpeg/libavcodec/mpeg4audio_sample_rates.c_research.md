# Research: sources/multimedia/ffmpeg/libavcodec/mpeg4audio_sample_rates.c

Source group: `group-023358-951555b83108`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/mpeg12dec.c`
- **Purpose:** Full MPEG-1/MPEG-2 video decode implementation, plus legacy alias decoder (`mpegvideo`) and a separate `ipu` decoder path.
- **Important symbols/config:**
  - `Mpeg12SliceContext`, `Mpeg1Context` hold per-slice and stream/frame state (DC predictors, motion vectors, side-data staging, CC buffers, aspect/framerate extension state).
  - Core bitstream paths: `mpeg_decode_mb()`, `mpeg_decode_slice()`, `decode_chunks()`, `mpeg_decode_frame()`.
  - Block decode routines split by standard/intra mode: `mpeg1_decode_block_inter`, `mpeg2_decode_block_non_intra`, `mpeg2_decode_block_intra`.
  - CC extraction and selection: `enum Mpeg2ClosedCaptionsFormat`, `mpeg_decode_a53_cc()`, `cc_format` AVOption.
  - Threading: `slice_decode_thread()`, `mpeg12_execute_slice_threads()`.
  - Registered codecs: `ff_mpeg1video_decoder`, `ff_mpeg2video_decoder`, `ff_mpegvideo_decoder`, `ff_ipu_decoder`.
- **Dependencies:** `mpegvideo` core (`MPVContext`), VLC tables (`mpeg12vlc`), bitreader/writer helpers, error resilience (`ff_er_*`), hwaccel hooks, FFmpeg side-data APIs (`A53_CC`, panscan, stereo3d, AFD, timecode).
- **Integration role:** Main decode backend used when codec id is MPEG1/2 video; bridges start-code parsing -> picture/slice/MB decode -> motion compensation/reconstruction -> output `AVFrame` with metadata side-data.
- **Risks/hotspots:**
  - Extremely stateful control flow around field pictures, skipped MB runs, and error recovery.
  - Bitstream robustness paths are numerous; invalid data handling depends on `err_recognition` flags.
  - Thread slice partitioning and resync coordinates are correctness-critical.
  - CC accumulation uses realloc + max count guard (`A53_MAX_CC_COUNT`), but malformed streams can still stress edge paths.
- **Study notes:** Trace in order: `mpeg_decode_frame` -> `decode_chunks` (start codes/extensions) -> `mpeg_field_start` -> `mpeg_decode_slice` -> `mpeg_decode_mb`. Keep MPEG-1 vs MPEG-2 branches separate while reading.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg12dec.h`
- **Purpose:** Small decoder-side header for MPEG-1/2 DC and intra-block helpers.
- **Important symbols/config:**
  - `MB_TYPE_ZERO_MV` alias maps to `MB_TYPE_CODEC_SPECIFIC`.
  - `decode_dc()` inline picks luma/chroma VLC table and returns signed diff.
  - Declares `ff_mpeg1_decode_block_intra(...)`.
- **Dependencies:** `get_bits.h`, `mpeg12vlc.h` VLC tables.
- **Integration role:** Shared helper layer used by decoder C units.
- **Risks:** `decode_dc()` assumes VLC tables initialized (`ff_mpeg12_init_vlcs()` must happen).

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg12enc.c`
- **Purpose:** MPEG-1/MPEG-2 encoder implementation (headers, MB/block entropy coding, init/validation, option wiring).
- **Important symbols/config:**
  - `MPEG12EncContext` extends `MPVMainEncContext` with GOP timecode, frame-rate ext, scan offset, A53 CC, sequence display options.
  - Header writers: `mpeg1_encode_sequence_header()`, `mpeg1_encode_picture_header()`, `ff_mpeg1_encode_slice_header()`.
  - MB/block writers: `mpeg1_encode_mb_internal()`, `mpeg12_encode_mb()`, `mpeg1_encode_block()`, motion/DC encoders.
  - Static init tables: unified AC/DC VLC lengths, MV penalties, `fcode_tab`.
  - Init gate: `encode_init()` validates resolution/profile/level/framerate/timecode constraints.
  - Codec exports: `ff_mpeg1video_encoder`, `ff_mpeg2video_encoder`.
- **Dependencies:** `mpegvideoenc` framework, `put_bits`, `mpeg12vlc/mpeg12data`, profile/timecode/stereo3d side-data APIs.
- **Integration role:** Production encoder backend for MPEG1/2, integrated with shared MPV encode pipeline via callbacks.
- **Risks/hotspots:**
  - Dense macroblock-type signaling logic; easy regression area for standards compliance.
  - Framerate/code selection and drop-frame constraints can fail hard under strict compliance.
  - Option interactions (`intra_vlc`, `non_linear_quant`, profile/level, `seq_disp_ext`) materially change bitstream syntax.
- **Study notes:** Compare syntax symmetry with decoder (`mpeg12dec.c`), especially MB type/motion and picture/extension headers.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg12enc.h`
- **Purpose:** Minimal encoder helper declarations.
- **Important symbols/config:**
  - `ff_mpeg1_encode_slice_header()`.
  - `ff_mpeg1_clean_buffers()` resets DC predictors and last MVs.
- **Dependencies:** `mpegvideoenc.h`.
- **Integration role:** Shared utility used by MPEG-1/2 encode flow.
- **Risks:** Reset semantics must match decoder-side predictor expectations.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg12framerate.c`
- **Purpose:** MPEG-1/2 framerate lookup and best-match selection.
- **Important symbols/config:**
  - `ff_mpeg12_frame_rate_tab[16]` includes standard entries and some nonstandard legacy rates.
  - `ff_mpeg12_find_best_frame_rate(...)` chooses code/ext_n/ext_d with nearest-rational fallback.
- **Dependencies:** `libavutil/rational.h`, `mpeg12data` declarations.
- **Integration role:** Used by encoder/decoder components to map rational framerates to MPEG signaling fields.
- **Risks:** Nonstandard-rate handling is policy-sensitive (`nonstandard` flag), can impact mux/player interoperability.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg12vlc.h`
- **Purpose:** Shared MPEG-1/2 VLC declarations/constants.
- **Important symbols/config:**
  - Bit-width macros (`DC_VLC_BITS`, `MV_VLC_BITS`, `TEX_VLC_BITS`, etc.).
  - Extern VLC tables for DC/MB/MV and RL tables (`ff_mpeg1_rl_vlc`, `ff_mpeg2_rl_vlc`).
  - Init APIs: `ff_mpeg12_init_vlcs()`, `ff_init_2d_vlc_rl()`, `ff_mpeg1_init_uni_ac_vlc()`.
- **Dependencies:** `vlc.h`.
- **Integration role:** Contract between table-definition code and encoder/decoder entropy coders.
- **Risks:** Table/init mismatch would break both encode and decode paths globally.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg4audio.c`
- **Purpose:** Parse MPEG-4 AudioSpecificConfig-like data into `MPEG4AudioConfig`.
- **Important symbols/config:**
  - `ff_mpeg4audio_get_config_gb()` is the main parser (object type, sample rate/index, channel config, SBR/PS extension handling, ALS special-case).
  - `parse_config_ALS()` overrides sample rate/channels from ALS payload.
  - `avpriv_mpeg4audio_get_config2()` raw-buffer wrapper.
  - `ff_mpeg4audio_channels[]` channel-count mapping.
- **Dependencies:** `get_bits`, `mpeg4audio.h`, sample-rate table, logging.
- **Integration role:** Shared parser used by multiple codecs/demuxers needing AAC/MPEG-4 audio config interpretation.
- **Risks/hotspots:**
  - Bitstream edge handling around sync extension scan and implicit PS/SBR inference.
  - ALS path rewrites fields; malformed ALS headers correctly return errors but are a common corner-case zone.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg4audio.h`
- **Purpose:** Public internal header for MPEG-4 audio config parsing.
- **Important symbols/config:**
  - `MPEG4AudioConfig` struct with core + extension fields (`sbr`, `ps`, `ext_*`).
  - `enum AudioObjectType` comprehensive AOT list.
  - APIs: `ff_mpeg4audio_get_config_gb()`, `avpriv_mpeg4audio_get_config2()`.
  - `MAX_PCE_SIZE` constant.
- **Dependencies:** `get_bits.h`.
- **Integration role:** Shared ABI between parsers/decoders/bitstream filters.
- **Risks:** Callers must interpret implicit flags (`-1`) correctly for `sbr`/`ps`.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg4audio_copy_pce.h`
- **Purpose:** Inline helper to copy Program Config Element bits from reader to writer.
- **Important symbols/config:**
  - `ff_pce_copy_bits()` primitive bit copy.
  - `ff_copy_pce_data()` copies full PCE structure with alignment and comment field.
- **Dependencies:** `get_bits.h`, `put_bits.h`.
- **Integration role:** Utility for remux/rewrap paths needing exact PCE preservation.
- **Risks:** Assumes source bitstream validity; bad PCE lengths can desync caller if pre-validation is weak.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg4audio_sample_rates.c`
- **Purpose:** Thin translation unit that includes `mpeg4audio_sample_rates.h`.
- **Important symbols/config:** No local logic; exists to provide linkage site for sample-rate table.
- **Dependencies:** `mpeg4audio_sample_rates.h`.
- **Integration role:** Build/link organization for shared sample-rate constant.
- **Risks:** None functionally; structural file.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg4audio_sample_rates.h`
- **Purpose:** Defines MPEG-4 audio sample-rate table used by AAC-related code.
- **Important symbols/config:**
  - `ff_mpeg4audio_sample_rates[16]` with 13 real entries + implicit zero padding.
- **Dependencies:** none beyond C headers.
- **Integration role:** Central constant used by parsers/encoders for index<->Hz mapping.
- **Risks:** Table is defined (not `extern`) in header; safe only if inclusion pattern avoids multiple-definition conflicts in this build layout.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg4data.h`
- **Purpose:** MPEG-4 video static data definitions (VLC/RL tables, matrices, thresholds, studio tables).
- **Important symbols/config:**
  - DC tables (`ff_mpeg4_DCtab_*`), intra VLC/run/level and `ff_mpeg4_rl_intra`.
  - RVLC tables (`ff_rvlc_rl_inter`, `ff_rvlc_rl_intra`).
  - Default quant matrices, DC scale tables, thresholds, studio-mode tables.
- **Dependencies:** `mpeg4videodata.h`, `rl.h`.
- **Integration role:** Provides concrete table storage used by MPEG-4 codec logic.
- **Risks:** Large constant datasets are high-impact; accidental edits can silently degrade bitstream compatibility.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg4video.c`
- **Purpose:** Shared MPEG-4 video helpers used by decoder/encoder paths.
- **Important symbols/config:**
  - `ff_mpeg4_get_video_packet_prefix_length()` computes VOP prefix bit length by picture type and f/b code.
  - `ff_mpeg4_clean_buffers()` resets AC predictors and MV predictors at MB boundaries.
  - Direct-MV helpers: `ff_mpeg4_init_direct_mv()`, `ff_mpeg4_set_direct_mv()` plus per-block helper.
- **Dependencies:** `mpegvideo` context/state, `mpeg4data` tables/macros.
- **Integration role:** Core motion-vector and predictor maintenance logic for B-frame direct mode and packetization.
- **Risks:** Direct-MV math depends on `pp_time/pb_time` and colocated MB type; fragile with corrupted refs or unusual bug-workaround flags.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg4video.h`
- **Purpose:** Interface for shared MPEG-4 video helper routines.
- **Important symbols/config:** Declarations for buffer cleaning, packet-prefix sizing, direct-MV init/set.
- **Dependencies:** `mpegvideo.h`.
- **Integration role:** Connects common MPEG-4 helpers to parser/decoder/encoder modules.
- **Risks:** None standalone; correctness depends on caller state setup.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg4video_parser.c`
- **Purpose:** MPEG-4 video parser that finds frame boundaries and extracts header-derived metadata.
- **Important symbols/config:**
  - `Mp4vParseContext` stores `ParseContext` + embedded `Mpeg4DecContext`.
  - `mpeg4_find_frame_end()` scans start codes, handles VOP framing.
  - `mpeg4_decode_header()` invokes `ff_mpeg4_parse_picture_header()` and updates dimensions/pict_type/timestamps.
  - Parser registration: `ff_mpeg4video_parser`.
- **Dependencies:** parser framework (`parser.h`, `parser_internal.h`), decode helpers, MPEG-4 decoder header parser.
- **Integration role:** Upstream demux/decode step to split packets into complete frames and expose picture type/dimensions early.
- **Risks:** Start-code scanning and packed/extradata handling are common interoperability edge cases.

---

### `sources/multimedia/ffmpeg/libavcodec/mpeg4videodata.h`
- **Purpose:** Declarations (`extern`) for MPEG-4 video data tables.
- **Important symbols/config:** Extern declarations for DC/VLC/RL/matrix/threshold/studio constants and RL tables.
- **Dependencies:** `rl.h`.
- **Integration role:** Header contract consumed by code that needs MPEG-4 table symbols without defining them.
- **Risks:** Must stay synchronized with definitions in `mpeg4data.h` (names/sizes/types).

