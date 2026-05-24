# Research: sources/multimedia/ffmpeg/tests/ref/fate/iamf-ambisonic_1-projection-demux

Source group: `group-023664-4e35881d94d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/iamf-ambisonic_1-projection-demux`
Purpose: golden demux/metadata reference for IAMF ambisonic projection. Important symbols/config: 4 mono Opus streams (`tb=1/48000`), IAMF Audio Element (`id=0x12c`, ambisonic mode, 4x4 near-identity demixing matrix), IAMF Mix Presentation (`id=0x2a`, parameter IDs 998/999, loudness fields). Dependencies: IAMF demuxer + stream-group/metadata printers. Integration role: catches regressions in IAMF group parsing and dependent stream flags. Risks/study notes: very schema-sensitive (IDs, gains, loudness rationals, localized labels).

### `sources/multimedia/ffmpeg/tests/ref/fate/iamf-stereo`
Purpose: end-to-end IAMF stereo sample reference (file hash/size + packets + stream groups). Important symbols/config: FLAC stereo stream, skip-samples side info, audio element type 0, mix presentation with two submixes (stereo + binaural, shared `parameter_id=100`). Dependencies: IAMF mux/demux + FLAC path + metadata formatting. Integration role: validates scalable/binaural submix structure and metadata round-trip. Risks/study notes: shared parameter IDs and dual-submix semantics are easy to break.

### `sources/multimedia/ffmpeg/tests/ref/fate/iamf-stereo-demux`
Purpose: demux-only IAMF stereo metadata baseline. Important symbols/config: AAC stereo stream (`tb=1/48000`), IAMF Audio Element + Mix Presentation, `stream_id=300`, loudness/peak rational fields. Dependencies: IAMF demuxer and ffprobe-like dump formatting. Integration role: ensures elementary-stream codec independence from IAMF container metadata. Risks/study notes: fragile on field naming/ordering and loudness value formatting.

### `sources/multimedia/ffmpeg/tests/ref/fate/id-cin-video`
Purpose: decode reference for Interplay CIN-like video+audio content. Important symbols/config: rawvideo 320x240 @ `tb=1/14`, PCM s16le stereo 22050 Hz packets with CRCs. Dependencies: CIN demux/decode + packet timestamp handling. Integration role: verifies A/V interleaving and stable decode checksums. Risks/study notes: timing coupling between 14 fps video and 22050 Hz audio can regress in mux timing code.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-chapters`
Purpose: ID3v2 chapter parsing reference in AIFF. Important symbols/config: chapter blocks with `start/end` in ms and per-chapter tags (`title`, `description`, `genre`, etc.), plus format-level tags. Dependencies: ID3v2 metadata parser + chapter mapping. Integration role: confirms chapter extraction and tag attachment to both chapter and container scopes. Risks/study notes: chapter time base (`1/1000`) and mixed tag keys are parsing edge cases.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-comm`
Purpose: COMMENT/TXXX mapping behavior baseline. Important symbols/config: raw frame dumps mapped to `comment` and `comment-eng` keys. Dependencies: ID3v2 text frame key-normalization logic. Integration role: guards default-language vs explicit-language key naming. Risks/study notes: locale/key canonicalization drift can silently change output keys.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-comm-dashed-descriptor`
Purpose: COMMENT descriptor containing dashes baseline. Important symbols/config: `comment-Foo-Bar-eng=test`. Dependencies: descriptor tokenizer in ID3 parser. Integration role: prevents incorrect split of descriptor vs language when descriptor includes `-`. Risks/study notes: delimiter ambiguity is the core hazard.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-comm-descriptor`
Purpose: COMMENT with long descriptor and language mapping baseline. Important symbols/config: `comment-MusicMatch_Bio-eng=test`. Dependencies: COMM/TXXX normalization rules. Integration role: ensures descriptor preservation in generated key. Risks/study notes: special characters/underscores can be normalized incorrectly.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-comm-descriptor-no-lang`
Purpose: COMMENT descriptor without language baseline. Important symbols/config: trailing `-` language slot retained (`comment-MusicMatch_Bio-`). Dependencies: parser handling of empty language field. Integration role: catches fallback-language behavior changes. Risks/study notes: easy to accidentally collapse empty-lang keys.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-comm-invalid-lang`
Purpose: invalid language token behavior baseline. Important symbols/config: `comment-xyz=test` kept as-is. Dependencies: ID3 language validation and fallback policy. Integration role: ensures parser does not drop/repair unknown language codes unexpectedly. Risks/study notes: stricter validation could break compatibility.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-comm-lang-as-descriptor`
Purpose: ambiguous lang/descriptor parsing baseline. Important symbols/config: `comment-eng-` treated as descriptor-style key. Dependencies: key parsing precedence rules. Integration role: protects legacy behavior for ambiguous COMM-derived keys. Risks/study notes: parser refactors may reinterpret token positions.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-comm-long-descriptor`
Purpose: longer descriptor mapping check. Important symbols/config: `comment-foobar=test`. Dependencies: text frame decode + key construction. Integration role: regression net for nonstandard descriptor naming. Risks/study notes: low-level but catches subtle key-format churn.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-comm-multi-invalid-lang`
Purpose: multi-token descriptor + invalid lang handling baseline. Important symbols/config: `comment-desc-xyz=test`. Dependencies: split/validation logic in parser. Integration role: ensures full key retention across invalid-lang cases. Risks/study notes: aggressive sanitization may lose token segments.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-comm-raw-key`
Purpose: raw key passthrough behavior baseline. Important symbols/config: frame displayed as `COMM` key directly. Dependencies: raw-key mode in metadata extraction path. Integration role: verifies compatibility mode that avoids normalized naming. Risks/study notes: toggling defaults can alter key namespace.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-comm-raw-key-suffix`
Purpose: raw key with language suffix baseline. Important symbols/config: `COMM-eng=test`. Dependencies: same raw-key extraction path. Integration role: checks suffix retention under raw mode. Risks/study notes: suffix stripping regressions are likely if normalization leaks in.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-comm-sort`
Purpose: “sort” descriptor key behavior baseline. Important symbols/config: `comment-sort=test`. Dependencies: descriptor mapping code. Integration role: guards specific legacy naming used by some taggers. Risks/study notes: parser cleanup may inadvertently remap this key.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-lyrics`
Purpose: lyrics frame mapping reference. Important symbols/config: `USLT` and language-specific `lyrics-fra` extraction. Dependencies: USLT/TXXX frame decode and encoding handling. Integration role: validates lyric key naming conventions. Risks/study notes: language code and frame-type handling can drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-priv`
Purpose: private ID3 frame extraction baseline. Important symbols/config: format tags `id3v2_priv.testowner` and binary payload rendering (`\x00\x01\x02`). Dependencies: PRIV parser + binary-to-text escaping. Integration role: ensures owner keys and payload bytes survive decode. Risks/study notes: binary escaping changes break golden output.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-priv-remux`
Purpose: remux regression for PRIV frame preservation in MP3. Important symbols/config: file hash/size, MP3 packets with skip-samples, same `id3v2_priv.*` tags present after remux. Dependencies: muxer tag writer + demuxer tag reader consistency. Integration role: ensures round-trip metadata fidelity. Risks/study notes: remux metadata rewrite paths often drop unknown/private frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-txxx`
Purpose: generic TXXX mapping baseline. Important symbols/config: `foobar=baz` extraction. Dependencies: ID3v2 user-text frame parser. Integration role: minimal sanity check for user-defined text handling. Risks/study notes: key/value separator handling is brittle across encodings.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-utf16-bom`
Purpose: UTF-16 BOM metadata decode reference with non-ASCII tags. Important symbols/config: Cyrillic stream/format tags, mixed video/audio streams, explicit `channel_layout=hexagonal`. Dependencies: BOM-aware text decoding + AIFF demux. Integration role: catches Unicode decoding and tag propagation regressions. Risks/study notes: encoding fallback and locale handling are high-risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/id3v2-wma-comm`
Purpose: cross-ecosystem tag mapping baseline (WMA-like tag names through ID3 path). Important symbols/config: many `WM/*`, `MusicMatch_*`, duplicate `track` tags, empty `comment`/`lyrics-eng`. Dependencies: metadata dictionary merge/order semantics. Integration role: validates coexistence of heterogeneous tag namespaces. Risks/study notes: duplicate keys/order can vary with dictionary implementation.

