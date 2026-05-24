# Research: sources/multimedia/ffmpeg/tests/ref/fate/webm-dash-manifest-unaligned-audio-streams

Source group: `group-023675-3994540c6ac8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/webm-av1-extradata-update`
- **Purpose:** Golden FATE output for WebM+AV1 where codec extradata is present and packet sequence is validated.
- **Important symbols/config:** `#extradata 0: 35`, `codec_id=av1`, `240x100`, `sar=3/1`, per-packet CRC/hash values and `F=0x0`.
- **Dependencies:** WebM demuxing, AV1 bitstream parsing, framecrc/fate checksum path.
- **Integration role:** Detects regressions in AV1-in-WebM extradata handling and packetization.
- **Risks/study notes:** Very hash-sensitive; benign encoder/muxer changes can require ref refresh.

### `sources/multimedia/ffmpeg/tests/ref/fate/webm-dash-chapters`
- **Purpose:** Validates WebM DASH audio parsing plus chapter extraction.
- **Important symbols/config:** Vorbis stream (`44100`, mono), large `extradata`, `[CHAPTER]` blocks with `time_base=1/1000000000` and titled chapter tags.
- **Dependencies:** WebM demuxer, chapter/tag parser, Vorbis headers.
- **Integration role:** Guards chapter timing/title retention in DASH-oriented WebM content.
- **Risks/study notes:** Nanosecond chapter timing can expose rounding issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/webm-dash-manifest`
- **Purpose:** Reference static MPD for WebM on-demand profile.
- **Important symbols/config:** `type="static"`, profile `webm-on-demand:2012`, video+audio AdaptationSets, `SegmentBase` `indexRange` + `Initialization` ranges.
- **Dependencies:** DASH manifest writer (`webm_dash_manifest` path), stream metadata extraction.
- **Integration role:** Canonical output for muxer manifest structure and attributes.
- **Risks/study notes:** Attribute ordering/formatting can break exact-text tests.

### `sources/multimedia/ffmpeg/tests/ref/fate/webm-dash-manifest-live`
- **Purpose:** Reference dynamic MPD for live WebM DASH.
- **Important symbols/config:** `type="dynamic"`, profile `isoff-live:2011`, `SegmentTemplate` with `$RepresentationID$/$Number$`, `minimumUpdatePeriod`.
- **Dependencies:** Live DASH manifest generation logic.
- **Integration role:** Ensures live template naming and timing fields stay stable.
- **Risks/study notes:** Empty `availabilityStartTime=""` is intentional and easy to regress.

### `sources/multimedia/ffmpeg/tests/ref/fate/webm-dash-manifest-live-bandwidth`
- **Purpose:** Variant live MPD focusing on explicit low `bandwidth` propagation.
- **Important symbols/config:** Same as live manifest, but `bandwidth="100"`/`"200"` on reps.
- **Dependencies:** Manifest bandwidth selection/serialization.
- **Integration role:** Prevents normalization or override bugs in bandwidth output.
- **Risks/study notes:** Small numeric values are useful edge cases.

### `sources/multimedia/ffmpeg/tests/ref/fate/webm-dash-manifest-representations`
- **Purpose:** Static MPD with multiple video representations of different resolutions.
- **Important symbols/config:** Two reps (`640x360`, `320x240`), `subsegmentAlignment="false"`.
- **Dependencies:** AdaptationSet/Representation metadata assembly.
- **Integration role:** Verifies representation-level width/height and index/init ranges.
- **Risks/study notes:** Distinguishes set-level vs rep-level attributes.

### `sources/multimedia/ffmpeg/tests/ref/fate/webm-dash-manifest-unaligned-audio-streams`
- **Purpose:** MPD reference for audio streams that are not subsegment aligned.
- **Important symbols/config:** Audio-only set, `bitstreamSwitching="false"`, `subsegmentAlignment="false"`.
- **Dependencies:** Alignment detection and manifest flagging.
- **Integration role:** Ensures muxer does not advertise unsafe switching.
- **Risks/study notes:** Critical for ABR correctness; wrong flags can cause playback failures.

### `sources/multimedia/ffmpeg/tests/ref/fate/webm-dash-manifest-unaligned-video-streams`
- **Purpose:** MPD reference for unaligned video streams.
- **Important symbols/config:** `subsegmentAlignment="false"`, `subsegmentStartsWithSAP="0"`.
- **Dependencies:** Keyframe/SAP analysis in DASH manifest generation.
- **Integration role:** Guards signaling for non-switchable video representations.
- **Risks/study notes:** SAP signaling errors are high-impact for DASH clients.

### `sources/multimedia/ffmpeg/tests/ref/fate/webm-hdr10-plus-remux`
- **Purpose:** Confirms HDR10+ dynamic metadata survives WebM remux.
- **Important symbols/config:** VP9 packet with side data type `HDR10+ Dynamic Metadata (SMPTE 2094-40)` and detailed metadata fields.
- **Dependencies:** Side-data remux path, VP9/WebM container support.
- **Integration role:** Regression guard for HDR10+ metadata preservation/inspection.
- **Risks/study notes:** Side-data schema changes can invalidate detailed dumps.

### `sources/multimedia/ffmpeg/tests/ref/fate/webm-webvtt-remux`
- **Purpose:** Validates WebM WebVTT remux with multiple subtitle streams and side data.
- **Important symbols/config:** Subtitle streams with `codec_id=webvtt`, `WebVTT ID`/`WebVTT Settings` side-data hashes, stream dispositions (`default`, `forced`, `captions`, etc.).
- **Dependencies:** Matroska/WebM subtitle mux/demux, side-data and disposition mapping.
- **Integration role:** Ensures metadata-rich subtitle semantics are preserved.
- **Risks/study notes:** High complexity; easy to regress per-stream flags or side-data duplication.

### `sources/multimedia/ffmpeg/tests/ref/fate/webp-anim`
- **Purpose:** Animated WebP decode timing/content checksum baseline.
- **Important symbols/config:** `tb=1/25`, variable frame durations (including long holds), rawvideo checksums.
- **Dependencies:** WebP demux/decoder animation timing logic.
- **Integration role:** Catches frame-duration and frame-content regressions.
- **Risks/study notes:** Duration handling (hold frames) is the key behavior under test.

### `sources/multimedia/ffmpeg/tests/ref/fate/webp-chfmt1`
- **Purpose:** WebP animation/channel format transition test (variant 1).
- **Important symbols/config:** `tb=2/25`, `488x488`, constant decoded frame size with varying durations.
- **Dependencies:** WebP decode path for animated/changing frame properties.
- **Integration role:** Verifies stable output across frame-format transitions.
- **Risks/study notes:** Timing and blend/format transitions are fragile areas.

### `sources/multimedia/ffmpeg/tests/ref/fate/webp-chfmt2`
- **Purpose:** WebP format-change stress sample (variant 2).
- **Important symbols/config:** `tb=3/100`, `320x240`, alternating decoded sizes (`192000` vs `307200`) indicating pixel format/layout changes.
- **Dependencies:** Decoder pixel-format negotiation and per-frame output.
- **Integration role:** Detects regressions in dynamic output format handling.
- **Risks/study notes:** Downstream filters may assume constant frame format.

### `sources/multimedia/ffmpeg/tests/ref/fate/webp-rgb-lena-lossless`
- **Purpose:** Single-frame lossless WebP RGB baseline (Lena sample).
- **Important symbols/config:** `128x128`, raw frame checksum.
- **Dependencies:** WebP lossless decoder.
- **Integration role:** Simple correctness sentinel.
- **Risks/study notes:** Minimal scope; good for quick breakage detection.

### `sources/multimedia/ffmpeg/tests/ref/fate/webp-rgb-lena-lossless-rgb24`
- **Purpose:** RGB24-specific output baseline for same source family.
- **Important symbols/config:** `128x128`, smaller raw frame size than RGBA outputs.
- **Dependencies:** Pixel format conversion/output selection.
- **Integration role:** Guards color-channel packing/output format behavior.
- **Risks/study notes:** Useful for catching accidental alpha insertion/removal.

### `sources/multimedia/ffmpeg/tests/ref/fate/webp-rgb-lossless`
- **Purpose:** Tiny synthetic RGB lossless decode baseline.
- **Important symbols/config:** `12x8`, one frame checksum.
- **Dependencies:** WebP lossless decode.
- **Integration role:** Low-cost smoke test.
- **Risks/study notes:** Tiny dimensions often expose boundary bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/webp-rgb-lossless-palette-predictor`
- **Purpose:** Tests lossless palette/predictor path.
- **Important symbols/config:** `100x30`, single-frame checksum.
- **Dependencies:** WebP lossless palette predictor logic.
- **Integration role:** Protects niche predictor implementation.
- **Risks/study notes:** Edge-case path; easy to miss in broader tests.

