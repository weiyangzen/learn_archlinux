# Research: sources/multimedia/ffmpeg/tests/fate/webm-dash-manifest.mak

Source group: `group-023640-289661d792e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/tests/fate/microsoft.mak`
- **Purpose:** Microsoft-family codec/container regression set (MSMPEG4, MSS1/2, MTS2, MSVIDEO1, WMV/VC1, ASF edge cases).
- **Key symbols/config:** `FATE_MICROSOFT`, subgroup accumulators (`FATE_MSS2`, `FATE_VC1`, `FATE_WMV3_DRM`), and feature-gated adds via `$(call FRAMECRC, ...)` / `$(call ALLYES, ...)`.
- **Dependencies:** Specific demuxers/decoders/parsers/filters (`ASF`, `VC1_PARSER`, `SCALE_FILTER`, etc.); some tests require cryptokey handling.
- **Integration role:** Aggregates codec-specific tests into top-level `fate-microsoft` and `FATE_SAMPLES_FFMPEG`.
- **Risks:** Bitexact sensitivity (`-flags +bitexact`, `-idct simple`), DRM sample handling, and conditional inclusion can hide gaps if configs are minimal.
- **Study notes:** Pay attention to duplicate target name `fate-mts2` used both as group alias and concrete test; understand make variable expansion order.

### FILE: `sources/multimedia/ffmpeg/tests/fate/monkeysaudio.mak`
- **Purpose:** Validate Monkey’s Audio decoding across historical versions and special files.
- **Key symbols/config:** `APE_VERSIONS`, macro `FATE_APE_SUITE`, shared CRC refs, `CMP=oneline`; extra tests use `md5`.
- **Dependencies:** Gated by `$(call CRC, APE, APE, ARESAMPLE_FILTER)`.
- **Integration role:** Expands many similarly shaped tests from one macro; contributes to `FATE_SAMPLES_FFMPEG`.
- **Risks:** Uniform reference CRC across versions can miss version-specific nuance; trimming (`atrim`) masks tail behavior.
- **Study notes:** Good example of Make `define` + `foreach` for matrix-style test generation.

### FILE: `sources/multimedia/ffmpeg/tests/fate/mov.mak`
- **Purpose:** Very broad MOV/MP4 coverage: edit lists, encryption, fragmentation, ffprobe metadata, remux/transcode, HEIF/AVIF, IAMF, PCM, TTML, faststart.
- **Key symbols/config:** `FATE_MOV*` families (`FATE_MOV`, `_REMUX`, `_FFPROBE`, `_FFMPEG`, `_FFMPEG_FFPROBE_SAMPLES`, `_FASTSTART`), many `transcode`/`stream_demux` helpers, generated fixtures under `tests/data`.
- **Dependencies:** Large gate surface (`H264_PARSER`, `SCALE_FILTER`, `TTML_MUXER`, `LAVFI_INDEV`, `HEVC_PARSER`, etc.).
- **Integration role:** Central conformance/regression hub for mov/mp4 demux/mux logic and timestamp semantics.
- **Risks:** High combinatorial complexity; edit-list/timestamp tests are fragile; generated artifacts and side-data checks can fail with subtle behavior changes.
- **Study notes:** Track by theme: edit-list correctness, crypto paths (`-decryption_key`/`-decryption_keys`), metadata side data, IAMF stream-group semantics.

### FILE: `sources/multimedia/ffmpeg/tests/fate/mp3.mak`
- **Purpose:** MP3 float decoder conformance and robustness checks.
- **Key symbols/config:** `FATE_MP3` list, per-sample `ffmpeg -c:a mp3float`, `CMP=oneoff`, `CMP_UNIT=f32`, global `FUZZ=18` (override 23 for overread case).
- **Dependencies:** `DEMDEC` gate requires MP3 demux/decoder + `ARESAMPLE_FILTER` + `PIPE_PROTOCOL`.
- **Integration role:** Numeric output comparison against reference float dumps.
- **Risks:** Fuzzy comparison thresholds may hide small regressions; sample trimming affects determinism.
- **Study notes:** Distinguish strict output tests from intentionally tolerant robustness tests.

