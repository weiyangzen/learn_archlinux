# Research: sources/multimedia/ffmpeg/tests/fate/filter-audio.mak

Source group: `group-023638-69ae9ab665ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/fate/aac.mak`
- **Purpose:** Defines AAC decoder, `aac_fixed` decoder, LATM, conformance-vector, encode/decode quality, and ADTS→ASC bitstream-filter FATE coverage.
- **Important symbols/config:** `FATE_AAC`, `FATE_AAC_FIXED`, `FATE_AAC_LATM`, `FATE_AAC_ENCODE`, `FATE_AAC_CT`; per-test `CMD/REF/CMP/FUZZ`, encode thresholds (`CMP_SHIFT`, `CMP_TARGET`, `SIZE_TOLERANCE`).
- **Dependencies/integration:** Heavily gated by `$(call PCM/TRANSCODE/FRAMECRC)` feature macros; aggregates into `FATE_SAMPLES_FFMPEG` and umbrella targets `fate-aac`, `fate-aac-latm`.
- **Risks/study notes:** Many references use `_reorder` outputs (channel-layout sensitivity); fixed-point decoder intentionally diverges in one commented-out test; encoder tests are tolerance-based (not bit-exact), so threshold drift is a maintenance hotspot.

### `sources/multimedia/ffmpeg/tests/fate/ac3.mak`
- **Purpose:** AC-3/E-AC-3 decode, downmix, fixed decoder, encode/decode quality, fixed encoder hash, and E-AC-3 core BSF tests.
- **Important symbols/config:** `FATE_AC3`, `FATE_EAC3`; downmix variants (`mono`, `stereo`, `FC`); encode tests use `stddev` with calibrated `CMP_TARGET`.
- **Dependencies/integration:** `PCM`, `ENCDEC`, `ENCMUX`, `FRAMECRC`, `ALLYES` gates; exported via `FATE_SAMPLES_AVCONV` and `fate-ac3`.
- **Risks/study notes:** Mix of strict hash (`oneline`) and perceptual-ish stddev checks; fixed encoder LFE-preservation regression test is critical for channel-layout correctness.

### `sources/multimedia/ffmpeg/tests/fate/acodec.mak`
- **Purpose:** Broad audio codec encode/decode matrix (PCM families, ADPCM, MP2, ALAC, DCA, FLAC, G723.1, RA144, ROQ DPCM, S302M, WAVPACK, TTA).
- **Important symbols/config:** Pattern rule `fate-acodec-%`; grouped sets `FATE_ACODEC_PCM`, `FATE_ACODEC_ADPCM`, trellis variants; codec/container overrides via `FMT`, `ENCOPTS`, `DECOPTS`.
- **Dependencies/integration:** Extensive `ENCDEC` gating; optional resampling branches only enabled with `CONFIG_ARESAMPLE_FILTER`; merged into `FATE_AVCONV`.
- **Risks/study notes:** High combinatorial surface; container-specific quirks are encoded as per-target overrides, so refactors of default rule variables can cause broad regressions.

### `sources/multimedia/ffmpeg/tests/fate/adpcm.mak`
- **Purpose:** Decoder-focused ADPCM coverage across many legacy containers/codecs (EA variants, IMA families, Sanyo, THP, VIMA, XA, Argo, Cunning, etc.).
- **Important symbols/config:** `FATE_ADPCM`; mixed comparators (`framecrc`, `crc`, `md5`) chosen per format behavior; many `-map` track-selection cases.
- **Dependencies/integration:** Enabled by `FRAMECRC/DEMDEC/CRC` feature gates with frequent `ARESAMPLE_FILTER` requirement; added to `FATE_SAMPLES_AVCONV`.
- **Risks/study notes:** Many truncated/corrupted sample scenarios (especially Cunning) validate robustness; track mapping and truncation behavior are likely brittle spots.

### `sources/multimedia/ffmpeg/tests/fate/alac.mak`
- **Purpose:** ALAC encode/decode roundtrip checks across 16-bit and 24-bit sources, compression levels, and LPC order tuning.
- **Important symbols/config:** `FATE_ALAC`; pattern-based `OPTS`; strict `CMP=oneoff`, `FUZZ=0`.
- **Dependencies/integration:** Single `ENCDEC` gate (ALAC/MOV + resample + pipe); merged to `FATE_SAMPLES_FFMPEG`.
- **Risks/study notes:** Near-bitexact expectation means encoder behavior changes are quickly surfaced; good file for regression triage in ALAC option handling.