### `sources/multimedia/ffmpeg/tests/ref/fate/webp-rgb-lossy-q80`
- **Purpose:** Lossy RGB WebP decode baseline at quality-related sample.
- **Important symbols/config:** `12x8`, one checksum.
- **Dependencies:** WebP lossy decoder.
- **Integration role:** Contrasts with lossless path baselines.
- **Risks/study notes:** Quantization behavior changes can alter checksum.

### `sources/multimedia/ffmpeg/tests/ref/fate/webp-rgba-lossless`
- **Purpose:** RGBA lossless decode baseline.
- **Important symbols/config:** `12x8`, frame size consistent with alpha-bearing output.
- **Dependencies:** WebP alpha/lossless decoding.
- **Integration role:** Ensures alpha plane decoding correctness.
- **Risks/study notes:** Alpha premultiplication bugs can surface here.

### `sources/multimedia/ffmpeg/tests/ref/fate/webp-rgba-lossy-q80`
- **Purpose:** RGBA lossy decode baseline.
- **Important symbols/config:** `12x8`, single frame checksum.
- **Dependencies:** WebP lossy + alpha path.
- **Integration role:** Covers combined lossy+alpha code path.
- **Risks/study notes:** Less common path than RGB-only lossy.

### `sources/multimedia/ffmpeg/tests/ref/fate/westwood-aud`
- **Purpose:** Westwood AUD ADPCM decode packet baseline.
- **Important symbols/config:** `codec_id=adpcm_ima_ws`, `22050` mono, mostly `1024`-sample packets with short tail.
- **Dependencies:** ADPCM IMA Westwood decoder/demux.
- **Integration role:** Verifies packet timing and decode consistency.
- **Risks/study notes:** Tail packet sizing is a common off-by-one area.

