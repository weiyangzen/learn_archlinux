# Research: sources/multimedia/ffmpeg/libavcodec/qsvenc_mpeg2.c

Source group: `group-023371-a08ee8c4a930`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/qsvenc.c`
- **Purpose:** Core shared Intel QSV encoder implementation for multiple codecs (H.264/HEVC/AV1/VP9/MPEG2/MJPEG): session init, parameter mapping, runtime reconfiguration, async encode pipeline, and teardown.
- **Important symbols/configuration:** `QSVPacket`, `select_rc_mode()`, `init_video_param*()`, `qsv_retrieve_enc_*_params()`, `encode_frame()`, `update_parameters()`, `ff_qsv_enc_init()/ff_qsv_encode()/ff_qsv_enc_close()`. Heavy use of `mfxExt*` buffers (`extco`, `extco2`, `extco3`, tiles, AV1/VP9 params, signal info, HyperEncode).
- **Dependencies:** Media SDK/oneVPL (`mfxvideo.h`), FFmpeg hwcontext QSV (`AVQSVContext`, `AVQSVFramesContext`), FFmpeg encode utils/fifo/side-data APIs, QSV helper functions in `qsv*.h`.
- **Integration role:** Central backend called by codec-specific wrappers; translates AVCodecContext options into MFX params and keeps state synchronized with runtime capabilities/version gates.
- **Risks:** Very branch-heavy version/codec conditionals; fragile ext-buffer index assumptions; dynamic reset path can regress if option-change tracking (`old_*`) is incomplete; per-frame allocated encode ctrl ext payloads must always be freed; alignment/padding logic is correctness-critical.
- **Study notes:** Focus on lifecycle order: `ff_qsv_enc_init` -> Query/Init -> retrieve params/extradata -> `ff_qsv_encode` (submit, async fifo, sync) -> optional `Reset` on runtime option changes -> close/free.

### FILE: `sources/multimedia/ffmpeg/libavcodec/qsvenc.h`
- **Purpose:** Shared QSV encoder interface and state definition used by all QSV encoder frontends.
- **Important symbols/configuration:** `QSVEncContext` (all encoder options, ext buffers, runtime/session state, update tracking fields), option macro blocks (`QSV_COMMON_OPTS`, `QSV_OPTION_*`), capability macros (`QSV_HAVE_*`), public API declarations.
- **Dependencies:** FFmpeg option/hwcontext/fifo types, QSV internal headers/types.
- **Integration role:** Contract layer between codec wrappers and shared implementation; centralizes option schema and feature gating.
- **Risks:** Large mutable context encourages tight coupling; compile-time feature macros differ by platform and oneVPL/libmfx mode, so behavior diverges across builds.
- **Study notes:** Read this first to map CLI options to `QSVEncContext` fields and understand which fields support runtime reset (`old_*` mirrors).

### FILE: `sources/multimedia/ffmpeg/libavcodec/qsvenc_av1.c`
- **Purpose:** AV1-specific wrapper over shared QSV encoder.
- **Important symbols/configuration:** `QSVAV1EncContext`, `qsv_av1_set_encode_ctrl()` (injects mastering display + content light metadata), optional `extract_extradata` BSF when `GLOBAL_HEADER`, AV1-specific options (`profile`, tiles, extbrc lookahead depth).
- **Dependencies:** Shared QSV core, FFmpeg BSF API, HDR side-data structs.
- **Integration role:** Registers `ff_av1_qsv_encoder` and supplies AV1 policy/metadata handling while delegating encoding mechanics to `ff_qsv_*`.
- **Risks:** Per-frame metadata ext buffers are heap-allocated in callback path; relies on shared frame cleanup to avoid leaks. BSF path is mandatory for global-header workflows.
- **Study notes:** Compare metadata mapping with HEVC variant; AV1 runtime version gates in core (`>=2.5`, extra features later) are key for compatibility.

### FILE: `sources/multimedia/ffmpeg/libavcodec/qsvenc_h264.c`
- **Purpose:** H.264-specific QSV encoder wrapper.
- **Important symbols/configuration:** `qsv_h264_set_encode_ctrl()` adds A53 closed-caption SEI payload; rich H.264 option surface (lookahead, intra refresh, SEI toggles, profile, CAVLC, skip-frame, MF mode, HyperEncode when available).
- **Dependencies:** Shared QSV core, `atsc_a53.h` helper, MFX H.264 features.
- **Integration role:** Exposes `ff_h264_qsv_encoder` with H.264 defaults and option mapping, delegates encode path to shared core.
- **Risks:** SEI payload memory ownership depends on shared `free_encoder_ctrl`; option interactions are complex (e.g., P-pyramid vs B-frames, LA/VCM/qscale exclusivity handled centrally).
- **Study notes:** Use alongside `qsvenc.c` `init_video_param()` H.264 branches to understand which options become `mfxExtCodingOption*` fields.

### FILE: `sources/multimedia/ffmpeg/libavcodec/qsvenc_hevc.c`
- **Purpose:** HEVC-specific QSV encoder wrapper with plugin handling and VPS fallback logic.
- **Important symbols/configuration:** `generate_fake_vps()` builds VPS from SPS when runtime doesn’t return VPS; `qsv_hevc_set_encode_ctrl()` maps HDR metadata to MFX SEI buffers; `load_plugin` enum/options; HEVC-specific profile/tier/gpb/transform-skip/tile settings.
- **Dependencies:** Shared QSV core, HEVC parsing/bitstream utilities (`h2645_parse`, `hevc/ps.h`, `bytestream`, `get_bits`).
- **Integration role:** Registers `ff_hevc_qsv_encoder`; ensures extradata is HEVC-consumable across older runtimes.
- **Risks:** Fake VPS generation depends on robust SPS parsing and bitstream assumptions; plugin-selection logic can conflict with `load_plugins` string; many runtime-version feature gates.
- **Study notes:** Critical compatibility path is `qsv_enc_init()` -> `ff_qsv_enc_init()` -> optional `generate_fake_vps()`.

### FILE: `sources/multimedia/ffmpeg/libavcodec/qsvenc_jpeg.c`
- **Purpose:** Minimal MJPEG QSV wrapper.
- **Important symbols/configuration:** Only `async_depth` option; defaults `global_quality=80`; no codec-specific encode-control callback.
- **Dependencies:** Shared QSV core.
- **Integration role:** Registers `ff_mjpeg_qsv_encoder` and relies on `init_video_param_jpeg()` / MJPEG retrieval path in `qsvenc.c`.
- **Risks:** Feature surface is intentionally narrow; behavior mostly driven by core JPEG path and runtime support.
- **Study notes:** Good baseline file to contrast with more complex wrappers.

### FILE: `sources/multimedia/ffmpeg/libavcodec/qsvenc_mpeg2.c`
- **Purpose:** MPEG-2 QSV wrapper.
- **Important symbols/configuration:** Uses common opts + RDO + MPEG2 profile selector (`simple/main/high`), MPEG2 defaults (`g=250`, `bf=3`, `+cgop`).
- **Dependencies:** Shared QSV core.
- **Integration role:** Registers `ff_mpeg2_qsv_encoder`, thin delegation to common implementation.
- **Risks:** Limited codec-specific validation here; correctness mostly depends on core query/reject checks.
- **Study notes:** Useful for seeing “thin wrapper” pattern with minimal custom logic.

### FILE: `sources/multimedia/ffmpeg/libavcodec/qsvenc_vp9.c`
- **Purpose:** VP9 QSV wrapper.
- **Important symbols/configuration:** Forces `low_power=1` in init; VP9 profile options; tile options gated by `QSV_HAVE_EXT_VP9_TILES`.
- **Dependencies:** Shared QSV core and VP9 ext param support in runtime.
- **Integration role:** Registers `ff_vp9_qsv_encoder`; core handles VP9-specific `GetVideoParam` ext-buf setup and logging.
- **Risks:** Hard-forced low-power may surprise users; tile support depends on build/runtime feature gates.
- **Study notes:** Pair with `qsv_retrieve_enc_vp9_params()` in `qsvenc.c` to track effective runtime capabilities.

### FILE: `sources/multimedia/ffmpeg/libavcodec/qtrle.c`
- **Purpose:** QuickTime Animation (QTRLE) decoder supporting 1/2/4/8/16/24/32 bpp modes.
- **Important symbols/configuration:** Per-bpp decode routines (`qtrle_decode_*bpp`), `CHECK_PIXEL_PTR` bounds macro, packet header parsing with optional partial-update region, palette handling for paletted modes.
- **Dependencies:** FFmpeg bytestream helpers, decode buffer APIs, palette utilities.
- **Integration role:** Registers `ff_qtrle_decoder`; decodes delta frames by mutating and reusing internal frame buffer.
- **Risks:** Pointer arithmetic is delicate; malformed streams can trigger early exits/duplicate-frame fallbacks; endian-sensitive writes in packed RGB paths.
- **Study notes:** Understand QuickTime RLE control flow: skip/run/raw codes, per-line end marker `-1`, frame end skip code `0`.

### FILE: `sources/multimedia/ffmpeg/libavcodec/qtrleenc.c`
- **Purpose:** QuickTime Animation (QTRLE) encoder with inter-frame delta optimization.
- **Important symbols/configuration:** Dynamic programming line optimizer (`rlecode_table`, `length_table`, `skip_table`) choosing skip/repeat/raw copy; `encode_frame()` writes partial-update headers; grayscale inversion logic for QT mapping.
- **Dependencies:** FFmpeg image utils, encode buffer APIs, bytestream write helpers.
- **Integration role:** Registers `ff_qtrle_encoder`; can emit key or delta frames based on GOP and previous frame.
- **Risks:** Complexity in DP cost model and bounds; max buffer estimation must remain conservative; relies on previous-frame reference integrity.
- **Study notes:** Main algorithmic value is per-line optimal RLE sequence search (not greedy), then bitstream emission.

### FILE: `sources/multimedia/ffmpeg/libavcodec/r210dec.c`
- **Purpose:** Decoder for packed 10-bit RGB formats (`r210`, `r10k`, `avrp`) to planar `GBRP10`.
- **Important symbols/configuration:** `decode_frame()` handles alignment (64-pixel for some codecs), endianness/tag heuristics (`r10`, `le` for DPX), component unpack order per codec.
- **Dependencies:** FFmpeg decode API, byte-swap/common helpers.
- **Integration role:** Shared implementation compiled into three codec registrations via `CONFIG_*` guards.
- **Risks:** Codec-tag-dependent endianness logic is subtle; packet size/alignment checks must stay correct for safety.
- **Study notes:** Packed-to-planar mapping differs per codec id/tag despite same output pixfmt.

### FILE: `sources/multimedia/ffmpeg/libavcodec/r210enc.c`
- **Purpose:** Encoder for `r210`, `r10k`, and `avrp` from `GBRP10`.
- **Important symbols/configuration:** `encode_init()` computes aligned width and bitrate scaling; `encode_frame()` packs 10-bit planes into 32-bit words with codec-specific bit layout and endian writes; row padding to aligned width.
- **Dependencies:** FFmpeg encode API and bytestream output helpers.
- **Integration role:** Single shared encoder core exposed as three codec registrations under `CONFIG_*`.
- **Risks:** Bit packing and byte order must exactly match each format; width alignment affects output size/bitrate and interoperability.
- **Study notes:** Decoder/encoder are near mirror logic; good pair for round-trip format validation tests.