### `sources/multimedia/ffmpeg/tests/fate/als.mak`
- **Purpose:** MPEG-4 ALS conformance decode checks.
- **Important symbols/config:** `ALS_SUITE` list + `define/foreach` generator macro; tests run `crc` over ALS MP4 samples.
- **Dependencies/integration:** Entire set wrapped by `$(if $(call CRC, MOV, ALS), ...)`; added to `FATE_SAMPLES_AVCONV`.
- **Risks/study notes:** Minimal but dense; generator macro pattern is important for extending suite without duplication.

### `sources/multimedia/ffmpeg/tests/fate/amrnb.mak`
- **Purpose:** AMR-NB mode-by-mode decode validation plus basic remux test.
- **Important symbols/config:** `FATE_AMRNB` entries map bitrate mode files to PCM refs; global comparator `stddev`; `FATE_AMRNB_REMUX`.
- **Dependencies/integration:** Decode gated by `PCM(AMR, AMRNB)` + resample; remux by `REMUX(AMR, AMR_PARSER...)`; exported to `FATE_SAMPLES_FFMPEG`.
- **Risks/study notes:** Using stddev instead of strict hash acknowledges platform/runtime variance; remux path catches parser/mux interop issues.

### `sources/multimedia/ffmpeg/tests/fate/amrwb.mak`
- **Purpose:** AMR-WB decode mode coverage and remux validation.
- **Important symbols/config:** `FATE_AMRWB` list with per-mode refs; selective per-test `FUZZ` increases for known variance modes.
- **Dependencies/integration:** `PCM(MOV, AMRWB)` gate + resample; `REMUX(AMR, MOV_DEMUXER AMR_PARSER)` for remux.
- **Risks/study notes:** Explicit fuzz exceptions indicate known instability at high-bitrate modes; useful anchor when tuning AMR-WB decoder numerics.

### `sources/multimedia/ffmpeg/tests/fate/api.mak`
- **Purpose:** Executes C API test binaries for codec/parser/seek/threadmessage/format behavior.
- **Important symbols/config:** `FATE_API_LIBAVCODEC`, `FATE_API_LIBAVFORMAT`, sample-backed `FATE_API_SAMPLES_*`; `CMP=null` for run-success tests.
- **Dependencies/integration:** Requires built test executables in `$(APITESTSDIR)` and feature macros (`ALLYES`, `ENCDEC`, `DEMDEC`); integrated into global `FATE`.
- **Risks/study notes:** More integration than bitstream correctness; failures often indicate API contract/regression, not sample decode mismatch.

### `sources/multimedia/ffmpeg/tests/fate/apng.mak`
- **Purpose:** APNG demux/decode behavior tests, including disposal method handling.
- **Important symbols/config:** `FATE_APNG` list with representative assets (`dispose previous/background` cases); `framecrc` outputs.
- **Dependencies/integration:** Single gate `FRAMECRC(APNG, APNG)`; added to `FATE_SAMPLES_FFMPEG`.
- **Risks/study notes:** Disposal semantics are subtle and renderer-sensitive; this file anchors regressions in frame composition logic.

### `sources/multimedia/ffmpeg/tests/fate/apv.mak`
- **Purpose:** APV decoder tests for profile and pixel-format correctness.
- **Important symbols/config:** `FATE_APV` with 4:2:2 10-bit and 4:0:0 10-bit cases; explicit `-pix_fmt` and `-vf scale`.
- **Dependencies/integration:** Gated by `FRAMECRC(APV, APV, SCALE_FILTER)`; included in `FATE_SAMPLES_FFMPEG`.
- **Risks/study notes:** Explicit output pixel format checks make this a key guard for format negotiation and scaler interaction.

### `sources/multimedia/ffmpeg/tests/fate/atrac.mak`
- **Purpose:** ATRAC1/ATRAC3/ATRAC3+ decode plus AEA-related remux tests.
- **Important symbols/config:** Separate groups `FATE_ATRAC1/3/3P`; unified `FATE_ATRAC_ALL`; `CMP=oneoff`; one ATRAC1 case with high `FUZZ`.
- **Dependencies/integration:** `PCM` gates per container/codec pairing; remux via `REMUX(AEA)` and `REMUX(MATROSKA, AEA_DEMUXER ATRAC1_DECODER)`.
- **Risks/study notes:** References include “fixed_delay/with_band_fix” semantics; decoder-delay and band handling changes are likely failure vectors.

