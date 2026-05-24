# Research: sources/multimedia/ffmpeg/libavcodec/vp3_parser.c

Source group: `group-023395-8f66fd8562ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/vorbisenc.c`

- **Purpose:** Native FFmpeg Vorbis encoder implementation (setup/header emission + per-frame psychoacoustic-ish floor fitting, channel coupling, residue coding, packet output).
- **Important symbols/configuration:**
  - `vorbis_enc_context` is the central state (codebooks/floor/residue/mapping/modes, MDCT, buffers, queueing).
  - Hard limits: `MAX_CHANNELS=2`; `vorbis_encode_init()` rejects non-stereo.
  - Fixed block config: `log2_blocksize[]={11,11}`; long-block path only in practice.
  - `avctx->frame_size=64` input granularity, but encoding window works on `1<<(11-1)=1024` samples via buffered subframes.
  - Static setup uses built-in tables (`vorbis_enc_data.h`, `vorbis_data.h`) rather than dynamic training.
- **Dependencies:**
  - DSP/transform: `AVFloatDSPContext`, `av_tx` MDCT.
  - Vorbis helpers: `ff_vorbis_len2vlc`, `ff_vorbis_ready_floor1_list`, `ff_vorbis_floor1_render_list`.
  - FFmpeg buffering/timestamps: `AudioFrameQueue`, `FFBufQueue`, side data (`AV_PKT_DATA_SKIP_SAMPLES`).
- **Integration role:** Registered as `ff_vorbis_encoder` (`AV_CODEC_ID_VORBIS`, `AV_SAMPLE_FMT_FLTP`), produces Vorbis extradata headers (`put_main_header`) and encoded audio packets for muxers.
- **Risks/edge cases:**
  - Output packet buffer is fixed (`ff_alloc_packet(...,8192)`); bitrate spikes can trigger “output buffer is too small”.
  - Numerous `assert/av_assert0` assumptions (stereo, residue type 2, dimensional constraints) can abort in debug or fail hard on unexpected table states.
  - Quality model is heuristic (`MAGIC!` scaling in `floor_fit`), not a full psychoacoustic model.
- **Study notes:** Follow encode pipeline in order: `move_audio` → `apply_window_and_mdct` → `floor_fit/floor_encode` → channel coupling transform → `residue_encode` → packet/timestamp bookkeeping.

---

## `sources/multimedia/ffmpeg/libavcodec/vp3.c`

- **Purpose:** Unified decoder core for VP3, VP4, and Theora bitstreams; handles headers/tables, entropy decode, motion compensation, dequant+IDCT, loop filter, threading/progress reporting.
- **Important symbols/configuration:**
  - `Vp3DecodeContext` is large and owns geometry maps, coefficient token streams, motion vectors, quant tables, reference frames, Huff/VLC tables.
  - Coding modes (`MODE_*`) drive MC source (last/golden/intra/copy) and vector usage.
  - Token packing macros (`TOKEN_EOB`, `TOKEN_ZERO_RUN`, `TOKEN_COEFF`) compress decoded coeff instructions before IDCT stage.
  - Build-time feature gates: `CONFIG_VP4_DECODER`, `CONFIG_THEORA_DECODER`, thread paths via `HAVE_THREADS`.
- **Dependencies:**
  - Bitstream + VLC: `get_bits`, static VLC tables from `vp3data.h`/`vp4data.h`.
  - Pixel ops: `HpelDSPContext`, `VideoDSPContext`, `VP3DSPContext`.
  - Threaded frame sync: `ProgressFrame` (`ff_progress_frame_*`), thread context update hooks.
  - Theora extras: Xiph header splitting, optional midstream table/header reconfig.
- **Integration role:** Exposes `ff_vp3_decoder`, `ff_vp4_decoder` (conditional), and `ff_theora_decoder` (conditional), all routing through `vp3_decode_frame` with format-specific branches.
- **Risks/edge cases:**
  - Highly stateful; malformed run-length/token streams can desync fragment counts (`num_coded_frags`, EOB carryover).
  - Many bounds checks exist, but failures return generic invalid-data paths; fuzzing coverage is important.
  - Complexity around mixed threading + midstream Theora reconfiguration explicitly unsupported for frame-threading.
  - `if (ret = unpack_vectors(...))` assignment-in-condition is intentional C style but easy to misread in review.
- **Study notes:** Best reading order: init (`vp3_decode_init`) → per-frame parse (`unpack_superblocks`/`vp4_unpack_macroblocks`, `unpack_modes`, `unpack_vectors`, coeff unpackers) → reconstruction (`render_slice`) → postfilter/reporting.

---

## `sources/multimedia/ffmpeg/libavcodec/vp3_parser.c`