### FILE: `sources/multimedia/ffmpeg/tests/fate/mpc.mak`
- **Purpose:** Musepack demux/decode for MPC7 and MPC8.
- **Key symbols/config:** Separate demux CRC tests and decode-to-PCM tests (`fate-musepack7/8`), with `CMP=oneoff`.
- **Dependencies:** Codec-specific gates (`MPC`, `MPC7`, `MPC8_DEMUXER/DECODER`), `ARESAMPLE_FILTER`.
- **Integration role:** Covers both packet passthrough and decoded signal correctness.
- **Risks:** Sparse sample set; seek start (`-ss 8.4`) can hide initial-frame issues.
- **Study notes:** Useful split pattern: demux integrity vs decode correctness.

### FILE: `sources/multimedia/ffmpeg/tests/fate/mpeg4.mak`
- **Purpose:** MPEG-4 specific regressions: resolution changes, packed B-frames, profile handling, CFR behavior, fragmented seek.
- **Key symbols/config:** `MPEG4_RESOLUTION_CHANGE` matrix, bsf test (`mpeg4_unpack_bframes`), bitexact/framecrc framing.
- **Dependencies:** Parsers/filters (`MPEG4VIDEO_PARSER`, `FPS_FILTER`, `SCALE_FILTER`) and mixed container gates.
- **Integration role:** Validates parser+bitstream filter+timestamp interaction.
- **Risks:** Bitexact + idct settings are sensitive to implementation changes; seek test depends on specific fragment timing behavior.
- **Study notes:** `fate-mpeg4-fragmented-seek` documents a concrete historical bug (`get_frag_time()`).

### FILE: `sources/multimedia/ffmpeg/tests/fate/mpegps.mak`
- **Purpose:** Verify PCM_DVD stream remux/demux correctness in MPEG-PS.
- **Key symbols/config:** Single remux test `fate-mpegps-remuxed-pcm-demux` via `stream_remux`.
- **Dependencies:** `REMUX, MPEG1SYSTEM MPEGPS`.
- **Integration role:** Narrow but important container-level regression guard.
- **Risks:** Single-sample coverage only.
- **Study notes:** Good minimal example of focused transport validation.

### FILE: `sources/multimedia/ffmpeg/tests/fate/mpegts.mak`
- **Purpose:** MPEG-TS probing behavior plus LCEVC side-data/stream-group demux tests.
- **Key symbols/config:** `PROBE_CODEC_NAME_COMMAND`; tests for program selection, PMT merge, single/dual-track LCEVC in H264/HEVC/VVC.
- **Dependencies:** `DEMDEC`/`FRAMECRC` with parser gates (`LCEVC_PARSER`, codec parsers).
- **Integration role:** Ensures ffprobe stream identification and side-data export semantics remain stable.
- **Risks:** Probe output format stability and stream-group formatting are brittle across metadata changes.
- **Study notes:** Separate “probe correctness” from “enhancement side-data extraction”.

### FILE: `sources/multimedia/ffmpeg/tests/fate/mxf.mak`
- **Purpose:** MXF demux/probe/remux/metadata behavior across formats (D10, DNxHD, J2K, DV, ProRes HDR10, OPAtom).
- **Key symbols/config:** `PROBE_FORMAT_STREAMS_COMMAND`; metadata map tests; user comments/reel name writing checks.
- **Dependencies:** Broad (`MXF`, codec parsers/decoders, remux/transcode helpers).
- **Integration role:** Protects container metadata semantics and stream/format probing.
- **Risks:** Metadata field ordering and formatting can cause noisy regressions; mixed-profile MXF behavior is complex.
- **Study notes:** Key area is metadata roundtrip (`format_tags`, side-data, comments).

### FILE: `sources/multimedia/ffmpeg/tests/fate/ogg-flac.mak`
- **Purpose:** Ogg/FLAC chained-stream metadata validation and copy-remux preservation.
- **Key symbols/config:** `api-dump-stream-meta-test`, shared reference text, `run_with_temp` copy path.
- **Dependencies:** FLAC parser/demux/decode + OGG muxer.
- **Integration role:** Confirms metadata survives demux and remux.
- **Risks:** Depends on external helper binary output stability.
- **Study notes:** Pattern repeats in opus/vorbis Ogg metadata files.