### `sources/multimedia/ffmpeg/tests/fate/audio.mak`
- **Purpose:** Mixed audio codec/filter/format coverage not tied to one codec family (aptX, Bink audio, Dolby E, Nellymoser, probes, etc.).
- **Important symbols/config:** `FATE_SAMPLES_AUDIO`, `FATE_BINKAUDIO`, `FATE_SAMPLES_AUDIO_FFPROBE`; varied comparators and per-test tolerances.
- **Dependencies/integration:** Diverse `TRANSCODE/PCM/FRAMECRC/DEMDEC/ENCMUX` gates; contributes to both `FATE_SAMPLES_FFMPEG` and `FATE_SAMPLES_FFPROBE`.
- **Risks/study notes:** Heterogeneous by design; useful for catching cross-module regressions (demux+decode+resample+probe) rather than single-component bugs.

### `sources/multimedia/ffmpeg/tests/fate/av1.mak`
- **Purpose:** Ensures libaom-av1 encode/decode pipeline preserves HDR10+ side-data visibility in ffprobe output.
- **Important symbols/config:** Single test `fate-libaom-hdr10-plus` using `enc_external` and side_data frame probing.
- **Dependencies/integration:** Gated by `ENCDEC(LIBAOM_AV1 VP9, IVF MATROSKA)`; added to `FATE_SAMPLES_FFMPEG_FFPROBE`.
- **Risks/study notes:** Metadata passthrough test (not pixel fidelity); sensitive to side-data schema changes.

### `sources/multimedia/ffmpeg/tests/fate/bmp.mak`
- **Purpose:** BMP decoder coverage across bit depths, OS/2 variants, bitfields masks, and RLE modes.
- **Important symbols/config:** `FATE_BMP` cases with explicit output pixel formats for non-24-bit inputs.
- **Dependencies/integration:** `FRAMECRC(IMAGE2, BMP[, SCALE_FILTER])` gating; integrated into `FATE_SAMPLES_AVCONV`.
- **Risks/study notes:** Bitfields and palette/RLE branches are common regression areas; scale filter dependency reflects format conversion path validation.

### `sources/multimedia/ffmpeg/tests/fate/build.mak`
- **Purpose:** Build-health targets (alltools, headers, examples, testprogs) under FATE-style invocation.
- **Important symbols/config:** `FATE_BUILD` target list with `CMD/CMP=null`; `FATE +=` line intentionally commented.
- **Dependencies/integration:** Invokes make targets directly, currently opt-in via `fate-build`.
- **Risks/study notes:** Not part of default fate aggregate here; indicates deliberate separation of build checks from media-reference tests.

### `sources/multimedia/ffmpeg/tests/fate/caf.mak`
- **Purpose:** CAF demux/remux coverage (PCM16, ALAC tags, AMR-NB, QDM2, PCM24, MACE6).
- **Important symbols/config:** Split groups for ffmpeg and ffmpeg+ffprobe; metadata-focused remux test for ALAC.
- **Dependencies/integration:** `CRC/REMUX` gates with specific demuxer/decoder requirements; added to samples ffmpeg/ffprobe sets.
- **Risks/study notes:** Good for container-tag fidelity and copy-mode mux behavior; tiny `-t` windows mean timestamp edge cases can surface.

### `sources/multimedia/ffmpeg/tests/fate/canopus.mak`
- **Purpose:** Canopus family decoder coverage: lossless CLLC, lossy HQ/HQA, and HQX high-bitdepth paths.
- **Important symbols/config:** Distinct groups `FATE_CANOPUS_CLLC`, `...HQ_HQA`, `...HQX`; some tests force pix_fmt + scale.
- **Dependencies/integration:** Group-level conditional assignment via `$(if $(call FRAMECRC...))`; added to `FATE_SAMPLES_FFMPEG`.
- **Risks/study notes:** Split between lossless/lossy is explicit; HQX tests are format-sensitive and likely to catch bitdepth negotiation bugs.

