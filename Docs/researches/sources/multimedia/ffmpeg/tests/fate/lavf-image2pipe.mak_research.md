# Research: sources/multimedia/ffmpeg/tests/fate/lavf-image2pipe.mak

Source group: `group-023639-40f3b5bd9868`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/tests/fate/h264.mak`
- **Purpose:** Defines the H.264 FATE matrix: conformance corpus, parser/bsf regression cases, ffprobe metadata checks, and reinit/pixfmt stress tests.
- **Important symbols/config:** `FATE_H264_HIGH_BIT_DEPTH`, `FATE_H264`, `FATE_H264_REINIT_TESTS`, `FATE_H264_FFPROBE`; extensive `fate-h264-conformance-*` `CMD` mappings; conditional inclusion via `$(if $(CONFIG_SCALE_FILTER),...)`.
- **Dependencies:** Heavily gated by `FRAMECRC/FRAMEMD5/DEMDEC/REMUX` calls requiring `H264_DECODER`, `H264_PARSER`, multiple BSFs (`h264_mp4toannexb`, `h264_redundant_pps`, `dts2pts`, etc.), muxers/demuxers, and `SCALE_FILTER`.
- **Integration role:** Central H.264 validation hub feeding `FATE_SAMPLES_AVCONV` and `FATE_SAMPLES_FFPROBE`; validates decode correctness, container edge behavior, and bitstream-filter side effects.
- **Risks:** Very high maintenance surface (huge static test list); subtle gating mistakes can silently drop coverage; comments indicate intentionally-invalid streams that are easy to mis-handle in future refactors.
- **Study notes:** Trace macro expansion of `FATE_H264-$(call ...)` first, then inspect representative buckets: conformance, BSF remux/transcode, extradata reload, ffprobe side-data checks.

## `sources/multimedia/ffmpeg/tests/fate/hap.mak`
- **Purpose:** Tests Hap codec family decoding plus `hapqa_extract` BSF conversion and MOV metadata/tag correctness.
- **Important symbols/config:** `FATE_HAP`, `FATE_HAPQA_EXTRACT_BSF`, generated files `tests/data/hapq_nosnappy.mov` and `hapalphaonly_nosnappy.mov`.
- **Dependencies:** `FRAMECRC` with `MOV/HAP`; BSF coverage requires `HAPQA_EXTRACT_BSF`; ffprobe checks gated by `DEMMUX` requiring MOV demux/mux and HAP decoder.
- **Integration role:** Adds both decode-path and container/bsf roundtrip checks to `FATE_SAMPLES_FFMPEG` and ffprobe verification group.
- **Risks:** Filename mismatch risk (`127x71` names with `127x1` files) and metadata/tag-string sensitivity can cause brittle refs.
- **Study notes:** Compare “snappy vs nosnappy” and “color vs alpha extract” cases to understand what each checksum/probe output is intended to lock down.

## `sources/multimedia/ffmpeg/tests/fate/hevc.mak`
- **Purpose:** Large HEVC conformance and regression suite spanning 8/10/12-bit, 4:2:2/4:4:4, multiview, parser/bsf, metadata, and ffprobe side-data.
- **Important symbols/config:** `HEVC_SAMPLES_*` classes, `FATE_HEVC_VARS`, auto-generated `HEVC_TESTS_*`; per-class `SCALE_OPTS`; targeted tests like `fate-hevc-bsf-mp4toannexb`, `fate-hevc-mv-*`, HDR/DV metadata probes.
- **Dependencies:** Requires combinations of `HEVC_DECODER`, `HEVC_PARSER`, `SCALE_FILTER`, `SETPTS_FILTER`, `EXTRACT_EXTRADATA_BSF`, `DTS2PTS_BSF`, and container mux/demux support.
- **Integration role:** Primary HEVC quality gate for decode determinism, container interactions, and multiview semantics; exports both ffmpeg and ffprobe tests.
- **Risks:** Complex conditional matrix and mixed `.bit/.bin` naming can hide coverage gaps; multiview mapping (`view`, `vidx`, `vpos`) is regression-prone.
- **Study notes:** Start with generated `HEVC_TESTS_*` expansion, then inspect special tests grouped by concern: timestamp/bsf, metadata side-data, multiview mapping.

## `sources/multimedia/ffmpeg/tests/fate/hlsenc.mak`
- **Purpose:** Verifies HLS muxer behavior across playlist flags/types, segmentation modes, fMP4 variants, and selected probing checks.
- **Important symbols/config:** Many generated `tests/data/*.m3u8`; groups `FATE_HLSENC`, `FATE_HLSENC_PROBE`, `FATE_HLSENC_LAVFI`; playlist-text checks via `sed`.
- **Dependencies:** Strong reliance on `LAVFI_INDEV`, HLS/MPEGTS/MP4 muxing, audio codecs (`mp2fixed`, `ac3`), and filters (`hdcd`, `aresample`).
- **Integration role:** End-to-end packager tests (generate playlist+segments, then decode/probe/parse text directives) including no-sample lavfi-only branch.
- **Risks:** Generated artifacts and `sed`-based assertions are format-sensitive; `-re` and timing-related options can be brittle if behavior changes.
- **Study notes:** Separate three layers: media-decoding checksum tests, ffprobe container checks, and pure playlist-directive text checks.

## `sources/multimedia/ffmpeg/tests/fate/hw.mak`
- **Purpose:** Minimal hardware-context smoke test wrapper.
- **Important symbols/config:** `FATE_HWCONTEXT`, `fate-hwdevice` executing `libavutil/tests/hwdevice`.
- **Dependencies:** Only `CONFIG_AVUTIL` gate plus successful build of `libavutil/tests/hwdevice`.
- **Integration role:** Fast sanity check for hwdevice API behavior inside FATE.
- **Risks:** `CMP = null` means only exit status is validated; limited semantic coverage.
- **Study notes:** Pair with `libavutil/tests/hwdevice` source for actual assertions.

## `sources/multimedia/ffmpeg/tests/fate/iamf.mak`
- **Purpose:** Covers IAMF authoring, demux/remux, and stream-group metadata correctness across stereo, immersive layouts, and ambisonics.
- **Important symbols/config:** `FATE_IAMF-*`, `FATE_IAMF_SAMPLES-*`; heavy use of external `stream_group` and `filter_complex` definition files.
- **Dependencies:** `TRANSCODE/REMUX/FRAMECRC` with `IAMF`, `FLAC`, `OPUS`, `ARESAMPLE_FILTER`, plus helper files in `tests/data/filtergraphs` and `tests/data/streamgroups`.
- **Integration role:** Validates FFmpeg’s IAMF stream-group model wiring (IDs, components, dispositions) in both synthetic build and sample-file pathways.
- **Risks:** Complex `-map`/`-streamid` choreography is fragile; metadata schema changes can break many tests at once.
- **Study notes:** Read one simple case (`fate-iamf-stereo`) then one complex (`fate-iamf-9_1_6`) to understand expansion pattern.

## `sources/multimedia/ffmpeg/tests/fate/id3v2.mak`
- **Purpose:** Exercises ID3v2 parsing/writing edge cases: PRIV, invalid tags, COMM descriptor/lang heuristics, TXXX fallback, UTF-16 BOM, chapters.
- **Important symbols/config:** `FATE_ID3V2_FFPROBE`, `FATE_ID3V2_FFMPEG`, `FATE_ID3V2_RAW`; helper binary `libavformat/tests/id3v2`.
- **Dependencies:** Mostly MP3/AIFF remux/decode capability plus `run_with_temp` workflows and ffprobe tag introspection.
- **Integration role:** Locks metadata semantics and backward-compat mapping behavior that are easy to regress when tag parsing logic changes.
- **Risks:** String-key conventions (`comment-...`, raw `COMM`) are subtle; minor parser-policy tweaks may require widespread ref updates.
- **Study notes:** Comments in-file are authoritative for expected COMM parsing rules; use them as behavioral spec.

## `sources/multimedia/ffmpeg/tests/fate/image.mak`
- **Purpose:** Massive image codec suite covering decode, parser, probe, and transcode paths across many formats (DDS/EXR/JPEG/PNG/PSD/TIFF/WebP/etc.).
- **Important symbols/config:** `ADD_SCALE_IF` helper, many `FATE_IMGSUITE_*` generators, grouped aggregators `FATE_IMAGE_FRAMECRC/PROBE/TRANSCODE`.
- **Dependencies:** Broad codec/filter matrix; frequent requirement for `SCALE_FILTER` for pixfmt normalization and multi-size frame handling.
- **Integration role:** Core image regression backbone, validating pixel-format conversions, parser correctness, metadata/side-data propagation, and container-pipe behavior.
- **Risks:** Extremely large breadth and generated targets increase fragility; duplicated target names (e.g., `fate-webp` appears twice) can obscure intent.
- **Study notes:** Understand generator macros first (`FATE_IMGSUITE_*`), then inspect specialized handwritten blocks (EXR layers, JPEG EXIF/ICC, PNG metadata tests).

## `sources/multimedia/ffmpeg/tests/fate/imf.mak`
- **Purpose:** Simple IMF demux verification for CPL with repeat and CPL with audio.
- **Important symbols/config:** `FATE_IMF`, `fate-imf-cpl-with-repeat`, `fate-imf-cpl-with-audio`; gated by `$(call FRAMECRC, IMF)`.
- **Dependencies:** IMF demux support and referenced sample package structure (CPL XML plus assets).
- **Integration role:** Lightweight smoke coverage ensuring IMF playlist parsing and track extraction stay functional.
- **Risks:** Very narrow coverage; mostly copy-path checks.
- **Study notes:** Good entry point before deeper IMF tests in `libavformat/tests/imf`.

## `sources/multimedia/ffmpeg/tests/fate/indeo.mak`
- **Purpose:** Legacy Indeo family decode checks for Indeo2/3/4/5 in AVI/MOV samples.
- **Important symbols/config:** `FATE_INDEO2`, `FATE_INDEO3`, `FATE_INDEO`; simple `framecrc` commands.
- **Dependencies:** Corresponding Indeo decoders and AVI/MOV demuxers.
- **Integration role:** Preserves legacy codec compatibility in mainstream FATE sample set.
- **Risks:** Sparse sample count per codec; possible blind spots on uncommon bitstream modes.
- **Study notes:** Useful as quick canary for decoder breakage after bitstream parser changes.

## `sources/multimedia/ffmpeg/tests/fate/jpeg2000.mak`
- **Purpose:** JPEG 2000 conformance testing based on ITU/ISO profile-0 and HTJ2K vectors, with documented exclusions/deviations.
- **Important symbols/config:** `FATE_JPEG2000DEC` and per-vector tests (`p0_01...`, `ds0_ht_01_b11`), mostly `-flags +bitexact`.
- **Dependencies:** `IMAGE_J2K_PIPE` demux and JPEG2000 decoder; some cases require `CONFIG_SCALE_FILTER` for pixfmt conversions/lowres path.
- **Integration role:** Standards-oriented correctness anchor for codestream decoding behavior.
- **Risks:** Comments indicate known imperfect vectors and unsupported formats; bitexact mode can diverge from perceptual conformance.
- **Study notes:** Treat comment block as test policy doc; it explains why some historically problematic vectors are included anyway.

## `sources/multimedia/ffmpeg/tests/fate/jxl.mak`
- **Purpose:** Tests JPEG XL animated demux detection and parser robustness for special container structures.
- **Important symbols/config:** `FATE_JPEGXL_ANIM_DEMUX`, `FATE_JPEGXL_PARSE`; includes false-positive controls (`belgium`, `lenna256`).
- **Dependencies:** `JPEGXL_ANIM` and `IMAGE_JPEGXL_PIPE` + `JPEGXL_PARSER` gates.
- **Integration role:** Ensures demuxer distinguishes animated vs non-animated files and parser handles edge boxes/TOC permutations.
- **Risks:** Small corpus; animation detection heuristics can regress without broad sample diversity.
- **Study notes:** The “false positive” tests are as important as positive animation cases.

## `sources/multimedia/ffmpeg/tests/fate/lavf-audio.mak`
- **Purpose:** Generic lavf audio mux/demux/enc/dec roundtrip matrix plus WAV chapter probe.
- **Important symbols/config:** `FATE_LAVF_AUDIO`, `FATE_LAVF_AUDIO_RESAMPLE`; shared harness `lavf_audio`; per-target overrides for codec options.
- **Dependencies:** `ENCDEC/ENCMUX` capabilities, optional `CONFIG_ARESAMPLE_FILTER`, and `PIPE_PROTOCOL`.
- **Integration role:** Broad container/audio integration smoke coverage anchored to refs under `tests/ref/lavf`.
- **Risks:** Harness abstraction can mask per-format nuances; architecture-specific instability noted (`fate-lavf-ogg` comment).
- **Study notes:** Examine overridden targets (`ogg`, `peak_only.wav`, `ast`) to see intentional behavior deviations from default harness.

## `sources/multimedia/ffmpeg/tests/fate/lavf-container.mak`
- **Purpose:** Container-focused roundtrip matrix for many muxers/demuxers plus a “lavf-fate” subgroup targeting modern codecs/bitstream handling.
- **Important symbols/config:** `FATE_LAVF_CONTAINER`, `FATE_LAVF_CONTAINER_FATE`; shared harnesses `lavf_container*` and `lavf_container_fate`.
- **Dependencies:** Extensive codec/mux/demux gates; conditional pruning when `ARESAMPLE_FILTER` or `SCALE_FILTER` is missing.
- **Integration role:** Primary container regression surface for timestamps/timecode, attachments, fragmentation, special muxer modes, and codec copy behavior.
- **Risks:** Option-heavy commands are brittle; disabled CRC in known broken paths (`rm`) signals technical debt.
- **Study notes:** Separate classic harness tests from `lavf-fate-*` modern-format checks (AV1/HEVC/VVC/etc.) for easier reasoning.

## `sources/multimedia/ffmpeg/tests/fate/lavf-image.mak`
- **Purpose:** Image container/codec roundtrip matrix using `lavf_image` harness across many image formats and pixel formats.
- **Important symbols/config:** `LAVF_IMAGES` capability macro, `FATE_LAVF_IMAGES`, target-specific command overrides (EXR compression modes, DPX bit depth, XWD variants).
- **Dependencies:** Needs broad encoder+decoder availability plus `IMAGE2` mux/demux and `SCALE_FILTER`.
- **Integration role:** Validates mux/demux fidelity for still images within lavf-oriented harness and reference files.
- **Risks:** Large capability gate can silently exclude many tests on partial builds.
- **Study notes:** EXR targets include `no_file_checksums` mode, indicating metadata variability concerns; compare with `tests/ref/lavf/*`.

## `sources/multimedia/ffmpeg/tests/fate/lavf-image2pipe.mak`
- **Purpose:** Verifies image2pipe encode/decode roundtrips for parser-backed image formats.
- **Important symbols/config:** `LAVF_IMAGE2PIPE` macro and `FATE_LAVF_IMAGE2PIPE` target set (`pbmpipe`, `pgmpipe`, `qoipipe`, etc.).
- **Dependencies:** Requires format encoder/decoder pairs, parser, image2pipe mux/demux, and rawvideo/crc pipeline.
- **Integration role:** Focused check that pipe I/O path remains consistent vs file-based image paths.
- **Risks:** Pipe-specific buffering/format probing differences may regress independently of normal image tests.
- **Study notes:** Good complement to `lavf-image.mak`; failures here often point to parser/pipe boundaries.

## `sources/multimedia/ffmpeg/tests/fate/lavf-video.mak`
- **Purpose:** lavf video harness tests for APNG/FITS/GIF/PDV/Y4M and wrapped avframe behavior.
- **Important symbols/config:** `FATE_LAVF_VIDEO_SCALE`, `FATE_LAVF_VIDEO`; `lavf_video` harness with target-specific pixfmt/options.
- **Dependencies:** Conditional on `CONFIG_SCALE_FILTER` for most targets plus base image2/rawvideo/crc pipeline support.
- **Integration role:** Ensures per-format mux/demux roundtrip correctness for simple video-like formats and edge codecs like PDV.
- **Risks:** Experimental/strict codec options (`pdv`) and skip-frame chaining can be fragile.
- **Study notes:** `fate-lavf-pdv-skip-nokey` reuses generated file from `fate-lavf-pdv`; dependency ordering matters.

## `sources/multimedia/ffmpeg/tests/fate/libavcodec.mak`
- **Purpose:** Runs unit-style binaries in `libavcodec/tests` plus a few config-gated feature-specific checks.
- **Important symbols/config:** `FATE_LIBAVCODEC-*`, many `CMP = null` tests; config-gated entries for CABAC, GOLOMB, metadata BSFs, etc.
- **Dependencies:** Built test executables and corresponding enabled codec/feature flags.
- **Integration role:** Low-level algorithm/API self-tests complement sample-based FATE media tests.
- **Risks:** Null/`/dev/null` comparisons mean pass/fail largely by exit code and internal assertions, not golden output.
- **Study notes:** Map each fate target directly to the underlying test binary for debugging.

## `sources/multimedia/ffmpeg/tests/fate/libavdevice.mak`
- **Purpose:** Minimal libavdevice tests: `timefilter` unit test and ALSA source-listing behavior with no description string.
- **Important symbols/config:** `fate-timefilter`, generated `tests/data/alsa_nodesc.conf`, `fate-alsa-device-list-nodesc`.
- **Dependencies:** `CONFIG_JACK_INDEV` and/or `CONFIG_ALSA_INDEV`; shell env override `ALSA_CONFIG_PATH`.
- **Integration role:** Captures device-layer edge behavior outside normal demux/decode workflows.
- **Risks:** Environment/device-stack sensitivity; output unchecked (`CMP = null`) for ALSA list case.
- **Study notes:** ALSA test is primarily regression guard against crashes/malformed listing handling.

## `sources/multimedia/ffmpeg/tests/fate/libavformat.mak`
- **Purpose:** libavformat unit binary runner set (network/protocol/security/mov/imf/seek utilities).
- **Important symbols/config:** `FATE_LIBAVFORMAT-*`, commented-out async test, always-on `fate-seek_utils`.
- **Dependencies:** Feature flags like `CONFIG_NETWORK`, `CONFIG_SRTP`, `CONFIG_IMF_DEMUXER`, and built test binaries.
- **Integration role:** Validates core format/protocol primitives independent of ffmpeg CLI sample workflows.
- **Risks:** Limited output checking detail; many tests rely on executable’s internal validation.
- **Study notes:** Use this file to discover which subsystems have dedicated libavformat unit binaries.

## `sources/multimedia/ffmpeg/tests/fate/libavutil.mak`
- **Purpose:** Broad libavutil unit-test entrypoint for crypto, math, data structures, metadata helpers, pixfmt utilities, etc.
- **Important symbols/config:** Large `FATE_LIBAVUTIL` list; some feature-gated tests (`PIXELUTILS`, threads).
- **Dependencies:** `CONFIG_AVUTIL` and per-feature flags; built `libavutil/tests/*` binaries.
- **Integration role:** Foundational correctness layer for utility code used by all higher FFmpeg components.
- **Risks:** Many `CMP = null` checks emphasize runtime success over strict output snapshots.
- **Study notes:** For failures, inspect corresponding `libavutil/tests/<name>.c`; target names map 1:1.

## `sources/multimedia/ffmpeg/tests/fate/libswresample.mak`
- **Purpose:** Exhaustive swresample quality/regression matrix across sample rates, internal formats, interpolation modes, exact-rational modes, and async behavior.
- **Important symbols/config:** Generators `CROSS_TEST`, `ARESAMPLE*`; giant table of `CMP_TARGET` and `SIZE_TOLERANCE` per generated target.
- **Dependencies:** `ARESAMPLE` filter pipeline, lavfi sources/files, and specific filter chains (`asetpts`, `asetnsamples`, `atrim`).
- **Integration role:** Numeric quality benchmark suite (stddev-based) beyond binary pass/fail, guarding DSP behavior shifts.
- **Risks:** Highly sensitive to algorithmic or platform-level numeric changes; maintaining expected thresholds is expensive.
- **Study notes:** Understand one generator template and how targets are auto-instantiated; then use `CMP_TARGET` entries as acceptance criteria spec.

## `sources/multimedia/ffmpeg/tests/fate/libswscale.mak`
- **Purpose:** swscale unit/sample tests for pixdesc queries, floating-point comparisons, slice-scaling utility, colorspace/range transforms, and unstable-path self-checks.
- **Important symbols/config:** `FATE_LIBSWSCALE`, `SWS_SLICE_TEST`, `FATE_LIBSWSCALE_FFMPEG`; conditional `CONFIG_UNSTABLE` and endianness guard.
- **Dependencies:** `libswscale/tests/*` binaries, `tools/scale_slice_test`, sample files, and `SCALE_FILTER`.
- **Integration role:** Combines internal swscale test binaries with real-media transformation checks.
- **Risks:** Explicit big-endian exclusion for ops-list checksum indicates cross-arch divergence.
- **Study notes:** Distinguish unit binaries from ffmpeg filter-path checks (`fate-sws-yuv-*`).

## `sources/multimedia/ffmpeg/tests/fate/lossless-audio.mak`
- **Purpose:** Sample-based decode verification for multiple lossless/near-lossless audio codecs and containers.
- **Important symbols/config:** `FATE_SAMPLES_LOSSLESS_AUDIO-*`, alias target `fate-lossless-wmall`.
- **Dependencies:** Codec demux/dec support and often `ARESAMPLE_FILTER`; includes encrypted TTA path with `-password`.
- **Integration role:** Ensures practical decode correctness on real-world lossless samples.
- **Risks:** Mostly decode-only checks; limited encode/remux coverage in this file.
- **Study notes:** MD5/CRC outputs are normalized audio checksums; compare format-specific quirks (e.g., s24le expectations for WMA24).

## `sources/multimedia/ffmpeg/tests/fate/lossless-video.mak`
- **Purpose:** Decode regression tests for legacy lossless video codecs (Lagarith, LOCO, MSRLE/MSZH, VBLE, Zerocodec, zlib-in-AVI).
- **Important symbols/config:** `FATE_LAGARITH`, `FATE_LOCO`, `FATE_LOSSLESS_VIDEO`; multi-mode `ticket4119` fps_mode variants.
- **Dependencies:** Codec decoders and mostly AVI demux path; some tests require `SCALE_FILTER`.
- **Integration role:** Protects compatibility with archival/legacy lossless video formats.
- **Risks:** Small sample sets per codec may miss corner cases; behavior around framerate modes is specifically fragile (ticket-based tests).
- **Study notes:** `ticket4119` variants are targeted regression probes for timestamp/frame pacing differences.

## `sources/multimedia/ffmpeg/tests/fate/matroska.mak`
- **Purpose:** Comprehensive Matroska/WebM remux/mux/demux regression suite: compression modes, side data, HDR/DOVI metadata, cues/front-index behavior, subtitles, language/disposition, stereo/spherical/video signaling.
- **Important symbols/config:** `FATE_MATROSKA-*`, `FATE_MATROSKA_FFPROBE-*`, `FATE_MATROSKA_FFMPEG_FFPROBE-*`; many transcode/remux scenarios with targeted comments documenting intent.
- **Dependencies:** Wide dependency matrix across muxers/demuxers, parsers, decoders, BSFs (`extract_extradata`, `h264_metadata`, `setts`, etc.), and audio/video codecs.
- **Integration role:** One of the richest container-behavior specs in FATE; validates nuanced Matroska/WebM semantics and interoperability across many codec types.
- **Risks:** High complexity and option density; subtle timestamp/cue/default-track semantics can regress with unrelated muxer changes.
- **Study notes:** Use comments as test contract; they explicitly define expected muxer/demuxer behaviors and why each scenario exists.