### FILE: `sources/multimedia/ffmpeg/tests/fate/ogg-opus.mak`
- **Purpose:** Ogg/Opus chained metadata and copy-remux metadata preservation.
- **Key symbols/config:** Same `api-dump-stream-meta-test` + text refs.
- **Dependencies:** OGG demux + OPUS decode; OGG mux for copy test.
- **Integration role:** Ogg Opus metadata conformance guard.
- **Risks:** Metadata ordering/normalization changes can fail diff-based refs.
- **Study notes:** Compare with `ogg-flac.mak` to understand shared metadata pipeline.

### FILE: `sources/multimedia/ffmpeg/tests/fate/ogg-vorbis.mak`
- **Purpose:** Ogg/Vorbis chained metadata and remux copy verification.
- **Key symbols/config:** Same structure as Ogg FLAC/Opus.
- **Dependencies:** OGG demux + VORBIS decode + OGG mux.
- **Integration role:** Third codec variant validating the same metadata mechanism.
- **Risks:** Same helper-output sensitivity.
- **Study notes:** Triad highlights codec-agnostic metadata expectations in Ogg chains.

### FILE: `sources/multimedia/ffmpeg/tests/fate/oma.mak`
- **Purpose:** OMA demux/remux and tag behavior (including date/time split to TYER/TDAT path).
- **Key symbols/config:** `fate-oma-atrac3p-remux` includes dense metadata options and header padding.
- **Dependencies:** OMA remux support; one path conditional on `CONFIG_WAV_DEMUXER`.
- **Integration role:** Ensures Sony OMA container and ATRAC paths preserve metadata semantics.
- **Risks:** Metadata mapping rules are easy to regress; short `-t` windows reduce coverage.
- **Study notes:** The commented note documents explicit ID3v2.3 behavior target.

### FILE: `sources/multimedia/ffmpeg/tests/fate/opus.mak`
- **Purpose:** Opus decoder test vectors (CELT/HYBRID/SILK/OTHER) with tolerance-based comparisons.
- **Key symbols/config:** Macro-generated groups, per-test `CMP_TARGET`, optional `CMP_SHIFT`.
- **Dependencies:** Matroska demux + Opus decode + resample path.
- **Integration role:** Primary Opus correctness suite tied to RFC testvector outputs.
- **Risks:** Tolerance-based metrics can pass with subtle artifacts; hybrid vectors use alternate `_v2` refs.
- **Study notes:** Understand why `stddev` and shifts are used instead of exact hashes.

### FILE: `sources/multimedia/ffmpeg/tests/fate/pcm.mak`
- **Purpose:** Large PCM container/format matrix: demux, transcode, PCM_DVD variants, PCM Blu-ray, D-cinema, channel layouts/bit-depths.
- **Key symbols/config:** `FATE_SAMPLES_PCM`, `FATE_PCM`, helper `enc_dec_pcm`, generated local wave sources.
- **Dependencies:** Many demuxers/encoders/filters and transport muxers.
- **Integration role:** Foundational audio-format interoperability coverage.
- **Risks:** Huge matrix with conditional gaps; channel layout/pan expressions are easy breakpoints.
- **Study notes:** Separate legacy container decode tests from newer PCM_DVD/PCM_BLURAY roundtrips.

### FILE: `sources/multimedia/ffmpeg/tests/fate/pixfmt.mak`
- **Purpose:** Pixel-format conversion conformance across 8/10/12/16-bit and RGB/YUV families.
- **Key symbols/config:** `PIXFMT_*_LIST`, generated test names, `pixfmt_conversion`/`pixfmt_conversion_ext`.
- **Dependencies:** `SCALE_FILTER`, lavfi test sources, rawvideo/image2 pipeline.
- **Integration role:** Broad guard for swscale/pixfmt conversion correctness.
- **Risks:** Very large matrix; reference maintenance cost; endian/path-specific failures likely.
- **Study notes:** Three tiers: base list, extended precision list, and dedicated 16-bit list.

### FILE: `sources/multimedia/ffmpeg/tests/fate/pixlet.mak`
- **Purpose:** Pixlet decoder regression via MOV sample.
- **Key symbols/config:** Single test forcing output scale to `yuv420p16le`.
- **Dependencies:** `FRAMECRC, MOV, PIXLET, SCALE_FILTER`.
- **Integration role:** Narrow codec-specific smoke/regression test.
- **Risks:** Single sample, limited behavior coverage.
- **Study notes:** Explicit pixel format conversion indicates expected decode depth handling.