### `sources/multimedia/ffmpeg/tests/fate/cbs.mak`
- **Purpose:** Codec Bitstream Syntax (metadata BSF) read/write roundtrip tests for APV/AV1/H264/HEVC/VVC/MPEG2/VP9 plus discard-unit behavior.
- **Important symbols/config:** Generator macros `FATE_CBS_TEST`, `...NO_DEC_TEST`, `...DISCARD_TEST`; dependency macros `FATE_CBS_DEPS`; large sample lists.
- **Dependencies/integration:** Strongly feature-gated per codec path (demuxer/parser/metadata_bsf/decoder/muxer combinations); split across `FATE_SAMPLES_AVCONV`/`FFMPEG`.
- **Risks/study notes:** This is structural-bitstream integrity testing, not decode quality; parser/bsf boundary regressions and unit-discard semantics are prime risk areas.

### `sources/multimedia/ffmpeg/tests/fate/cdxl.mak`
- **Purpose:** CDXL container/codec decode coverage including HAM6/HAM8 and palette handling.
- **Important symbols/config:** `FATE_CDXL` set plus two pal8+scale tests requiring rgb conversion.
- **Dependencies/integration:** `FRAMECRC(CDXL, CDXL[, SCALE_FILTER])` gates; exported to `FATE_SAMPLES_AVCONV`.
- **Risks/study notes:** HAM modes and palette conversion are legacy-specialized paths with limited test redundancy elsewhere.

### `sources/multimedia/ffmpeg/tests/fate/checkasm.mak`
- **Purpose:** Runs architecture-optimized DSP/codec assembly-vs-C correctness/perf checks via `tests/checkasm/checkasm`.
- **Important symbols/config:** Huge static `FATE_CHECKASM` list; each target maps to `--test=<name>`.
- **Dependencies/integration:** Requires checkasm binary; directly appended to top-level `FATE`.
- **Risks/study notes:** Critical for SIMD regressions; failures often architecture/compiler-specific and not tied to sample media.

### `sources/multimedia/ffmpeg/tests/fate/concatdec.mak`
- **Purpose:** Tests concat demuxer against generated lavf fixtures for simple and extended ffconcat scripts.
- **Important symbols/config:** Container sets per suite (`SIMPLE1/2/EXTENDED`), `KEEP_FILES`, generated per-container targets via `foreach/eval`.
- **Dependencies/integration:** Depends on lavf fixture targets and `CONCAT_DEMUXER + EXTRACT_EXTRADATA_BSF`; adds to `FATE_FFPROBE`.
- **Risks/study notes:** Cross-target dependency on `fate-lavf-*` artifacts is intentional; fragile if lavf fixture naming/layout changes.

### `sources/multimedia/ffmpeg/tests/fate/cover-art.mak`
- **Purpose:** Validates attached-picture extraction across formats and complex remux/tag-writing scenarios (ID3v2/APIC, FLAC cover streams, JXL in MP3).
- **Important symbols/config:** `FATE_COVER_ART` (hash checks) + `FATE_COVER_ART_REMUX` (transcode+probe metadata/stream disposition); many stream-tag operations.
- **Dependencies/integration:** Heavy `ALLYES` gates for demuxers, image codecs, filters, muxers; integrates into AVCONV + FFMPEG_FFPROBE sample sets.
- **Risks/study notes:** High metadata complexity (non-ASCII tags, multiple attached pics, stream-level comments/titles); prime area for muxer-tag and disposition regressions.

### `sources/multimedia/ffmpeg/tests/fate/dca.mak`
- **Purpose:** DTS/DCA decoder and BSF coverage with dcadec suite (lossless/lossy/downmix), core decode, XLL, DTS-ES.
- **Important symbols/config:** Suite lists (`LOSSLESS_16/24`, `LOSSY`), macro-generated tests, explicit downmix cases and known-coeff exception comment.
- **Dependencies/integration:** Mixed pipelines (`stream_demux`, `ffmpeg`, `FRAMEMD5`, `FILTERDEMDECENCMUX`, `DEMDEC`); outputs to ffmpeg and ffprobe sample groups.
- **Risks/study notes:** Numerical tolerance (`FUZZ=9`, `CMP_UNIT=f32`) is tuned; downmix-coefficient absence fallback is intentionally encoded and easy to misinterpret as regression.