### `sources/multimedia/ffmpeg/tests/ref/fate/wmv3-drm-dec`
- **Purpose:** DRM-protected WMV3 decode output baseline (decoded frames).
- **Important symbols/config:** rawvideo at `320x176`, long frame checksum sequence.
- **Dependencies:** WMV3 decoder path with DRM-capable sample handling.
- **Integration role:** Ensures decode still works and frame outputs remain stable.
- **Risks/study notes:** Timestamp irregularities near start suggest tricky container timing.

### `sources/multimedia/ffmpeg/tests/ref/fate/wmv3-drm-nodec`
- **Purpose:** Nodecode packet-level baseline for DRM WMV3 + WMA Voice.
- **Important symbols/config:** Two streams, explicit `extradata` sizes/hashes, packet list with many `F=0x0`.
- **Dependencies:** ASF/WMV demux, parser without decode.
- **Integration role:** Separates demux correctness from decoder behavior.
- **Risks/study notes:** Critical when DRM/unsupported decode paths are involved.

### `sources/multimedia/ffmpeg/tests/ref/fate/wmv8-x8intra`
- **Purpose:** WMV8 x8 intra feature decode regression baseline.
- **Important symbols/config:** `320x240`, dense frame checksum run at `tb=1/15`.
- **Dependencies:** WMV8 decoder intra-mode handling.
- **Integration role:** Catches bitstream-specific decoder regressions.
- **Risks/study notes:** Long sequence gives good temporal coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/wnv1`
- **Purpose:** WNV1 decoder frame checksum baseline.
- **Important symbols/config:** `160x120`, `tb=13333/200000`, many frames with unique checksums.
- **Dependencies:** WNV1 decoder.
- **Integration role:** Validates legacy codec support stability.
- **Risks/study notes:** Non-standard timebase worth monitoring for rounding changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/ws_snd`
- **Purpose:** Minimal checksum-only reference for `ws_snd` test.
- **Important symbols/config:** Single hash `023317c7...`.
- **Dependencies:** Test harness producing deterministic digest.
- **Integration role:** Lightweight pass/fail sentinel.
- **Risks/study notes:** Opaque without companion test recipe; traceability is limited.