### `sources/multimedia/ffmpeg/tests/ref/fate/idroq-video-encode`
Purpose: encode-output fingerprint for id RoQ video path. Important symbols/config: single hash digest output. Dependencies: encoder determinism and bitstream writer. Integration role: quick regression sentinel for exact encoded bytes. Risks/study notes: highly sensitive to even benign encoder tuning changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/iff-byterun1`
Purpose: IFF ByteRun1 decode baseline. Important symbols/config: one rawvideo frame (320x240, SAR 5/6) with CRC. Dependencies: IFF RLE decoder + pixel unpacking. Integration role: validates byterun decompression and geometry metadata. Risks/study notes: SAR metadata defaults can shift unexpectedly.

### `sources/multimedia/ffmpeg/tests/ref/fate/iff-demux`
Purpose: IFF demux interleaving reference (video + planar audio). Important symbols/config: `iff_ilbm` video stream + `pcm_s8_planar` stereo audio at 14977 Hz; packet timeline with flags. Dependencies: IFF demuxer chunk parser, ILBM video parser, audio chunk timing. Integration role: checks packetization order, durations, and mixed-stream clocks. Risks/study notes: odd sample rate and variable packet sizes stress timestamp math.

### `sources/multimedia/ffmpeg/tests/ref/fate/iff-fibonacci`
Purpose: checksum-only regression for IFF Fibonacci audio codec path. Important symbols/config: single digest. Dependencies: decoder output determinism. Integration role: lightweight guard for decode changes without verbose dump. Risks/study notes: little observability beyond pass/fail hash mismatch.

### `sources/multimedia/ffmpeg/tests/ref/fate/iff-ilbm`
Purpose: ILBM decode baseline. Important symbols/config: one rawvideo frame (320x240) CRC. Dependencies: ILBM bitplane decode/conversion. Integration role: validates basic ILBM→raw conversion. Risks/study notes: palette/plane-order bugs may only surface as CRC changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/iff-pcm`
Purpose: checksum sentinel for IFF PCM path. Important symbols/config: single digest output. Dependencies: demux + PCM decode correctness. Integration role: coarse regression check. Risks/study notes: hash-only test gives no localization for failures.

### `sources/multimedia/ffmpeg/tests/ref/fate/imf`
Purpose: textual parser self-test for IMF package structures (CPL/PKL/AssetMap). Important symbols/config: UUID comparisons, marker resources, audio track resources, explicit “should fail” CPL case and error-emission sections. Dependencies: IMF XML parsers and validation helpers. Integration role: verifies both success and failure paths of IMF metadata parsing. Risks/study notes: strict XML/schema handling and error wording are fragile.

### `sources/multimedia/ffmpeg/tests/ref/fate/imf-cpl-with-audio`
Purpose: IMF CPL playback/decode reference including audio timeline. Important symbols/config: rawvideo 640x360 @24fps + pcm_s24le stereo 48k, long interleaved packet CRC stream with nonuniform final packet sizes. Dependencies: IMF CPL resolver + MXF essence reading + AV sync/timestamp conversion. Integration role: validates composition assembly with audio continuity. Risks/study notes: edit-rate conversion and boundary packet durations are regression-prone.

### `sources/multimedia/ffmpeg/tests/ref/fate/imf-cpl-with-repeat`
Purpose: IMF CPL repeat/edit decision reference. Important symbols/config: jpeg2000 stream with repeated identical packet CRCs over frame range (indicating repeated asset references). Dependencies: CPL segment repeat handling + frame addressing. Integration role: ensures repeated resources are expanded correctly on timeline. Risks/study notes: off-by-one in repeat counts easily changes frame sequence.

### `sources/multimedia/ffmpeg/tests/ref/fate/imgutils`
Purpose: comprehensive libavutil image buffer/layout test dump. Important symbols/config: bitmap mask output, `image_fill` plane counts/linesizes/offsets across many pixel formats, and `image_fill_black` CRCs for unknown/tv/pc ranges. Dependencies: `imgutils` pixel format descriptors, line-size computation, color-range-aware black fill. Integration role: broad ABI/behavior lock for pixel format math. Risks/study notes: any new/changed pixfmt descriptor or range rule will churn many lines.