### `sources/multimedia/ffmpeg/tests/fate/demux.mak`
- **Purpose:** Broad demux/parser/extradata regression suite across many containers and stream types.
- **Important symbols/config:** `FATE_SAMPLES_DEMUX`, `FATE_FFPROBE_DEMUX`; per-format commands with copy-mode checks and parser requirements.
- **Dependencies/integration:** Extensive gating via `FRAMECRC/CRC/PARSERDEMDEC/DEMDEC` macros; merged into `FATE_SAMPLES_FFMPEG` and `FATE_SAMPLES_FFPROBE`.
- **Risks/study notes:** One of the highest blast-radius files; parser/extradata behavior and `-c copy` packetization changes can trigger many unrelated-looking failures.

### `sources/multimedia/ffmpeg/tests/fate/dfa.mak`
- **Purpose:** Chronomaster DFA video decoder regression set over sequential sample files.
- **Important symbols/config:** `FATE_DFA` list (11 clips), uniform `framecrc` with `rgb24 + scale`.
- **Dependencies/integration:** `FRAMECRC(DFA, DFA, SCALE_FILTER)` gate; exported to `FATE_SAMPLES_AVCONV`.
- **Risks/study notes:** Simple but repetitive; good smoke net for DFA frame decoding consistency.

### `sources/multimedia/ffmpeg/tests/fate/dnxhd.mak`
- **Purpose:** DNxHD/DNxHR decode and parser edge tests, including prefix-length edge cases and high bitdepth variants.
- **Important symbols/config:** `FATE_DNXHD`, `FATE_DNXHD_SCALE`; explicit pix_fmt overrides for 10/12-bit and 4:4:4 paths.
- **Dependencies/integration:** `FRAMECRC` gates with and without `SCALE_FILTER`; integrated to `FATE_SAMPLES_FFMPEG`.
- **Risks/study notes:** Prefix tests are parser-focused; scale/pix_fmt cases are sensitive to color-depth negotiation regressions.

### `sources/multimedia/ffmpeg/tests/fate/dpcm.mak`
- **Purpose:** DPCM-family decoder checks (ROQ, Interplay, Sierra SOL, Xan).
- **Important symbols/config:** `FATE_DPCM`; mixed `framecrc` and `md5` commands depending on pipeline.
- **Dependencies/integration:** `FRAMECRC`/`DEMDEC` gating; appended to `FATE_SAMPLES_AVCONV`.
- **Risks/study notes:** Small suite but covers uncommon game-media codecs that often regress unnoticed.

### `sources/multimedia/ffmpeg/tests/fate/dvvideo.mak`
- **Purpose:** Verifies DV error-marker BSF behavior under noisy input.
- **Important symbols/config:** Single hash test `fate-bsf-dv-error-marker` with chained BSFs (`noise`, `dv_error_marker`).
- **Dependencies/integration:** `ALLYES` gate over MOV demux, BSFs, AVI mux; added to `FATE_SAMPLES_FFMPEG`.
- **Risks/study notes:** Focused BSF pipeline regression guard; failure usually implies bitstream-filter side-effect changes.

### `sources/multimedia/ffmpeg/tests/fate/ea.mak`
- **Purpose:** Electronic Arts format coverage across audio (`cdata`) and multiple video codecs (CMV, MAD, TGQ, TGV, TQI).
- **Important symbols/config:** `FATE_SAMPLES_EA`, subgroup `FATE_EA_TGV`; mix of `md5` and `framecrc`.
- **Dependencies/integration:** `ENCDEC` and `FRAMECRC` gates with selective `SCALE_FILTER`; integrated into `FATE_SAMPLES_FFMPEG`.
- **Risks/study notes:** EA formats are diverse and legacy-heavy; this file spans both decode correctness and colorspace conversion paths.

### `sources/multimedia/ffmpeg/tests/fate/enc_external.mak`
- **Purpose:** Tests external encoder integrations (libx264/libsvtav1) and HDR metadata passthrough behavior.
- **Important symbols/config:** `fate-libx264-simple`, `fate-libsvtav1-hdr10`, `fate-libx264-hdr10`; all use `enc_external`.
- **Dependencies/integration:** `ENCDEC` feature gates include external libs and specific parsers/decoders; output routed to `FATE_SAMPLES_FFMPEG_FFPROBE`.
- **Risks/study notes:** Highly build-config dependent; metadata side-data expectations can shift with encoder/library upgrades.