### FILE: `sources/multimedia/ffmpeg/tests/fate/probe.mak`
- **Purpose:** Format/codec probe correctness for known edge inputs.
- **Key symbols/config:** `FATE_PROBE_FORMAT`, target-specific `REF`, command templates `probefmt`/`probecodec`, `CMP=oneline`.
- **Dependencies:** Per-demuxer feature gating.
- **Integration role:** Fast sanity checks for libavformat probing decisions.
- **Risks:** Minimal output assertions can miss secondary regressions.
- **Study notes:** Distinguishes container identification vs codec-in-container detection.

### FILE: `sources/multimedia/ffmpeg/tests/fate/prores.mak`
- **Purpose:** ProRes decode variants, alpha handling, metadata bsf, and ffprobe frame introspection.
- **Key symbols/config:** `FATE_PRORES` list, `-skip_alpha` variants, `prores_metadata` bsf check.
- **Dependencies:** MOV + PRORES + `SCALE_FILTER`; bsf and probe paths gated separately.
- **Integration role:** Protects pixel format/alpha semantics and metadata rewrite behavior.
- **Risks:** High bit-depth + alpha conversions are sensitive; skip-alpha behavior easy to regress.
- **Study notes:** Includes both decoder correctness and bitstream-filter output validity.

### FILE: `sources/multimedia/ffmpeg/tests/fate/qoa.mak`
- **Purpose:** QOA decode framecrc checks across multiple sample files.
- **Key symbols/config:** Three explicit tests tied to filenames/variants.
- **Dependencies:** `FRAMECRC, QOA, QOA`.
- **Integration role:** Basic QOA codec regression coverage.
- **Risks:** Small sample set.
- **Study notes:** Also aliases into `fate-audio`.

### FILE: `sources/multimedia/ffmpeg/tests/fate/qt.mak`
- **Purpose:** QuickTime-era codecs/audio formats (8BPS, QDM2, ALAW/ULAW/IMA4/MACE, RPZA, SVQ1/3, QDRAW).
- **Key symbols/config:** `FATE_QT` + `FATE_SVQ3` subgroup; mixed `framecrc`, `md5`, `pcm`.
- **Dependencies:** Multiple codec gates; some scale/aresample requirements.
- **Integration role:** Legacy MOV codec compatibility coverage.
- **Risks:** Some tests commented/disabled with known nondeterminism (`svq3-2` note).
- **Study notes:** Good source for historical codec edge behavior and bitexact constraints.

### FILE: `sources/multimedia/ffmpeg/tests/fate/qtrle.mak`
- **Purpose:** QTRLE decoding across bit-depth modes (1/2/4/8/16/24/32bpp).
- **Key symbols/config:** Split into raw-compatible (`FATE_QTRLE`) vs scale-dependent (`FATE_QTRLE_SCALE`) cases.
- **Dependencies:** MOV+QTRLE; `SCALE_FILTER` for paletted/packed conversions.
- **Integration role:** Ensures depth-specific decode paths and palette handling.
- **Risks:** Pixel-format conversion dependence can conflate decoder vs scaler failures.
- **Study notes:** Useful for mapping which bit-depth paths require RGB conversion.

### FILE: `sources/multimedia/ffmpeg/tests/fate/real.mak`
- **Purpose:** RealAudio/RealMedia decode coverage (RA_144/288, COOK, SIPR, RV20/30/40/60).
- **Key symbols/config:** Separate audio/video groups; SIPR suite with `SIZE_TOLERANCE`; one disabled RA_288 direct test.
- **Dependencies:** RM demux + various decoders, aresample for PCM comparisons.
- **Integration role:** Legacy Real format regression anchor.
- **Risks:** `oneoff`/tolerance usage for some codecs may mask subtle drift.
- **Study notes:** Group aliases (`fate-real*`) help targeted runs by modality.

### FILE: `sources/multimedia/ffmpeg/tests/fate/sbc.mak`
- **Purpose:** SBC encoder/decoder roundtrip tests across rates/channels/profiles.
- **Key symbols/config:** `FATE_SBC_TRANSCODE`, per-case `CMP_SHIFT` compensating codec delay.
- **Dependencies:** `ENCDEC2` with SBC parser + WAV demux/mux + aresample.
- **Integration role:** Validates timing and quality across SBC parameterizations.
- **Risks:** Delay compensation constants are brittle if encoder delay model changes.
- **Study notes:** Compare joint-stereo vs stereo and low-delay options behavior.