### `sources/multimedia/ffmpeg/tests/ref/fate/indeo2-delta`
Purpose: Indeo2 delta-coded decode regression reference. Important symbols/config: 160x120 rawvideo frame CRC sequence over 114 frames. Dependencies: indeo2 decoder motion/delta reconstruction. Integration role: catches drift in predictive decode path across long sequence. Risks/study notes: tiny decoder arithmetic changes cascade into many CRC mismatches.

### `sources/multimedia/ffmpeg/tests/ref/fate/indeo2-intra`
Purpose: Indeo2 intra-only decode baseline. Important symbols/config: 160x120 rawvideo CRC timeline over 130 frames. Dependencies: indeo2 intra block decode path. Integration role: separates intra regressions from delta-path regressions. Risks/study notes: frame count/timing and CRC determinism are both strict.

### `sources/multimedia/ffmpeg/tests/ref/fate/indeo3-1`
Purpose: Indeo3 decode regression set #1. Important symbols/config: 160x120 rawvideo @10 fps, per-frame CRCs (40 frames). Dependencies: indeo3 decoder. Integration role: validates one bitstream variant/corner case. Risks/study notes: repeated CRC patterns suggest GOP/reuse behavior; decoder refactors can alter.

### `sources/multimedia/ffmpeg/tests/ref/fate/indeo3-2`
Purpose: Indeo3 decode regression set #2 with different geometry/timebase. Important symbols/config: 320x188, `tb=200/2997`, long CRC sequence. Dependencies: indeo3 + timestamp scaling. Integration role: stresses non-integer frame timing and larger frame path. Risks/study notes: rounding in `tb` conversion can affect packet timestamps/order.