### `sources/multimedia/ffmpeg/tests/ref/fate/wtv-demux`
- **Purpose:** WTV demux regression baseline with MPEG-2 video + MP2 audio interleaving.
- **Important symbols/config:** Two `extradata` blobs, `tb=1/10000000`, initial negative audio PTS, large interleaved packet table.
- **Dependencies:** WTV demuxer, PES/stream mapping, timestamp normalization.
- **Integration role:** High-value demux integrity test for broadcast-style content.
- **Risks/study notes:** Timestamp edge cases (negative/start offsets) are likely failure points.

### `sources/multimedia/ffmpeg/tests/ref/fate/xbm10`
- **Purpose:** XBM decode baseline (small image).
- **Important symbols/config:** `16x16`, one rawvideo checksum.
- **Dependencies:** XBM decoder/parser.
- **Integration role:** Tiny-format smoke test.
- **Risks/study notes:** Bit-order/row-padding issues typically surface here.

### `sources/multimedia/ffmpeg/tests/ref/fate/xbm11`
- **Purpose:** XBM decode baseline (larger image case).
- **Important symbols/config:** `200x190`, single checksum.
- **Dependencies:** XBM decoder.
- **Integration role:** Complements `xbm10` with nontrivial dimensions.
- **Risks/study notes:** Width not aligned to byte boundaries can be sensitive.

### `sources/multimedia/ffmpeg/tests/ref/fate/xface`
- **Purpose:** X-Face decoder baseline.
- **Important symbols/config:** `48x48`, one-frame checksum.
- **Dependencies:** X-Face codec/parser support.
- **Integration role:** Guards niche image codec functionality.
- **Risks/study notes:** Rarely used format; regressions may go unnoticed without this.

### `sources/multimedia/ffmpeg/tests/ref/fate/xmv-demux`
- **Purpose:** XMV demux baseline with WMV2 video and Xbox ADPCM audio.
- **Important symbols/config:** Video `codec_id=wmv2`, audio `adpcm_ima_xbox` stereo `44100`, complex interleave and variable audio block durations.
- **Dependencies:** XMV container demux, WMV2/Xbox ADPCM packet extraction.
- **Integration role:** Verifies platform-specific game media demux behavior.
- **Risks/study notes:** Interleaving/timestamp math is complex and regression-prone.

### `sources/multimedia/ffmpeg/tests/ref/fate/xtea`
- **Purpose:** Functional pass/fail note for XTEA crypto operation.
- **Important symbols/config:** Literal text `Test encryption/decryption success.`
- **Dependencies:** XTEA utility implementation.
- **Integration role:** Sanity check for symmetric crypto helper.
- **Risks/study notes:** No vectors/hashes shown here; limited diagnostic value.

### `sources/multimedia/ffmpeg/tests/ref/fate/xvid-custom-matrix`
- **Purpose:** Frame-level checksum baseline for Xvid decode with custom quant matrix.
- **Important symbols/config:** `#format: frame checksums`, `MD5`, `720x576`, `sar=16/11`, 20 frame hashes.
- **Dependencies:** MPEG-4 ASP/Xvid decode path, custom matrix handling.
- **Integration role:** Detects quality/IDCT/quantization regressions from matrix logic.
- **Risks/study notes:** Frame-level MD5 is strict; tiny numerical drift fails test.