### FILE: `sources/multimedia/ffmpeg/tests/fate/screen.mak`
- **Purpose:** Screen-capture codec suite (CSCD, DXTORY, FIC, FMVC, FRAPS, G2M, RSCC, TSCC, VMNC, ZMBV, etc.).
- **Key symbols/config:** Many subgroups (`FATE_FRAPS`, `FATE_RSCC`, `FATE_TSCC2`); frequent `-pix_fmt rgb24 -vf scale`.
- **Dependencies:** Mostly AVI/ASF demux + codec decoders, often `SCALE_FILTER`.
- **Integration role:** Specialized regression set for screen/video-capture codecs.
- **Risks:** Comments indicate known imperfections (dropped/coarse timebase, corrupted final frame), so expectations are intentionally constrained.
- **Study notes:** Review per-codec frame limits/options to understand tolerated defects.

### FILE: `sources/multimedia/ffmpeg/tests/fate/seek.mak`
- **Purpose:** Cross-suite seek correctness tests built from many existing fate artifact sets plus extra edge cases.
- **Key symbols/config:** Dynamic list derivation from `FATE_ACODEC`, `FATE_VSYNTH_LENA`, `FATE_LAVF_*`; `libavformat/tests/seek` driver; dependency link `fate-seek-%: fate-%`.
- **Dependencies:** Very broad; inclusion filtered by enabled baseline fate tests and demuxers.
- **Integration role:** Meta-suite validating demuxer seek behavior using generated/reference assets.
- **Risks:** Complex indirection can make missing tests non-obvious; tight coupling to other suites and generated files.
- **Study notes:** Key mechanism is “only include seek test if corresponding base test is enabled”.

### FILE: `sources/multimedia/ffmpeg/tests/fate/segafilm.mak`
- **Purpose:** Sega FILM (`film_cpk`) remux/mux tests with Cinepak/ADX and rawvideo path.
- **Key symbols/config:** Copy remux tests plus one explicit non-segafilm Cinepak-to-segafilm mux case.
- **Dependencies:** `REMUX`/`TRANSCODE` gates with codec/parser requirements.
- **Integration role:** Container behavior and compatibility guard for niche format.
- **Risks:** Limited vectors; behavior could differ on uncommon stream layouts.
- **Study notes:** The “non-segafilm cinepak” test is a key interoperability edge case.

### FILE: `sources/multimedia/ffmpeg/tests/fate/segment.mak`
- **Purpose:** Segment muxer/ssegment workflows and concatenated header+chunk re-read correctness.
- **Key symbols/config:** Generated data targets (`tests/data/*.m3u8`, header files, concatenated MKV), split-part test matrix (`000/001/002/all`).
- **Dependencies:** HLS/MKV segment muxing, bitstream filters, parser/muxer gates.
- **Integration role:** End-to-end generation + re-ingestion regression for segmentation outputs.
- **Risks:** Relies on generated artifacts and shell `cat`; brittle if header/chunk formatting changes.
- **Study notes:** Important distinction between full playlist decode and manually catenated header+part decode.

### FILE: `sources/multimedia/ffmpeg/tests/fate/source-check.sh`
- **Purpose:** Repo hygiene script: license header checks, include guards, and `av_clip()` pattern linting.
- **Key symbols/config:** Uses `git grep`, `git ls-files`, generated include-guard macro derivation via `sed`/`tr`.
- **Dependencies:** Git repository availability; fallback emits stored ref if not in git checkout.
- **Integration role:** Non-codec static quality gate invoked by fate target.
- **Risks:** Heuristic regex checks can false-positive/false-negative; shell quoting/backticks are legacy style.
- **Study notes:** Inclusion-guard macro normalization strips specific prefixes (`_af_`, `_vf_`, etc.).

### FILE: `sources/multimedia/ffmpeg/tests/fate/source.mak`
- **Purpose:** Wire `fate-source` target to run local source quality script.
- **Key symbols/config:** `FATE += fate-source`, `CMD = runlocal fate/source-check.sh`.
- **Dependencies:** `source-check.sh`.
- **Integration role:** Adds source-hygiene checks into overall fate target graph.
- **Risks:** Depends on local execution environment (`runlocal`) and git context.
- **Study notes:** Minimal wrapper; logic lives entirely in script file.