### `sources/multimedia/ffmpeg/tests/ref/fate/indeo4`
Purpose: Indeo4 decoder reference. Important symbols/config: 320x240 rawvideo @15 fps, 100-frame CRC sequence. Dependencies: indeo4 bitstream parser/IDCT/motion code. Integration role: broad decoder stability check. Risks/study notes: long golden output means high sensitivity to minor algorithmic changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/indeo5`
Purpose: Indeo5 decoder reference. Important symbols/config: 240x180 rawvideo @15 fps with extended CRC timeline. Dependencies: indeo5 decoder path. Integration role: validates legacy codec support and determinism. Risks/study notes: chronology includes many subtle transitions; hard to localize failures without bisect tooling.

### `sources/multimedia/ffmpeg/tests/ref/fate/interplay-mve-16bit`
Purpose: Interplay MVE 16-bit video decode baseline. Important symbols/config: 640x320 rawvideo with frame CRC progression (initial zero frames then varying). Dependencies: MVE demux + 16-bit decode path. Integration role: checks palette/16-bit conversion and frame command handling. Risks/study notes: initial black frames are useful sentinels for state initialization bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/interplay-mve-8bit`
Purpose: Interplay MVE 8-bit video decode baseline. Important symbols/config: 432x320 rawvideo with long CRC sequence. Dependencies: MVE 8-bit frame decode path/palette handling. Integration role: complements 16-bit test to cover indexed-color pipeline. Risks/study notes: palette update timing can cause widespread CRC drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/iscc`
Purpose: ISCC codec decode reference. Important symbols/config: huge rawvideo frames (1760x968) and 5 frame CRCs. Dependencies: ISCC decoder + buffer allocation paths for large frames. Integration role: validates high-resolution decode correctness and memory layout. Risks/study notes: large frame sizes stress overflow/stride calculations.

### `sources/multimedia/ffmpeg/tests/ref/fate/iv8-demux`
Purpose: IV8 demux/packetization baseline. Important symbols/config: MPEG-4 video stream with extradata, 704x576, 25-ish packets and flag annotations (`F=0x3` near end). Dependencies: IV8 demux parser and timestamp extraction. Integration role: ensures stable packet boundaries/timestamps from legacy container. Risks/study notes: non-exact timestamp increments (`32399`, `35999`) expose rounding edge cases.

### `sources/multimedia/ffmpeg/tests/ref/fate/j2k-dwt`
Purpose: unit-style numerical validation for JPEG2000 DWT kernels. Important symbols/config: 5/3 integer (`milli-err2=0`), 9/7 integer (`~95-124` milli-err2), 9/7 float (`err2=0`) over random decompositions/borders. Dependencies: DWT implementations in codec utilities. Integration role: catches math/precision regressions in wavelet transforms. Risks/study notes: tolerance interpretation must remain consistent across platforms.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000-dcinema`
Purpose: D-Cinema JPEG2000 decode baseline. Important symbols/config: 1920x1080 rawvideo, 2 frame CRCs at 24 fps. Dependencies: JPEG2000 decoder in cinema profile. Integration role: verifies profile-specific decode compatibility. Risks/study notes: profile constraint handling changes can break this despite generic J2K passing.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-ds0_ht_01_b11`
Purpose: JPEG2000 HTJ2K-related decode sample baseline (single-frame). Important symbols/config: 128x128 one raw frame CRC. Dependencies: JPEG2000 decoder codestream mode handling. Integration role: spot-checks a specific codestream variant. Risks/study notes: single-frame scope means limited coverage but high specificity.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_01`
Purpose: JPEG2000 decode conformance sample baseline. Important symbols/config: 128x128 one-frame CRC. Dependencies: J2K core decode path. Integration role: anchor case for p0_* sample set. Risks/study notes: compare with related p0 files for geometry-dependent bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_02`
Purpose: J2K decode with unusual dimensions baseline. Important symbols/config: 64x126 one-frame CRC. Dependencies: tile/stride handling for non-power-of-two heights. Integration role: catches dimension-edge decode bugs. Risks/study notes: odd height can expose off-by-one in buffer loops.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_03`
Purpose: J2K decode baseline (256x256). Important symbols/config: one-frame CRC. Dependencies: standard J2K decode path. Integration role: mid-size reference in p0 suite. Risks/study notes: shared CRC with `_p0_15` indicates duplicate/alias sample behavior worth noting.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_04`
Purpose: J2K decode baseline (640x480). Important symbols/config: one-frame CRC. Dependencies: larger frame decode + memory path. Integration role: validates practical-resolution codestream handling. Risks/study notes: buffer size arithmetic regression risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_05`
Purpose: J2K decode baseline (1024x1024). Important symbols/config: one-frame CRC at high resolution. Dependencies: decoder performance/memory correctness path. Integration role: catches large-square image handling regressions. Risks/study notes: high memory footprint stresses allocator assumptions.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_07`
Purpose: J2K decode baseline (2048x2048). Important symbols/config: very large frame, one CRC. Dependencies: max-dimension decode path. Integration role: stress test for dimensions and throughput-critical code. Risks/study notes: overflow/stride bugs likely to surface here first.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_08`
Purpose: J2K decode baseline with asymmetric geometry. Important symbols/config: 257x1536 one-frame CRC. Dependencies: odd width + tall frame handling. Integration role: tests component alignment/packing edge cases. Risks/study notes: odd widths often break SIMD assumptions.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_09`
Purpose: tiny-image J2K decode baseline. Important symbols/config: 17x37 one-frame CRC. Dependencies: small-buffer/tile edge code. Integration role: catches boundary checks in minimal sizes. Risks/study notes: small sizes can bypass vectorized paths and hide divergent behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_10`
Purpose: J2K decode baseline (64x64). Important symbols/config: one-frame CRC. Dependencies: baseline decode logic. Integration role: canonical small square sample. Risks/study notes: low complexity; mainly smoke coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_11`
Purpose: one-row-like J2K decode edge case. Important symbols/config: 128x1 one-frame CRC. Dependencies: vertical transform boundary handling. Integration role: catches row/line special-case bugs. Risks/study notes: height=1 is a classic edge condition for wavelet pipelines.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_12`
Purpose: tiny odd-dimension J2K edge baseline. Important symbols/config: 3x5 one-frame CRC. Dependencies: minimal codestream decode path. Integration role: validates extreme bounds. Risks/study notes: easy to regress with unchecked assumptions about block sizes.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_14`
Purpose: non-power-of-two square J2K baseline. Important symbols/config: 49x49 one-frame CRC. Dependencies: resolution level math. Integration role: tests odd decomposition handling. Risks/study notes: border extension math sensitivity.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_15`
Purpose: duplicate-geometry J2K baseline for cross-sample consistency. Important symbols/config: 256x256 CRC matching `_p0_03`. Dependencies: parser path differences despite same decoded output. Integration role: ensures distinct codestreams decode identically where expected. Risks/study notes: mismatch vs `_p0_03` suggests parser-level regression.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpeg2000dec-p0_16`
Purpose: additional 128x128 J2K baseline. Important symbols/config: CRC matching `_p0_01`/`ds0_ht_01_b11`. Dependencies: alternate codestream packaging path. Integration role: checks equivalence across encoding variants. Risks/study notes: useful for identifying packet-header vs image-core bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpegls-2bpc`
Purpose: JPEG-LS decode baseline at 2 bits/component. Important symbols/config: 711x711 one-frame CRC. Dependencies: JPEG-LS low-bit-depth decoder. Integration role: verifies non-8bit precision handling. Risks/study notes: bit unpacking paths are precision-sensitive.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpegls-3bpc`
Purpose: JPEG-LS decode baseline at 3 bpc. Important symbols/config: same geometry with different CRC. Dependencies: JPEG-LS predictor/context for 3bpc. Integration role: validates depth-specific coding behavior. Risks/study notes: shared dimensions isolate bit-depth logic regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpegls-5bpc`
Purpose: JPEG-LS decode baseline at 5 bpc. Important symbols/config: 711x711 CRC. Dependencies: medium bit-depth decode path. Integration role: broadens depth coverage. Risks/study notes: transition across packed/unpacked internal representations can fail.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpegls-7bpc`
Purpose: JPEG-LS decode baseline at 7 bpc. Important symbols/config: 711x711 CRC. Dependencies: near-8bit JPEG-LS path. Integration role: catches fencepost errors before full 8-bit paths. Risks/study notes: code paths may assume 8/16 bpc and mishandle 7.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpegls-ilv0-rst`
Purpose: JPEG-LS interleave mode 0 + restart marker baseline. Important symbols/config: 128x88 one-frame CRC. Dependencies: restart interval reset logic + interleave mode handling. Integration role: verifies state reset correctness. Risks/study notes: restart-marker handling bugs often only appear on long sequences; this is a focused sentinel.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpegls-ilv1-rst`
Purpose: JPEG-LS interleave mode 1 + restart marker baseline. Important symbols/config: same decoded CRC as ilv0 sample. Dependencies: mode-specific deinterleave logic. Integration role: checks equivalence/validity across interleave modes for this sample. Risks/study notes: surprising identical CRC is useful to detect mode mis-selection bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-12bpp`
Purpose: 12-bit JPEG decode baseline. Important symbols/config: 999x749 raw frame CRC. Dependencies: JPEG decoder high-bit-depth path. Integration role: protects rarely used 12bpp support. Risks/study notes: quantization/sample precision conversion is fragile.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-exif-autorotate`
Purpose: EXIF autorotation behavior reference (enabled). Important symbols/config: source hash/size, output geometry 300x200, yuv420p frame metadata, EXIF side data preserved. Dependencies: MJPEG decoder + EXIF parser + autorotate logic. Integration role: ensures physical frame orientation is applied while keeping EXIF payload accessible. Risks/study notes: rotation policy changes impact width/height and pixel format outputs.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-exif-noautorotate`
Purpose: EXIF orientation behavior when autorotate is not applied. Important symbols/config: output remains 200x300 rgb24, displaymatrix side data (`rotation=-90`) plus EXIF side data. Dependencies: side-data emission path and rotation-matrix generation. Integration role: verifies metadata-only orientation signaling mode. Risks/study notes: easy confusion between pixel-rotated output and displaymatrix tagging.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-exif-rotation-override`
Purpose: EXIF rotation override baseline. Important symbols/config: output 200x300 yuv420p with explicit identity displaymatrix (`rotation=0`) and EXIF side data. Dependencies: rotation override option handling and side-data precedence. Integration role: validates that override suppresses inherited rotation semantics. Risks/study notes: precedence between EXIF orientation and user override is high-risk behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-icc`
Purpose: ICC profile extraction baseline for JPEG. Important symbols/config: 128x128 `yuvj444p`, color range/space fields, ICC side data size 3144. Dependencies: JPEG APP marker parsing + side-data export. Integration role: ensures ICC payload survives decode and color metadata is exposed. Risks/study notes: profile chunk assembly/order bugs can silently corrupt color management.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-jfif`
Purpose: JFIF metadata decode baseline. Important symbols/config: 807x538 frame with SAR derived from JFIF density (`72/72`). Dependencies: JPEG/JFIF header parser. Integration role: verifies SAR propagation from JFIF fields. Risks/study notes: density-unit interpretation can alter SAR unexpectedly.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-rgb-1`
Purpose: JPEG RGB decode variant baseline #1. Important symbols/config: 64x64 rgb24-size frame CRC. Dependencies: JPEG color transform path. Integration role: one of several RGB subsampling/layout conformance checks. Risks/study notes: color conversion matrix selection differences show as CRC drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-rgb-2`
Purpose: JPEG RGB decode variant baseline #2. Important symbols/config: 64x64 one-frame CRC with SAR 0/1 metadata. Dependencies: same RGB decode path with variant headers. Integration role: catches header-dependent behavior differences. Risks/study notes: SAR defaulting may vary across parser changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-rgb-221`
Purpose: JPEG RGB 2x2/2x1-like sampling variant baseline. Important symbols/config: 64x43 frame CRC. Dependencies: chroma sampling parser + RGB output path. Integration role: validates non-square sampling cases. Risks/study notes: MCU alignment at odd heights is common failure source.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-rgb-3`
Purpose: JPEG RGB variant baseline #3. Important symbols/config: 64x64 frame CRC (different from other variants). Dependencies: marker/scans parsing differences. Integration role: broadens coverage of RGB codestream permutations. Risks/study notes: progressive/baseline nuances can leak into RGB path.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-rgb-4`
Purpose: JPEG RGB variant baseline #4. Important symbols/config: 64x64 frame CRC with SAR 0/1. Dependencies: decoder compatibility with alternate metadata. Integration role: regression guard for parser behavior under different container headers. Risks/study notes: metadata normalization can change dumped SAR.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-rgb-5`
Purpose: JPEG RGB variant producing smaller packet size (likely different packing). Important symbols/config: 64x64 frame size 8192 and unique CRC. Dependencies: decode + pixel format selection path. Integration role: catches changes in output format assumptions for RGB JPEGs. Risks/study notes: potential silent pix_fmt switches if decoder heuristics change.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-rgb-baseline`
Purpose: baseline-scan RGB JPEG decode reference. Important symbols/config: 64x43 frame CRC. Dependencies: baseline JPEG entropy decode. Integration role: paired with progressive test for scan-mode coverage. Risks/study notes: baseline/progressive codepath divergence.

### `sources/multimedia/ffmpeg/tests/ref/fate/jpg-rgb-progressive`
Purpose: progressive-scan RGB JPEG decode reference. Important symbols/config: 64x43 frame CRC distinct from baseline sample. Dependencies: progressive scan refinement decoder. Integration role: ensures progressive decode parity and stability. Risks/study notes: coefficient refinement stages are easy to regress.

### `sources/multimedia/ffmpeg/tests/ref/fate/jv`
Purpose: JV video decode baseline. Important symbols/config: 320x200 rawvideo, sparse frame timestamps (`0,2,3...`) and CRCs. Dependencies: JV decoder/frame timing. Integration role: validates decode correctness and nonuniform PTS handling. Risks/study notes: initial black frame (`CRC=0`) useful for initialization checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/jv-demux`
Purpose: JV demux baseline with audio. Important symbols/config: video codec `jv` + mono `pcm_u8` 22050 Hz; mixed packet sequence and frame flags. Dependencies: JV demuxer, audio chunk extraction, timestamp mapping. Integration role: verifies interleaving, stream properties, and end flags (`F=0x2`). Risks/study notes: large first audio packet + subsequent small packets can expose duration calculation bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/jxl-anim-demux-belgium`
Purpose: JPEG XL demux baseline for still/animation container case. Important symbols/config: codec reported `jpegxl`, 768x512, one packet. Dependencies: JXL demuxer and codec-type selection. Integration role: checks detection and stream metadata for this sample. Risks/study notes: ambiguity between still and anim codec IDs can regress.

### `sources/multimedia/ffmpeg/tests/ref/fate/jxl-anim-demux-icos4d`
Purpose: JPEG XL animation demux baseline. Important symbols/config: codec `jpegxl_anim`, `tb=1/1000`, 48x48, packet duration 0. Dependencies: JXL anim timeline parsing. Integration role: validates animated codestream identification and timing base. Risks/study notes: zero-duration packet formatting may change with policy updates.

### `sources/multimedia/ffmpeg/tests/ref/fate/jxl-anim-demux-lenna256`
Purpose: JXL demux baseline for still-like sample in anim test set. Important symbols/config: codec `jpegxl`, 256x256 one packet. Dependencies: demuxer stream type inference. Integration role: complements anim cases to ensure correct still detection. Risks/study notes: classification heuristics can flip codec ID.

### `sources/multimedia/ffmpeg/tests/ref/fate/jxl-anim-demux-newton`
Purpose: second JPEG XL animation demux baseline. Important symbols/config: codec `jpegxl_anim`, 128x96, `tb=1/1000`, one packet duration 0. Dependencies: JXL animation headers parsing. Integration role: cross-sample validation of anim metadata extraction. Risks/study notes: small anims may hit different code branches than larger ones.

### `sources/multimedia/ffmpeg/tests/ref/fate/jxl-multiframe-permuted-toc`
Purpose: multi-frame JXL TOC ordering regression test. Important symbols/config: 2400x2400 stream with six packets, repeated CRC for frames 3 and 5. Dependencies: JXL container TOC parsing and frame order reconstruction. Integration role: ensures permuted TOC is decoded in intended frame order. Risks/study notes: frame index permutation bugs are subtle and hard to diagnose without this kind of sample.

### `sources/multimedia/ffmpeg/tests/ref/fate/jxl-small-ext-box`
Purpose: JXL container small external box handling baseline. Important symbols/config: 8x8 stream, four identical packets/CRCs. Dependencies: JXL box parser for small ext boxes. Integration role: guards against parser breakage on small box lengths. Risks/study notes: repeated identical frames can mask temporal bugs; focus is container parsing.

### `sources/multimedia/ffmpeg/tests/ref/fate/jxs-concat-demux`
Purpose: JPEG XS concat demux baseline. Important symbols/config: codec `jpegxs`, 256x256, two identical packets/CRCs. Dependencies: JXS demuxer + concatenated stream handling. Integration role: validates multiple concatenated codestream extraction. Risks/study notes: concat boundary detection errors can duplicate/drop frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/kgv1`
Purpose: KGV1 decode long-run baseline. Important symbols/config: 320x240 rawvideo with long sequence: many zero frames, changing CRCs midstream, long repeated tail CRCs, then return to zero. Dependencies: KGV1 decoder state machine. Integration role: stresses run-length/state persistence behavior. Risks/study notes: repeated-frame optimization/state reset bugs are likely.