- **Purpose:** Lightweight parser that only infers frame type (I/P) from first byte conventions for Theora vs VPx family listed.
- **Important symbols/configuration:**
  - `parse()` sets `s->pict_type` using bit test:
    - Theora: `buf[0] & 0x40` => P, else I.
    - Others (VP3/VP6 variants): `buf[0] & 0x80` => P, else I.
  - Returns full input as one packet (no splitting/reassembly logic).
- **Dependencies:** `parser_internal.h`, codec IDs from `avcodec.h`.
- **Integration role:** Registered as `ff_vp3_parser` for Theora/VP3/VP6/VP6F/VP6A demux/parser pipeline hints.
- **Risks/edge cases:** No size guard before `buf[0]` access; assumes parser is not called with empty buffer.
- **Study notes:** This parser is classification-only; all real syntax validation is in decoders.

---

## `sources/multimedia/ffmpeg/libavcodec/vp3data.h`

- **Purpose:** Static data tables for VP3/Theora-era decode: quant matrices/scales, loop filter limits, VLC code-length/codeword tables, token decode tables, Huffman bias tables.
- **Important symbols/configuration:**
  - Quant/dequant inputs: `vp31_intra_y_dequant`, `vp31_inter_dequant`, `vp31_dc_scale_factor`, `vp31_ac_scale_factor`.
  - Entropy helpers: run-length VLC lens, mode/MV tables, `eob_run_table`, zero-run and coeff decode lookup arrays.
  - `coeff_tables[]` maps token IDs to signed coefficient tables.
  - Massive `vp3_bias[5*16][32][2]` seeds VLC construction in decoder init.
- **Dependencies:** Consumed mainly by `vp3.c` table init/decode routines.
- **Integration role:** Central immutable reference data enabling fast table-driven VP3/Theora decode without runtime model learning.
- **Risks/edge cases:** Table correctness is critical; any corruption/off-by-one here causes systemic decode failure. Large static arrays also impact binary/data footprint.
- **Study notes:** Correlate token classes with `unpack_vlcs()` + `vp3_dequant()` in `vp3.c` to understand the entropy-to-coefficient path.

---

## `sources/multimedia/ffmpeg/libavcodec/vp3dsp.c`

- **Purpose:** C fallback/reference DSP primitives for VP3 family: IDCT variants, loop filters, halfpel averaging helper, and bounding-value table initialization.
- **Important symbols/configuration:**
  - IDCT cores: `idct()` (full), `idct10()` (reduced-coeff optimization path), wrappers `*_put`, `*_add`, `*_dc_add`.
  - Loop filters: vertical/horizontal 8-wide and 12-wide variants; 12-wide used in VP4 MC edge/filter path.
  - `ff_vp3dsp_set_bounding_values()` builds clamp table from frame `filter_limit`.
  - Runtime dispatch in `ff_vp3dsp_init()` swaps in arch-optimized funcs (ARM/PPC/X86/MIPS).
- **Dependencies:** `rnd_avg.h`, `vp3dsp.h`, arch-specific init hooks, clip/intreadwrite helpers.
- **Integration role:** Backend math/pixel ops used by `vp3.c` during reconstruction and deblocking.
- **Risks/edge cases:**
  - Fixed-point math and shifts are sensitive to overflow/rounding behavior.
  - Alignment assumptions vary by arch (`VP3_LOOP_FILTER_NO_UNALIGNED_SUPPORT` handling in callers).
- **Study notes:** Compare `vp3_dequant()` output expectations in `vp3.c` with `idct_*` entrypoints to see why DC-only fast path exists.

---

## `sources/multimedia/ffmpeg/libavcodec/vp3dsp.h`

- **Purpose:** Public/internal interface contract for VP3 DSP backend functions and context vtable.
- **Important symbols/configuration:**
  - `VP3DSPContext` function pointers for MC blend (`put_no_rnd_pixels_l2`), IDCT ops, aligned/unaligned loop filters.
  - Arch alignment macro: `VP3_LOOP_FILTER_NO_UNALIGNED_SUPPORT`.
  - Declares both generic APIs (`ff_vp3dsp_init`, `ff_vp3dsp_set_bounding_values`) and arch init hooks.
- **Dependencies:** Used by decoder core (`vp3.c`) and DSP implementations (`vp3dsp.c`, arch files).
- **Integration role:** Decouples codec logic from platform-specific SIMD/scalar implementations.
- **Risks/edge cases:** Mismatch between caller alignment assumptions and selected function pointers can cause faults/perf regressions on strict-alignment targets.
- **Study notes:** Treat as ABI between codec and DSP layers; changes here cascade across all architecture backends.