### FILE: `sources/multimedia/ffmpeg/tests/fate/spdif.mak`
- **Purpose:** SPDIF mux/demux/remux behavior for AAC/AC3/DTS/EAC3/MLP/MP2/MP3/TrueHD.
- **Key symbols/config:** `FATE_SPDIF_REMUX`, direct md5 mux tests, special options (`-dtshd_rate`, `-spdif_flags +be`).
- **Dependencies:** Many codec demux/decoder gates plus SPDIF mux/demux.
- **Integration role:** Validates pass-through wrapping semantics and core-vs-extension handling.
- **Risks:** DTS-HD core fallback behavior is bitrate-sensitive; comments indicate intentional core-only behavior in some cases.
- **Study notes:** Compare remux tests vs direct SPDIF output md5 tests to isolate muxer/demuxer sides.

### FILE: `sources/multimedia/ffmpeg/tests/fate/speedhq.mak`
- **Purpose:** SPEEDHQ rawvideo decode checks (progressive and single-field).
- **Key symbols/config:** Explicit `-f rawvideo -tag:v SHQ2 -video_size ... -pix_fmt yuv422p`.
- **Dependencies:** `FRAMECRC, RAWVIDEO, SPEEDHQ`.
- **Integration role:** Ensures decoder interprets raw stream/tag framing correctly.
- **Risks:** Very narrow sample set and fixed sizes.
- **Study notes:** Input is elementary raw stream, not containerized; good decoder-parsing focus.

### FILE: `sources/multimedia/ffmpeg/tests/fate/subtitles.mak`
- **Purpose:** Broad subtitle demux/decode/remux/encode coverage (ASS, SRT, SCC, MCC, TTML, WebVTT, movtext, dvbsub, etc.).
- **Key symbols/config:** `FATE_SUBTITLES_ASS` + `FATE_SUBTITLES` with many helper commands (`fmtstdout`, `transcode`, `md5`), default `fate-sub-%: CMP = rawdiff`.
- **Dependencies:** Extensive subtitle demuxers/decoders/muxers, iconv, lavfi movie source, caption bitstream filters.
- **Integration role:** Central subtitle pipeline compatibility and metadata/timestamp behavior tests.
- **Risks:** Text-format output and timestamp normalization are sensitive; many conditionally enabled branches.
- **Study notes:** Includes both human-readable subtitle transforms and binary caption workflows (SCC/MCC/EIA-608).

### FILE: `sources/multimedia/ffmpeg/tests/fate/truehd.mak`
- **Purpose:** TrueHD decode/core-bsf checks including downmix and mono edge case.
- **Key symbols/config:** Fixed oneline MD5 refs, `truehd_core` bsf test, explicit downmix expression.
- **Dependencies:** TrueHD demux/decoder/muxer/b sf gates.
- **Integration role:** Focused regression for TrueHD bitstream handling.
- **Risks:** Hash-based checks are strict but sample count is small.
- **Study notes:** Includes both decode output validation and bitstream extraction semantics.

### FILE: `sources/multimedia/ffmpeg/tests/fate/utvideo.mak`
- **Purpose:** UTVIDEO decode matrix (colorspaces/predictors) plus encoder roundtrip tests across pixel formats/predictors.
- **Key symbols/config:** `FATE_UTVIDEO` decode list; `fate-utvideoenc%` template with `OPTS` variants (`-pred left/median/none`).
- **Dependencies:** AVI+UTVIDEO decode; encoder tests need image2/pgmyuv + scale + framemd5 path.
- **Integration role:** Covers both decoder correctness and encoder parameter behavior.
- **Risks:** Large matrix can increase flakiness when scaler/pixfmt internals change.
- **Study notes:** Distinguish decode sample suite from synthetic encode suite.

### FILE: `sources/multimedia/ffmpeg/tests/fate/vbn.mak`
- **Purpose:** VBN encoder/decoder quality/metadata transcode checks for DXT1/DXT5/raw modes.
- **Key symbols/config:** Pattern target `fate-vbn-%`, dynamic `ENC_OPTS`, `refcmp_metadata_transcode ... psnr`.
- **Dependencies:** PNG input, wrapped_avframe pipeline, PSNR/metadata/scale filters.
- **Integration role:** Validates format option mapping and transcode metadata behavior.
- **Risks:** PSNR-based metrics can hide structured artifacts; synthetic scope is limited.
- **Study notes:** `word 3` extraction from target name drives VBN `-format`.