### `sources/multimedia/ffmpeg/tests/ref/fate/kmvc`
Purpose: KMVC decoder baseline. Important symbols/config: 320x160 rawvideo with long CRC evolution from initial black frames. Dependencies: KMVC codec implementation. Integration role: checks palette/delta updates across many frames. Risks/study notes: many close CRC transitions imply high sensitivity to single-bit decode errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/lagarith-red`
Purpose: Lagarith decode baseline on constant-color content. Important symbols/config: 320x240, 25 frames all same CRC. Dependencies: Lagarith decompressor + color plane handling. Integration role: validates lossless stability and frame-to-frame determinism. Risks/study notes: constant content is good for detecting unintended temporal artifacts.

### `sources/multimedia/ffmpeg/tests/ref/fate/lagarith-rgb24`
Purpose: Lagarith RGB24 decode baseline. Important symbols/config: 480x256, 4 frames with unique CRCs. Dependencies: Lagarith RGB24 path. Integration role: checks RGB packed decode correctness. Risks/study notes: pixel order/channel swizzle regressions likely manifest here.

### `sources/multimedia/ffmpeg/tests/ref/fate/lagarith-rgb32`
Purpose: Lagarith RGB32 decode baseline with alpha/padding bytes. Important symbols/config: 720x480, initial black frames then varied CRCs. Dependencies: Lagarith RGBA decode path. Integration role: verifies 32-bit pixel unpack and frame sequencing. Risks/study notes: alpha-channel defaults and stride alignment are common failure points.

### `sources/multimedia/ffmpeg/tests/ref/fate/lagarith-ticket4119`
Purpose: regression test for historical ticket #4119 (VFR-like timestamps). Important symbols/config: only three frames at PTS 0/25/50 with specific CRCs. Dependencies: Lagarith decode + timestamp retention. Integration role: checks sparse-frame timestamp behavior. Risks/study notes: CFR forcing can alter semantics this test expects.

### `sources/multimedia/ffmpeg/tests/ref/fate/lagarith-ticket4119-cfr`
Purpose: CFR-converted reference for ticket #4119 stream. Important symbols/config: dense PTS 0..73 with repeated CRC blocks mapping sparse source frames. Dependencies: frame duplication logic for CFR output. Integration role: validates deterministic expansion from sparse to CFR timeline. Risks/study notes: off-by-one duplication boundaries are critical.

### `sources/multimedia/ffmpeg/tests/ref/fate/lagarith-ticket4119-pass`
Purpose: pass-through reference for ticket #4119 behavior. Important symbols/config: same sparse 3-frame sequence as original. Dependencies: non-CFR path. Integration role: companion to CFR/VFR tests for mode-dependent behavior. Risks/study notes: ensures no unintended normalization happens in pass mode.

### `sources/multimedia/ffmpeg/tests/ref/fate/lagarith-ticket4119-vfr`
Purpose: explicit VFR mode reference for ticket #4119. Important symbols/config: identical 3-frame sparse PTS output. Dependencies: VFR timestamp handling. Integration role: ensures VFR mode preserves original timing. Risks/study notes: mode-selection regressions would collapse to CFR-like output.

### `sources/multimedia/ffmpeg/tests/ref/fate/lagarith-yuy2`
Purpose: Lagarith YUY2 decode baseline. Important symbols/config: 1024x768 single-frame CRC. Dependencies: YUY2 unpack path. Integration role: covers packed YUV lossless decode. Risks/study notes: packed-component byte ordering is the key risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/lagarith-yv12`
Purpose: Lagarith YV12 decode baseline. Important symbols/config: 256x240 two frames with distinct CRCs. Dependencies: planar YUV 4:2:0 path. Integration role: complements YUY2/RGB Lagarith tests. Risks/study notes: chroma plane ordering (YV12 vs I420) is a classic pitfall.