### `sources/multimedia/ffmpeg/tests/ref/fate/xvid-idct`
- **Purpose:** Frame checksum baseline targeting IDCT behavior in Xvid decode.
- **Important symbols/config:** Same frame-checksum schema as custom-matrix test, distinct hash set.
- **Dependencies:** IDCT implementation and decoder pipeline.
- **Integration role:** Pinpoints regressions tied to transform math changes.
- **Risks/study notes:** Particularly sensitive to architecture/precision differences.

### `sources/multimedia/ffmpeg/tests/ref/fate/xwma-demux`
- **Purpose:** Minimal CRC reference for xWMA demux test.
- **Important symbols/config:** `CRC=0x2ac2159e`.
- **Dependencies:** xWMA demux and CRC-producing test harness.
- **Integration role:** Quick integrity check for packet extraction path.
- **Risks/study notes:** Low observability; failures require deeper repro tooling.

### `sources/multimedia/ffmpeg/tests/ref/fate/xxan-wc4`
- **Purpose:** Decode baseline for Xan/XXAN Wing Commander IV sample.
- **Important symbols/config:** `320x165`, `tb=1/15`, 21 frame checksums.
- **Dependencies:** XXAN decoder.
- **Integration role:** Protects legacy game video support.
- **Risks/study notes:** Odd height/aspect can expose stride/padding bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/yop`
- **Purpose:** YOP codec decode baseline.
- **Important symbols/config:** `580x174`, `sar=1/2`, 6 frame checksums.
- **Dependencies:** YOP decoder.
- **Integration role:** Covers uncommon codec and non-square pixel SAR handling.
- **Risks/study notes:** SAR interpretation should be checked in rendering paths.

### `sources/multimedia/ffmpeg/tests/ref/fate/zerocodec`
- **Purpose:** ZeroCodec decode regression baseline across many frames.
- **Important symbols/config:** `1280x720`, large frame size (`1843200`), continuous checksum sequence.
- **Dependencies:** ZeroCodec decoder.
- **Integration role:** Detects decode drift over temporal sequence.
- **Risks/study notes:** HD frame size makes memory/stride bugs visible.

### `sources/multimedia/ffmpeg/tests/ref/fate/zlib`
- **Purpose:** Zlib-coded video/frame decode smoke baseline.
- **Important symbols/config:** `352x240`, single checksum.
- **Dependencies:** zlib-backed codec path.
- **Integration role:** Minimal guard for compressed-frame decode route.
- **Risks/study notes:** Single-frame scope; complements but does not replace long-run tests.

### `sources/multimedia/ffmpeg/tests/ref/fate/zmbv-15bit`
- **Purpose:** ZMBV 15-bit decode checksum sequence.
- **Important symbols/config:** `320x200`, long run with repeated hashes then changing phases.
- **Dependencies:** ZMBV decoder and 15-bit pixel unpacking.
- **Integration role:** Ensures palette/block-update decode correctness.
- **Risks/study notes:** Repeated-frame stretches test skip/copy logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/zmbv-16bit`
- **Purpose:** ZMBV 16-bit decode baseline.
- **Important symbols/config:** Similar long sequence; includes span of `0x00000000` hashes indicating deterministic blank/zero-content frames.
- **Dependencies:** ZMBV 16-bit path.
- **Integration role:** Validates bit-depth-specific behavior and state transitions.
- **Risks/study notes:** Zero-hash segment is a strong sentinel for state-reset behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/zmbv-32bit`
- **Purpose:** ZMBV 32-bit decode baseline.
- **Important symbols/config:** Repeated hash plateaus, occasional zero hashes, then resumed patterned outputs.
- **Dependencies:** ZMBV 32-bit decode/output conversion.
- **Integration role:** Cross-checks highest bit-depth variant for consistency.
- **Risks/study notes:** Useful for spotting endian/channel-order regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/zmbv-8bit`
- **Purpose:** ZMBV 8-bit decode long-run baseline.
- **Important symbols/config:** Very long checksum sequence with long constant plateaus then many repeated pattern groups.
- **Dependencies:** ZMBV 8-bit palette decode and delta updates.
- **Integration role:** Stress test for temporal state handling in palettized mode.
- **Risks/study notes:** Plateaus indicate expected static periods; unexpected drift usually means motion/delta decode bugs.