### FILE: `sources/multimedia/ffmpeg/tests/fate/vcodec.mak`
- **Purpose:** Massive encode/decode roundtrip matrix over many video codecs, pixel formats, profiles, and container combos using vsynth sources.
- **Key symbols/config:** Generic `fate-vsynth%` template (`enc_dec`), extensive codec-specific `ENCOPTS/DECOPTS`, grouped codec lists, `FATE_VSYNTH1/2/3/LENA`.
- **Dependencies:** Very broad encoder/decoder/muxer/filter enablement; many tests gated by `ENCDEC`.
- **Integration role:** Core regression backbone for encoder+decoder integration behavior.
- **Risks:** Extremely large and option-heavy; high maintenance burden; subtle shifts in codec defaults can cascade failures.
- **Study notes:** Read in layers: shared template first, then per-codec overrides, then final target expansions/filter-outs (`VSYNTH3_OFF`).

### FILE: `sources/multimedia/ffmpeg/tests/fate/video.mak`
- **Purpose:** Large decoder-focused suite for diverse legacy and niche video formats/codecs.
- **Key symbols/config:** `FATE_VIDEO` plus many subgroups (`FATE_4XM`, `FATE_CFHD`, `FATE_CVID`, `FATE_DXV`, etc.), mostly `framecrc` with deterministic flags.
- **Dependencies:** Wide codec/demux/filter coverage; many tests require `SCALE_FILTER`/`ARESAMPLE_FILTER`.
- **Integration role:** Broad compatibility net across non-mainstream codecs and containers.
- **Risks:** Many old/partial samples with constrained durations/frames; decoding tolerance versus strictness varies.
- **Study notes:** Best navigated by subgroup blocks; comments mark intentional truncations and special handling.

### FILE: `sources/multimedia/ffmpeg/tests/fate/voice.mak`
- **Purpose:** Voice/telephony codec tests (G722, G723.1, G726/G726LE, GSM, QCELP, TrueSpeech).
- **Key symbols/config:** Mix of `framecrc`, `enc_dec_pcm`, `transcode`, `pcm`; per-codec grouping (`FATE_G722`, `FATE_G723_1`, etc.).
- **Dependencies:** Relevant audio demux/decoder/encoder plus aresample in many paths.
- **Integration role:** Regression coverage for speech codecs and bit-rate variants.
- **Risks:** Some comparisons use fuzz/oneoff, making subtle quality drift less visible.
- **Study notes:** G723.1 cases explicitly vary postfilter setting; G726 set sweeps multiple bitrates.

### FILE: `sources/multimedia/ffmpeg/tests/fate/vorbis.mak`
- **Purpose:** Vorbis decode corpus, one encode roundtrip, and chapter probing.
- **Key symbols/config:** `FATE_VORBIS` numbered sample tests with refs; encode test uses `CMP=stddev`; ffprobe chapter test.
- **Dependencies:** OGG/Vorbis decode + aresample; transcode gate for encode path.
- **Integration role:** Historical compatibility set across Vorbis bitstreams and chain behavior.
- **Risks:** Mix of strict/loose metrics; some tests use nonzero fuzz/size tolerance.
- **Study notes:** `fate-vorbis-encode-1` is quality/tolerance based, not exact-bit match.

### FILE: `sources/multimedia/ffmpeg/tests/fate/vpx.mak`
- **Purpose:** VP-family coverage (TrueMotion1/2, VP3/4/5/6/7/8/9, Theora), including large VP8/VP9 vector matrices.
- **Key symbols/config:** Macro suites (`FATE_VP8_SUITE`, `FATE_VP9_SUITE`, `FATE_VP9_PROFILE_SUITE`), numerous generated targets and refs.
- **Dependencies:** Multiple container/codec/parser/filter gates; scale needed for high-bit-depth profile checks.
- **Integration role:** Major conformance matrix for VP decoding and related bitstream filters (`vp9_superframe` path).
- **Risks:** Very high test volume; reference upkeep and runtime cost; known timestamp duplicate caveat for one VP8 sample.
- **Study notes:** Separate legacy duck/VP6 smoke tests from formal VP8/VP9 vector suites.