### `sources/multimedia/ffmpeg/tests/ref/fate/lavf-pdv-skip-nokey`
Purpose: libavformat PDV seek/skip behavior baseline without keyframe constraints. Important symbols/config: two output frames at PTS 0 and 2, small packet sizes. Dependencies: lavf seek/skip logic around non-key packets. Integration role: regression guard for specific demux seek policy. Risks/study notes: keyframe heuristics and skip flags can change observed frame count.

### `sources/multimedia/ffmpeg/tests/ref/fate/lead-yuv420p`
Purpose: LEAD codec decode baseline (yuv420p variant). Important symbols/config: 320x240 one-frame CRC. Dependencies: LEAD decoder + yuv420 output. Integration role: confirms baseline decode correctness. Risks/study notes: single-frame test is narrow but catches hard failures.

### `sources/multimedia/ffmpeg/tests/ref/fate/lead-yuv420p-half`
Purpose: LEAD decode baseline for half-rate/alternate timing sample. Important symbols/config: 480x320, `tb=1001/30000`, one-frame CRC. Dependencies: LEAD parser with alternate frame-rate metadata. Integration role: checks timing metadata interpretation. Risks/study notes: non-integer NTSC-like time base sensitivity.

### `sources/multimedia/ffmpeg/tests/ref/fate/lead-yuv420p-zero`
Purpose: LEAD decode baseline with zero-like edge parameters. Important symbols/config: 352x288 one-frame CRC. Dependencies: LEAD decoder edge-case path. Integration role: catches previously problematic zero-parameter handling. Risks/study notes: likely tied to legacy bug reproduction.

### `sources/multimedia/ffmpeg/tests/ref/fate/lead-yuv444p`
Purpose: LEAD decode baseline for yuv444p output. Important symbols/config: 320x240 one-frame CRC, larger raw payload size than 420. Dependencies: LEAD color format negotiation/output. Integration role: validates non-subsampled chroma path. Risks/study notes: plane size math and format selection can regress.

### `sources/multimedia/ffmpeg/tests/ref/fate/lfg`
Purpose: statistical test of FFmpeg’s pseudo-random generator output quality. Important symbols/config: PRN0..PRN999 sample set, sample mean/stddev vs expected, z-score/p-value, normality metric. Dependencies: `lfg` PRNG implementation and test harness math. Integration role: guards deterministic sequence/statistical profile. Risks/study notes: compiler/architecture differences could affect floating accumulation if not stabilized.