### `sources/multimedia/ffmpeg/tests/fate/exif.mak`
- **Purpose:** Validates EXIF extraction from TIFF/JPEG/WebP and MP3-embedded JPEG artwork.
- **Important symbols/config:** `probeframes` commands under `FATE_SAMPLES_EXIF-*`.
- **Dependencies/integration:** `DEMDEC`/`ALLYES` gates for image and MP3 paths; appended to `FATE_SAMPLES_FFPROBE`.
- **Risks/study notes:** Metadata-only checks; useful sentinel for demuxer side-data propagation.

### `sources/multimedia/ffmpeg/tests/fate/ffmpeg.mak`
- **Purpose:** Large integration suite for ffmpeg CLI behavior: filtergraphs, streamcopy/remux, keyframe forcing, subtitle timing, loopback decode, bsf options, error handling, HEIF groups, etc.
- **Important symbols/config:** Major groups `FATE_FFMPEG`, `FATE_SAMPLES_FFMPEG`, `FATE_STREAMCOPY`, `FATE_TIME_BASE`; many generated fixtures and ticket-regression tests.
- **Dependencies/integration:** Very broad macro gating (`FILTER*`, `TRANSCODE`, `REMUX`, `ENCDEC*`, parser/bsf/filter requirements); feeds core FATE ffmpeg bucket.
- **Risks/study notes:** Highest behavioral complexity; includes known nondeterminism workaround (`CMP=null` for heartbeat subtitle test) and many timestamp/metadata edge-case guards.

### `sources/multimedia/ffmpeg/tests/fate/ffprobe.mak`
- **Purpose:** Generates a canonical multi-stream NUT sample and validates ffprobe output formats plus XML schema compliance.
- **Important symbols/config:** `FFPROBE_COMMAND`, `FFPROBE_OUTPUT_MODES_TESTS`, optional `fate-ffprobe_xsd`.
- **Dependencies/integration:** Requires ffmpeg to generate fixture; ffprobe and optionally `xmllint`; added to `FATE_FFPROBE`.
- **Risks/study notes:** Output-format stability checks are sensitive to ffprobe field ordering/content changes.

### `sources/multimedia/ffmpeg/tests/fate/fifo-muxer.mak`
- **Purpose:** Tests fifo muxer behavior for streamcopy output and standalone fifo test binary.
- **Important symbols/config:** `fate-fifo-muxer-h264`, `...-wav`, `...-tst`; md5/framecrc comparators.
- **Dependencies/integration:** Requires `FIFO_MUXER`; sample tests in `FATE_SAMPLES_FFMPEG`, binary test in `FATE_FFMPEG`.
- **Risks/study notes:** Concurrency/buffering semantics can cause subtle failures; both media and unit-style executable coverage are present.

### `sources/multimedia/ffmpeg/tests/fate/filter-audio.mak`
- **Purpose:** Extensive audio-filter regression matrix across functional filters, metadata filters, lavfi generators, and complex graph compositions.
- **Important symbols/config:** `FATE_AFILTER`, `FATE_AFILTER_SAMPLES`, many subgroup lists (`FATE_AMIX`, `FATE_ATRIM`, `FATE_ASEGMENT`, `FATE_FILTER_CHANNELMAP`, HDCD suites); includes generated HLS fixtures.
- **Dependencies/integration:** Heavy `FILTERDEMDECENCMUX`/`ALLYES` gating; contributes to both `FATE_FFMPEG` and `FATE_SAMPLES_AVCONV`.
- **Risks/study notes:** Very high maintenance surface; includes strict hashes, oneoff tolerances, grep-based textual checks, and fixture generation, so failures need careful comparator-context interpretation.

### `sources/multimedia/ffmpeg/tests/fate/filter-video.mak`
- **Purpose:** Massive video-filter and lavfi regression suite (vsynth pipelines, overlays, deinterlacers, generators, pixfmt compatibility, metadata filters, reference-comparison filters).
- **Important symbols/config:** `FATE_FILTER`, `FATE_FILTER_SAMPLES`, `FATE_FILTER_VSYNTH*`, `FATE_METADATA_FILTER`, `FATE_FILTER_PIXFMTS`; helper macro `VIDEO_FILTER`; dynamic pixfmt inclusion via generated `tests/pixfmts.mak`.
- **Dependencies/integration:** Broadest filter dependency matrix via `FILTERFRAMECRC`, `FILTERDEMDEC*`, `ALLYES`; outputs to `FATE_FFMPEG`, `FATE_SAMPLES_FFMPEG`, `FATE_FFPROBE`, `FATE_SAMPLES_FFPROBE`.
- **Risks/study notes:** Central regression net for filtergraph correctness and format negotiation; dynamic pixfmt target generation and many external graph files make reproducibility/configuration crucial.