### FILE: `sources/multimedia/ffmpeg/tests/fate/vqf.mak`
- **Purpose:** TwinVQ decode and VQF demux copy-path checks.
- **Key symbols/config:** PCM compare test (`CMP=oneoff`) + framecrc/md5 demux integrity test.
- **Dependencies:** `PCM, VQF, TWINVQ` and `FRAMECRC, VQF`.
- **Integration role:** Basic coverage for seldom-used VQF/TwinVQ stack.
- **Risks:** Very limited sample coverage.
- **Study notes:** Includes both decoded-audio and copy-path behavior.

### FILE: `sources/multimedia/ffmpeg/tests/fate/vvc.mak`
- **Purpose:** VVC conformance vectors across 8-bit/10-bit/4:2:2/4:4:4 plus targeted regression samples.
- **Key symbols/config:** Sample lists by class, generated `VVC_TESTS_*`, per-class `SCALE_OPTS`.
- **Dependencies:** `VVC_PARSER` and often `SCALE_FILTER` for >8-bit formats.
- **Integration role:** Core decoder conformance for evolving VVC support.
- **Risks:** Large vectors but still selective (`not tested` list in comments); pixel-format conversion can mask pure decode issues.
- **Study notes:** Comments explicitly document excluded conformance streams and reasons.

### FILE: `sources/multimedia/ffmpeg/tests/fate/wavpack.mak`
- **Purpose:** WavPack decode matrix (lossless/lossy, bit depths, float, DSD, channels, speed modes, special cases) plus Matroska mode and tag probing.
- **Key symbols/config:** Typed groups (`FATE_WAVPACK_S8/S16/S24/S32/F32`), md5pipe outputs, matroska remux refs, cuesheet tag probe.
- **Dependencies:** WV demux/WavPack decode plus relevant PCM encoders and aresample.
- **Integration role:** Extensive audio codec compatibility and containerization checks.
- **Risks:** Matrix complexity; tolerance/format conversions may conceal subtle channel-mapping issues.
- **Study notes:** Distinguish pure decode tests from remux/hash invariance and metadata probe tests.

### FILE: `sources/multimedia/ffmpeg/tests/fate/webm-dash-manifest.mak`
- **Purpose:** WebM DASH manifest muxing behavior for aligned/unaligned streams, representation handling, and live manifest options.
- **Key symbols/config:** `FATE_WEBM_DASH_MANIFEST` list; direct ffmpeg commands with `-adaptation_sets`, `-live`, chunk timing options.
- **Dependencies:** `WEBM_DASH_MANIFEST` demux/mux and pipe protocol.
- **Integration role:** Ensures manifest generation semantics remain stable.
- **Risks:** Manifest text output is sensitive to ordering and default-field changes.
- **Study notes:** Live tests validate explicit bandwidth and update/depth fields.

### FILE: `sources/multimedia/ffmpeg/tests/fate/wma.mak`
- **Purpose:** WMAPRO and WMAVOICE decode quality checks plus WMAV1/WMAV2 encode roundtrips.
- **Key symbols/config:** `CMP=oneoff` for WMAPRO, `CMP=stddev` for WMAVOICE/WMA encode, explicit `CMP_TARGET`/`SIZE_TOLERANCE`.
- **Dependencies:** ASF/MOV demux paths, aresample, wmav1/wmav2 encoders for encode tests.
- **Integration role:** Audio regression for Microsoft WMA-family codecs.
- **Risks:** Tolerance-based comparisons can pass minor degradations.
- **Study notes:** Encode tests reuse a common reference WAV via `$(REF)` substitution.

### FILE: `sources/multimedia/ffmpeg/tests/fate/xvid.mak`
- **Purpose:** Xvid/MPEG-4 specific framemd5 checks (custom matrix + IDCT/cpuflags behavior).
- **Key symbols/config:** Two tests, both bitexact/idct-simple; one with `-cpuflags all`.
- **Dependencies:** `FRAMEMD5, M4V, MPEG4, MPEG4VIDEO_PARSER`.
- **Integration role:** Targeted guard for known Xvid parsing/IDCT regression paths.
- **Risks:** Very narrow sample scope.
- **Study notes:** Useful sanity pair for CPU-feature-sensitive decode paths.