### `sources/multimedia/ffmpeg/tests/ref/fate/libaom-hdr10-plus`
Purpose: HDR10+ dynamic metadata extraction baseline from libaom output. Important symbols/config: SMPTE 2094-40 fields (target luminance, MaxSCL, distribution percentiles, knee point, Bezier anchors). Dependencies: AV1 side-data parsing + HDR10+ mapper. Integration role: ensures dynamic HDR metadata survives encode/decode chain. Risks/study notes: field ordering and rational formatting are strict in golden files.

### `sources/multimedia/ffmpeg/tests/ref/fate/libavcodec-htmlsubtitles`
Purpose: HTML-to-ASS subtitle sanitizer/converter unit test. Important symbols/config: mappings for `<b>/<i>`, headings, `<br>` variants, email-like angle-bracket text preservation. Dependencies: libavcodec subtitle parser/formatter. Integration role: protects text transformation rules and escaping behavior. Risks/study notes: parser tweaks can introduce regressions in nested/malformed tag handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/libsvtav1-hdr10`
Purpose: HDR static metadata extraction baseline for SVT-AV1. Important symbols/config: mastering display primaries/whitepoint/luminance and content light level side data. Dependencies: SVT-AV1 bitstream SEI/OBU metadata mapping to side data. Integration role: validates HDR10 signaling interoperability. Risks/study notes: rational denominator conventions must stay stable.

### `sources/multimedia/ffmpeg/tests/ref/fate/libx264-hdr10`
Purpose: HDR metadata extraction baseline for x264 stream. Important symbols/config: unregistered SEI plus mastering display metadata and CLL metadata values. Dependencies: H.264 SEI parser + side-data export. Integration role: checks preservation of HDR10 static metadata in H.264 pipeline. Risks/study notes: presence/order of multiple side-data entries can change with parser refactors.

### `sources/multimedia/ffmpeg/tests/ref/fate/libx264-simple`
Purpose: simple libx264 encode/decode frame-info baseline. Important symbols/config: frame PTS/DTS progression, fixed 176x144 yuv420p, later frames with `pkt_dts=N/A` (reordering/end flush behavior). Dependencies: x264 encoding + ffprobe frame dump semantics. Integration role: smoke test for basic encode and timestamp consistency. Risks/study notes: B-frame/reorder policy changes can alter DTS availability.

### `sources/multimedia/ffmpeg/tests/ref/fate/limited_input_seek`
Purpose: checksum-only regression for limited-input seek behavior. Important symbols/config: single digest. Dependencies: demux seek code under constrained input. Integration role: quick pass/fail sentinel for seek logic. Risks/study notes: hash-only output gives little debugging context.

### `sources/multimedia/ffmpeg/tests/ref/fate/limited_input_seek-copyts`
Purpose: checksum-only regression for limited-input seek with `copyts`. Important symbols/config: single digest distinct from non-copyts case. Dependencies: timestamp-copying seek path. Integration role: ensures `copyts` mode changes are intentional and stable. Risks/study notes: timestamp policy changes can silently invalidate expected hash.

### `sources/multimedia/ffmpeg/tests/ref/fate/lmlm4-demux`
Purpose: LMLM4 demux reference with MPEG-4 video + MP2 audio. Important symbols/config: video extradata, 30000/1001 video time base, audio `tb=1/90000`, many video packets with undefined DTS (`INT64_MIN`) interleaved with regular audio packets. Dependencies: demux parser, timestamp fallback logic, stream interleaver. Integration role: validates handling of missing video DTS while maintaining audio continuity. Risks/study notes: undefined DTS formatting/ordering is especially fragile.

### `sources/multimedia/ffmpeg/tests/ref/fate/loco-rgb`
Purpose: LOCO codec RGB decode baseline. Important symbols/config: 188x128 rawvideo, 5 frame CRC sequence. Dependencies: LOCO RGB decompressor. Integration role: validates predictor-based lossless decode for RGB variant. Risks/study notes: predictor implementation changes quickly alter CRCs.

### `sources/multimedia/ffmpeg/tests/ref/fate/loco-yuy2`
Purpose: LOCO codec YUY2 decode baseline. Important symbols/config: 188x128, 3 frame CRCs, smaller frame size than RGB. Dependencies: LOCO packed-YUV decode path. Integration role: complements RGB test for chroma-interleaved output path. Risks/study notes: packed component ordering/stride handling risk.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-alac`
Purpose: checksum baseline for ALAC lossless decode. Important symbols/config: single digest. Dependencies: ALAC decoder deterministic PCM output. Integration role: coarse regression guard. Risks/study notes: no packet/metadata context for failure triage.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-meridianaudio`
Purpose: checksum baseline for Meridian lossless decoder path. Important symbols/config: single digest. Dependencies: corresponding codec decoder. Integration role: sanity sentinel for rare codec support. Risks/study notes: hash-only observability limitation.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-monkeysaudio-399`
Purpose: checksum baseline for Monkey’s Audio v3.99 decode. Important symbols/config: single digest. Dependencies: APE decoder legacy mode. Integration role: tracks compatibility with older APE profiles. Risks/study notes: version-specific branch changes can break this only.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-monkeysaudio-legacy`
Purpose: checksum baseline for older Monkey’s Audio legacy bitstream. Important symbols/config: single digest. Dependencies: legacy APE parser/decode path. Integration role: complements 3.99 test with older framing assumptions. Risks/study notes: legacy branch often under-tested outside FATE.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-osq`
Purpose: checksum baseline for OSQ lossless decode path. Important symbols/config: digest (shared with `lossless-rka`). Dependencies: decoder + sample fixture. Integration role: verifies deterministic audio output. Risks/study notes: shared digest suggests identical decoded payloads; fixture confusion is possible.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-rka`
Purpose: checksum baseline for RKA lossless decode. Important symbols/config: digest matches OSQ test. Dependencies: RKA decoder. Integration role: separate codec-path coverage despite identical final checksum. Risks/study notes: equal digest can hide codec-specific bugs if fixtures decode to same stream.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-shorten`
Purpose: checksum baseline for Shorten decoder. Important symbols/config: single digest. Dependencies: Shorten lossless audio decoder. Integration role: protects legacy decoder behavior. Risks/study notes: minimal introspection beyond final hash.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-tak`
Purpose: TAK lossless decode integrity reference. Important symbols/config: final `CRC=0x4ec0971f`. Dependencies: TAK decoder + CRC computation harness. Integration role: lightweight correctness check. Risks/study notes: CRC-only test cannot pinpoint framing vs sample conversion issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-tta`
Purpose: TTA lossless decode integrity reference. Important symbols/config: final `CRC=0xb2b8b6d9`. Dependencies: TTA decoder. Integration role: validates expected PCM checksum. Risks/study notes: encryption/header variations tested separately.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-tta-encrypted`
Purpose: encrypted TTA decode baseline. Important symbols/config: final `CRC=0x4563745f`. Dependencies: TTA decryption + decode path. Integration role: ensures encrypted-stream support remains functional. Risks/study notes: key/crypto handling changes are high impact.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-wma`
Purpose: WMA lossless decode checksum baseline. Important symbols/config: single digest. Dependencies: WMA lossless decoder. Integration role: broad compatibility sentinel. Risks/study notes: hash-only, no timing/metadata diagnostics.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-wma24-1`
Purpose: WMA Pro/Lossless 24-bit variant baseline #1. Important symbols/config: single digest. Dependencies: 24-bit decode path. Integration role: version/bit-depth specific guard. Risks/study notes: sample format conversion changes likely affect digest.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-wma24-2`
Purpose: WMA24 variant baseline #2. Important symbols/config: distinct digest from #1. Dependencies: alternate stream features in same codec family. Integration role: expands branch coverage for WMA24 parser/decoder. Risks/study notes: subtle block-mode differences may only surface here.