### `sources/multimedia/ffmpeg/tests/fate/fits.mak`
- **Purpose:** FITS decoder and encoder tests, including unusual `BITPIX` handling, blank-value logic, multi-frame FITS, and pixel-format mapping.
- **Important symbols/config:** Generated `tests/data/fits-multi.fits`; mapping vars (`fits-png-map-*`); `FATE_FITS_DEC` + `FATE_FITS_ENC` families.
- **Dependencies/integration:** `FRAMECRC`/`TRANSCODE` gates with `SCALE_FILTER`, PNG/GIF decode dependencies; merged into `FATE_SAMPLES_FFMPEG`.
- **Risks/study notes:** Endianness/bitdepth notes are explicit (TODO for real 64-bit input, big-endian caveat), indicating known portability sensitivity.

### `sources/multimedia/ffmpeg/tests/fate/flac.mak`
- **Purpose:** FLAC roundtrip encode/decode tests across channel modes, LPC modes, compression levels, wasted bits, and rice parameters.
- **Important symbols/config:** `FATE_FLAC` list with optionized patterns; strict `CMP=oneoff`, `FUZZ=0`.
- **Dependencies/integration:** Single `ENCMUX(FLAC, FLAC)` gate with pipe protocol; included in `FATE_SAMPLES_AVCONV`.
- **Risks/study notes:** Strict comparison makes encoder option/regression changes immediately visible; good baseline for lossless-path integrity.

### `sources/multimedia/ffmpeg/tests/fate/flvenc.mak`
- **Purpose:** FLV muxing/remuxing tests including legacy `flvflags` keyframe index and enhanced FLV support for HEVC/VVC/VP9/AV1 and multitrack stream groups.
- **Important symbols/config:** Separate buckets for ffmpeg+ffprobe and sample remux; uses `stream_remux` and metadata/frame probing.
- **Dependencies/integration:** Complex `TRANSCODE/REMUX` gates with codec-specific parsers/decoders/BSFs; integrated across `FATE_FFMPEG_FFPROBE`, `FATE_SAMPLES_FFMPEG`, `FATE_SAMPLES_FFMPEG_FFPROBE`.
- **Risks/study notes:** Enhanced FLV is feature-evolving; stream-group and HDR metadata checks are high-value compatibility guards.

### `sources/multimedia/ffmpeg/tests/fate/gapless.mak`
- **Purpose:** Gapless playback and gapless metadata/encoding behavior validation for MP3 and many AAC encoder/container combinations.
- **Important symbols/config:** Huge `FATE_GAPLESS-*` matrix; tools `audio_match`, `gapless`, `probegaplessinfo`, `gaplessenc`; separate `FATE_GAPLESSINFO`/`FATE_GAPLESSENC`.
- **Dependencies/integration:** Dense `TRANSCODE/DEMDEC/ENCDEC` gating across demuxers/containers; integrated into AVCONV + FFMPEG_FFPROBE + FFPROBE sets.
- **Risks/study notes:** Very sensitive to priming/padding semantics; this file is a key guard against subtle delay metadata regressions in AAC/MP3 pipelines.

### `sources/multimedia/ffmpeg/tests/fate/gif.mak`
- **Purpose:** GIF decode behavior (color, grayscale, disposal methods, CFR handling) and GIF encoder pixel-format compatibility tests.
- **Important symbols/config:** `FATE_GIF` decode list; `FATE_GIF_ENC` generated by `FATE_GIF_ENC_PIXFMT`; scale + pix_fmt normalization.
- **Dependencies/integration:** Decode via `FRAMECRC(GIF, GIF, GIF_PARSER SCALE_FILTER)`; encode via `ENCDEC(GIF, FRAMECRC GIF, ...)`; merged into `FATE_SAMPLES_FFMPEG`.
- **Risks/study notes:** Disposal and palette behavior are common regression zones; encoder pixfmt matrix helps catch format support regressions quickly.