### `sources/multimedia/ffmpeg/tests/ref/fate/lossless-wma24-rawtile`
Purpose: WMA24 rawtile mode checksum baseline. Important symbols/config: single digest. Dependencies: rawtile-specific decode branch. Integration role: catches regressions in uncommon packetization mode. Risks/study notes: rarely used path; tests are critical despite low observability.

### `sources/multimedia/ffmpeg/tests/ref/fate/lscr`
Purpose: LSCR decoder baseline. Important symbols/config: 320x240 rawvideo, 16 frame CRC sequence. Dependencies: LSCR codec implementation. Integration role: validates decoding over short clip with diverse frame outputs. Risks/study notes: moderate sequence length provides better localization than hash-only tests.

### `sources/multimedia/ffmpeg/tests/ref/fate/m4v`
Purpose: M4V decode baseline (likely VFR/normal path). Important symbols/config: 320x240 rawvideo @ `tb=1/5`, 42 frame CRC sequence. Dependencies: MPEG-4 video demux/decode from `.m4v`. Integration role: ensures stable decode and timestamps. Risks/study notes: paired CFR test indicates timing policy relevance.

### `sources/multimedia/ffmpeg/tests/ref/fate/m4v-cfr`
Purpose: CFR-normalized baseline for same M4V content. Important symbols/config: output sequence matches `m4v` reference values. Dependencies: CFR handling path. Integration role: confirms that this sample yields identical effective frame timeline under CFR mode. Risks/study notes: if future demux timing changes, this parity may break.

### `sources/multimedia/ffmpeg/tests/ref/fate/magicyuv-rgb`
Purpose: MagicYUV RGB decode baseline. Important symbols/config: 208x232 one-frame CRC and payload size. Dependencies: MagicYUV RGB decoder. Integration role: format-specific smoke test. Risks/study notes: channel order and predictor tuning are common breakpoints.

### `sources/multimedia/ffmpeg/tests/ref/fate/magicyuv-rgba`
Purpose: MagicYUV RGBA decode baseline. Important symbols/config: same geometry with larger 4-channel frame size and CRC. Dependencies: alpha-aware MagicYUV path. Integration role: validates alpha plane handling. Risks/study notes: alpha defaults/premultiplication assumptions must stay unchanged.

### `sources/multimedia/ffmpeg/tests/ref/fate/magicyuv-y400i`
Purpose: MagicYUV grayscale/interleaved variant baseline. Important symbols/config: 208x232 one-frame CRC, smallest payload among variants. Dependencies: monochrome decode path. Integration role: ensures non-RGB/non-4:2:x mode support. Risks/study notes: chroma-less path can regress when refactoring shared code.

### `sources/multimedia/ffmpeg/tests/ref/fate/magicyuv-y420`
Purpose: MagicYUV YUV420 baseline. Important symbols/config: 208x232 one-frame CRC with expected subsampled size. Dependencies: planar 4:2:0 decode path. Integration role: validates common YUV mode. Risks/study notes: plane offset/stride computations are key.

### `sources/multimedia/ffmpeg/tests/ref/fate/magicyuv-y422i`
Purpose: MagicYUV YUV422 interleaved baseline. Important symbols/config: 208x232 one-frame CRC. Dependencies: 4:2:2 interleaved decode. Integration role: covers packed/interleaved chroma mode distinct from 420/444. Risks/study notes: byte packing and chroma phase can regress.

### `sources/multimedia/ffmpeg/tests/ref/fate/magicyuv-y444`
Purpose: MagicYUV YUV444 baseline. Important symbols/config: 208x232 one-frame CRC, full-chroma payload size. Dependencies: 4:4:4 decode path. Integration role: validates highest chroma resolution mode. Risks/study notes: mode negotiation bugs may silently downsample.

### `sources/multimedia/ffmpeg/tests/ref/fate/magicyuv-y4444i`
Purpose: MagicYUV YUV4444 interleaved/alpha variant baseline. Important symbols/config: 208x232 one-frame CRC, largest payload like RGBA class. Dependencies: 4:4:4:4 decode path. Integration role: ensures extra component handling in YUV family. Risks/study notes: component ordering and alpha placement are fragile.

### `sources/multimedia/ffmpeg/tests/ref/fate/mathematics`
Purpose: unit-test output for libavutil math helpers. Important symbols/config: validated results for `av_gcd`, `av_rescale`, `av_rescale_rnd`, `AV_ROUND_PASS_MINMAX`, large-value scaling, `av_rescale_q`, `av_compare_ts`, `av_compare_mod`, `av_rescale_delta`, `av_add_stable`. Dependencies: core integer/rational math routines used across mux/demux/codec timing. Integration role: foundational correctness guard for timestamp arithmetic throughout FFmpeg. Risks/study notes: overflow behavior and rounding mode semantics are critical; many high-level regressions originate here.

