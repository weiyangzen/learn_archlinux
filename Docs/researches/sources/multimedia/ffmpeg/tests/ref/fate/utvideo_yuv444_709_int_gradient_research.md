# Research: sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv444_709_int_gradient

Source group: `group-023672-6eb54b690029`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/ts-opus-demux`
- **Purpose:** Reference output for MPEG-TS demuxing of Opus audio (`test-8-7.1.opus-small.ts`), validating packet-level timestamps/payload hashes and stream metadata.
- **Key symbols/config:** 1 audio stream, `codec_name=opus`, `sample_rate=48000`, `channels=8` (`7.1`), `time_base=1/90000`, `nb_read_packets=512`, per-packet `side_datum/mpegts_stream_id:id=189`, `extradata_hash=CRC32:6d6089a7`.
- **Dependencies/integration role:** Used by FATE demux regression flow (`ffprobe`-style packet dump comparison) to lock TS->Opus demux behavior and side-data propagation.
- **Risks/study notes:** Extremely brittle to intentional demux/parser changes (timestamps, CRCs, side data). Good coverage for long packet sequences; weak for malformed TS/error paths.

### `sources/multimedia/ffmpeg/tests/ref/fate/ts-small-demux`
- **Purpose:** Demux regression reference for a tiny H.264-in-TS sample (`h264small.ts`).
- **Key symbols/config:** Video-only stream, `codec_name=h264`, `82x144`, `time_base=1/90000`, `start_time=1.4`, `duration=4.933333`, `nb_read_packets=74`, stream-id side data `id=224`.
- **Dependencies/integration role:** Verifies TS demux timing, packetization, and H.264 stream metadata extraction in a very small fixture.
- **Risks/study notes:** Start-offset and tiny packet sizes make it sensitive to timestamp handling changes; limited codec-depth coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/ts-timed-id3-demux`
- **Purpose:** Reference for timed ID3 data demuxing in MPEG-TS (`id3.ts`).
- **Key symbols/config:** `codec_name=timed_id3`, two data packets, PTS at `1.400000` and `6.415000`, stream-id side data `id=189`, low `probe_score=2`.
- **Dependencies/integration role:** Ensures timed metadata streams are exposed as `data` packets with correct timestamps.
- **Risks/study notes:** Small sample (2 packets) catches basic parsing regressions but not dense metadata streams or mixed A/V programs.

### `sources/multimedia/ffmpeg/tests/ref/fate/tscc-15bit`
- **Purpose:** FrameCRC reference for TSCC decode path with 15-bit video plus PCM audio.
- **Key symbols/config:** Stream 0 video `rawvideo` `548x400` at `tb 1/15`; stream 1 audio `pcm_s16le`, `11025 Hz`, mono (`tb 1/11025`); interleaved frame/audio checksum rows.
- **Dependencies/integration role:** Validates decoder output bytes and A/V timestamp alignment for mixed-stream TSCC content.
- **Risks/study notes:** Non-contiguous video PTS are expected by fixture; accidental “smoothing” of timing logic may break reference.

### `sources/multimedia/ffmpeg/tests/ref/fate/tscc-32bit`
- **Purpose:** FrameCRC reference for 32-bit TSCC decode.
- **Key symbols/config:** Single video stream, `rawvideo`, `1024x768`, `tb 1/15`, large frame size `2359296`.
- **Dependencies/integration role:** Locks decode output for higher bit-depth/pixel-width TSCC sample.
- **Risks/study notes:** Sparse frame list; good for deterministic decode bytes, weaker for long-run timing/seek behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/tscc2-avi`
- **Purpose:** FrameCRC regression for TSCC2 in AVI container.
- **Key symbols/config:** `rawvideo`, `320x240`, `tb 1/24`, selective frame indices (not every integer).
- **Dependencies/integration role:** Exercises TSCC2 decoder with AVI demux path.
- **Risks/study notes:** Missing frame numbers are part of expected decode/timing behavior; easy to misinterpret as dropped frames bug.

### `sources/multimedia/ffmpeg/tests/ref/fate/tscc2-mov`
- **Purpose:** FrameCRC regression for TSCC2 in MOV container.
- **Key symbols/config:** `rawvideo`, `892x441`, `tb 1/5`; final packet has long duration (`11` ticks).
- **Dependencies/integration role:** Covers container-specific TSCC2 parsing/timing via MOV demuxer.
- **Risks/study notes:** Very short sequence (5 frames) mainly checks correctness at boundaries, not stability under long playback.

### `sources/multimedia/ffmpeg/tests/ref/fate/txd-16bpp`
- **Purpose:** TXD decode reference for 16bpp texture sample.
- **Key symbols/config:** `64x64`, `tb 1/5`, 11 frames, constant raw frame size `16384`.
- **Dependencies/integration role:** Validates TXD decoder pixel unpacking for 16bpp assets.
- **Risks/study notes:** Regressions in palette/bitfield interpretation will appear as hash mismatch immediately.

### `sources/multimedia/ffmpeg/tests/ref/fate/txd-odd`
- **Purpose:** TXD decode edge-case with odd dimensions.
- **Key symbols/config:** Single frame, `387x249`, `tb 1/5`, raw size `385452`.
- **Dependencies/integration role:** Ensures stride/alignment logic handles non-even width/height.
- **Risks/study notes:** One-frame fixture; catches dimension math bugs but not temporal behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/txd-pal8`
- **Purpose:** TXD paletted decode regression (`pal8` path).
- **Key symbols/config:** Single frame `512x512`, raw size `786432`, `tb 1/5`.
- **Dependencies/integration role:** Verifies indexed-color expansion and palette handling.
- **Risks/study notes:** Minimal coverage; strong signal for palette conversion correctness only.

### `sources/multimedia/ffmpeg/tests/ref/fate/ulti`
- **Purpose:** Ultimotion (`ulti`) decoder framecrc reference.
- **Key symbols/config:** `320x240`, `tb 1/12`, long sequence (0..61), constant raw size `86400`.
- **Dependencies/integration role:** Guards legacy codec decode output stability across many frames.
- **Risks/study notes:** Good temporal coverage; sensitive to any intended pixel-level decoder cleanup.

### `sources/multimedia/ffmpeg/tests/ref/fate/unknown_layout-ac3`
- **Purpose:** Golden digest for unknown-channel-layout AC3 behavior.
- **Key symbols/config:** Single MD5-like line: `ff7e25844b3cb6abb571ef7e226cbafa`.
- **Dependencies/integration role:** Binary pass/fail sentinel in FATE where full frame dump is unnecessary.
- **Risks/study notes:** Opaque without generator command; if it changes, root-cause requires tracing the paired FATE rule.

### `sources/multimedia/ffmpeg/tests/ref/fate/unknown_layout-pcm`
- **Purpose:** Golden digest for unknown-channel-layout PCM behavior.
- **Key symbols/config:** Single digest `4dada0795adf50f7a0e60861658f86ea`.
- **Dependencies/integration role:** Quick regression check for channel-layout fallback logic.
- **Risks/study notes:** Same opacity as AC3 variant; useful as guardrail, poor for debugging detail.

### `sources/multimedia/ffmpeg/tests/ref/fate/url`
- **Purpose:** Expected textual output for URL utility functions (`ff_url_decompose`, `ff_make_absolute_url`, `av_url_split`).
- **Key symbols/config:** Extensive matrix of HTTP/file/IPv6/DOS/UNC paths, query/fragment behavior, relative resolution cases (RFC-style vectors included).
- **Dependencies/integration role:** Locks parser/normalizer semantics in libavformat URL helpers.
- **Risks/study notes:** High-value for cross-platform edge cases; can fail on intentional normalization policy changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_rgb_int_gradient`
- **Purpose:** UTVIDEO RGB “int gradient” decode checksum reference.
- **Key symbols/config:** 1 frame, `64x48`, `tb 1/25`, raw size `9216`.
- **Dependencies/integration role:** Decoder regression anchor for this RGB variant fixture.
- **Risks/study notes:** Single-frame snapshot; good for deterministic pixel output, weak temporal coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_rgb_int_median`
- **Purpose:** UTVIDEO RGB “int median” decode checksum reference.
- **Key symbols/config:** Same structural config as previous (`64x48`, `tb 1/25`, one frame).
- **Dependencies/integration role:** Confirms median-mode fixture decodes to expected bytes.
- **Risks/study notes:** Name implies predictor variant; exact encoder settings are not derivable from this file alone.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_rgb_left`
- **Purpose:** Multi-frame UTVIDEO RGB decode reference (`left` variant).
- **Key symbols/config:** `640x480`, `tb 1001/30000`, 4 frames, raw size `921600` each.
- **Dependencies/integration role:** Covers RGB decode over a short sequence with NTSC-style time base.
- **Risks/study notes:** Short run; catches per-frame mismatch but limited long-GOP/seek dynamics.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_rgb_median`
- **Purpose:** Multi-frame UTVIDEO RGB decode reference (`median` variant).
- **Key symbols/config:** `640x480`, `tb 1001/30000`, 5 frames, raw size `921600`.
- **Dependencies/integration role:** Companion to `left` fixture for predictor-path differentiation.
- **Risks/study notes:** Near-identical structure helps isolate predictor-mode regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_rgba_gradient`
- **Purpose:** UTVIDEO RGBA gradient decode checksum.
- **Key symbols/config:** One frame `37x37`, `tb 1/25`, raw size `5476`.
- **Dependencies/integration role:** Checks alpha-channel decode path on non-standard geometry.
- **Risks/study notes:** Strong for odd-size RGBA unpacking, weak for motion behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_rgba_left`
- **Purpose:** UTVIDEO RGBA multi-frame decode (`left` variant).
- **Key symbols/config:** `640x480`, `tb 1001/30000`, 5 frames, raw size `1228800`.
- **Dependencies/integration role:** Verifies RGBA decoder output with alpha preserved.
- **Risks/study notes:** Short sequence; alpha-plane bugs are likely detectable via hash drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_rgba_median`
- **Purpose:** UTVIDEO RGBA multi-frame decode (`median` variant).
- **Key symbols/config:** Same shape/count as `rgba_left`.
- **Dependencies/integration role:** Predictor-mode pair used to catch path-specific decode regressions.
- **Risks/study notes:** If both pass/fail together, bug is likely shared RGBA core rather than predictor branch.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_rgba_single_symbol`
- **Purpose:** UTVIDEO RGBA decode reference for a highly uniform/synthetic sample.
- **Key symbols/config:** One frame `1024x768`, `tb 1/24`, raw size `3145728`.
- **Dependencies/integration role:** Stress-check for entropy/predictor edge behavior on low-complexity content.
- **Risks/study notes:** Single-symbol content may hide artifacts only visible on textured imagery.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv420_gradient`
- **Purpose:** UTVIDEO YUV420 gradient decode checksum.
- **Key symbols/config:** One frame `64x48`, `tb 1/25`, raw size `4608`.
- **Dependencies/integration role:** Baseline YUV420 decode correctness for gradient pattern.
- **Risks/study notes:** Minimal temporal coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv420_int_gradient`
- **Purpose:** UTVIDEO YUV420 “int gradient” decode checksum.
- **Key symbols/config:** One frame `64x48`, raw size `4608`, distinct CRC from non-int variant.
- **Dependencies/integration role:** Variant-specific decode path guard.
- **Risks/study notes:** Exact “int” semantics are external to this file; treat as separate fixture identity.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv420_int_median`
- **Purpose:** UTVIDEO YUV420 “int median” decode checksum.
- **Key symbols/config:** One frame `64x48`, same raw size and checksum as `int_gradient` in this snapshot.
- **Dependencies/integration role:** Ensures this named fixture remains stable even if visually similar.
- **Risks/study notes:** Identical hashes across fixtures can reduce diagnostic granularity.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv420_left`
- **Purpose:** Multi-frame YUV420 decode reference (`left`).
- **Key symbols/config:** `640x480`, `tb 1001/30000`, 7 frames, raw size `460800`.
- **Dependencies/integration role:** Regression guard for mainstream YUV420 decode path.
- **Risks/study notes:** Good for short temporal consistency; limited stress on long streams.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv420_median`
- **Purpose:** Multi-frame YUV420 decode reference (`median`).
- **Key symbols/config:** `640x480`, `tb 1001/30000`, 4 frames.
- **Dependencies/integration role:** Companion fixture for predictor-mode differentiation in YUV420.
- **Risks/study notes:** Fewer frames than `left`; uneven depth across modes.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv422_gradient`
- **Purpose:** UTVIDEO YUV422 gradient decode checksum.
- **Key symbols/config:** One frame `64x48`, raw size `6144`, `tb 1/25`.
- **Dependencies/integration role:** Locks 4:2:2 chroma decode output.
- **Risks/study notes:** Single-frame only.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv422_int_gradient`
- **Purpose:** UTVIDEO YUV422 “int gradient” checksum.
- **Key symbols/config:** One frame `64x48`, same raw size/checksum as non-int snapshot.
- **Dependencies/integration role:** Variant fixture stability check.
- **Risks/study notes:** Same checksum can mask whether distinct paths are truly exercised.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv422_int_median`
- **Purpose:** UTVIDEO YUV422 “int median” checksum.
- **Key symbols/config:** One frame `64x48`, same CRC as sibling int/gradient fixtures here.
- **Dependencies/integration role:** Maintains regression identity for this named case.
- **Risks/study notes:** Diagnostic value depends on upstream test rule invoking distinct source bitstreams.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv422_left`
- **Purpose:** Multi-frame YUV422 decode reference (`left`).
- **Key symbols/config:** `640x480`, `tb 1001/30000`, 4 frames, raw size `614400`.
- **Dependencies/integration role:** Covers common 4:2:2 decode path.
- **Risks/study notes:** Short sequence; good pixel-level signal, limited timing stress.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv422_median`
- **Purpose:** Multi-frame YUV422 decode reference (`median`).
- **Key symbols/config:** Same dimensions/time-base/frame-count as `yuv422_left`; identical listed hashes in this snapshot.
- **Dependencies/integration role:** Mode-pair consistency check.
- **Risks/study notes:** Identical outputs reduce ability to distinguish mode-specific regressions from fixture alone.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv444_709_gradient`
- **Purpose:** UTVIDEO YUV444 BT.709 gradient decode checksum.
- **Key symbols/config:** One frame `38x38`, `tb 1/25`, raw size `4332`.
- **Dependencies/integration role:** Verifies 4:4:4 + 709 color interpretation path.
- **Risks/study notes:** Tiny/one-frame sample; color-matrix regressions may still be caught.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv444_709_int_gradient`
- **Purpose:** UTVIDEO YUV444 709 “int gradient” checksum.
- **Key symbols/config:** One frame `64x48`, raw size `9216`.
- **Dependencies/integration role:** Variant-specific 4:4:4/709 regression anchor.
- **Risks/study notes:** Exact internal-mode meaning is external; treat fixture name as contract.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv444_709_int_median`
- **Purpose:** UTVIDEO YUV444 709 “int median” checksum.
- **Key symbols/config:** One frame `64x48`, same checksum as int-gradient snapshot.
- **Dependencies/integration role:** Stability check for this fixture identity.
- **Risks/study notes:** Same hash limits mode differentiation.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideo_yuv444_709_median`
- **Purpose:** UTVIDEO YUV444 709 median checksum.
- **Key symbols/config:** One frame `64x48`, matching checksum to some related fixtures.
- **Dependencies/integration role:** Confirms decoder output for named test vector.
- **Risks/study notes:** Single frame; rely on broader suite for temporal behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_rgb_left`
- **Purpose:** Encoder regression reference for UTVIDEO RGB with `left` predictor setting.
- **Key symbols/config:** Frame-checksum format v2, `hash=MD5`, `codec_id=utvideo`, `352x288`, `tb 1/25`, `extradata` MD5 `c9a174...`, 50 encoded packets with size/hash per frame.
- **Dependencies/integration role:** Validates deterministic encoder output characteristics (packet size trends + payload digest).
- **Risks/study notes:** Sensitive to any encoder optimization/entropy changes; deterministic assumptions may vary with intentional algorithm updates.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_rgb_median`
- **Purpose:** UTVIDEO RGB encoder regression for `median` mode.
- **Key symbols/config:** Same stream config and extradata hash as RGB-left; systematically smaller packet sizes than `none`, mode-specific per-frame MD5s.
- **Dependencies/integration role:** Compares predictor mode effects on compressed output determinism.
- **Risks/study notes:** Mode-specific size deltas are useful sanity signals when tuning encoder.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_rgb_none`
- **Purpose:** UTVIDEO RGB encoder baseline with `none` predictor.
- **Key symbols/config:** Same geometry/timebase; much larger packet sizes (~303k) and unique MD5s.
- **Dependencies/integration role:** Baseline against predictive modes for compression/regression checks.
- **Risks/study notes:** Good canary for accidental predictor enablement/disablement.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_rgba_left`
- **Purpose:** Encoder regression for UTVIDEO RGBA with `left` mode.
- **Key symbols/config:** `extradata` MD5 `9881f4...`, `352x288`, 50 frames, per-frame size/hash table.
- **Dependencies/integration role:** Ensures RGBA alpha-inclusive encode output remains stable.
- **Risks/study notes:** Alpha-path bugs often show as broad hash divergence across many frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_rgba_median`
- **Purpose:** Encoder regression for UTVIDEO RGBA with `median` mode.
- **Key symbols/config:** Same stream/extradata as RGBA-left; mode-dependent packet sizes/hashes.
- **Dependencies/integration role:** Predictor-mode cross-check in RGBA pipeline.
- **Risks/study notes:** Compare against `rgba_left` to localize predictor-specific changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_rgba_none`
- **Purpose:** Encoder regression for UTVIDEO RGBA with no prediction.
- **Key symbols/config:** Same stream metadata; largest packet sizes (~304k) among RGBA modes.
- **Dependencies/integration role:** Non-predictive anchor for RGBA compression behavior.
- **Risks/study notes:** Useful baseline when investigating compression-ratio regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_yuv420_left`
- **Purpose:** Encoder regression for UTVIDEO YUV420 `left`.
- **Key symbols/config:** `extradata` MD5 `32fe9f...`, `352x288`, 50 frames, sizes mostly ~55–61k.
- **Dependencies/integration role:** Locks YUV420 predictive encode behavior and deterministic hashes.
- **Risks/study notes:** Packet-size drift is a quick proxy for unexpected predictor/entropy shifts.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_yuv420_median`
- **Purpose:** Encoder regression for UTVIDEO YUV420 `median`.
- **Key symbols/config:** Same extradata/geometry; packet sizes generally a bit higher than `left` fixture here.
- **Dependencies/integration role:** Mode comparison within same pixel format.
- **Risks/study notes:** Helps detect if mode selection wiring is swapped or ignored.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_yuv420_none`
- **Purpose:** Encoder regression for UTVIDEO YUV420 `none`.
- **Key symbols/config:** Same metadata; substantially larger packets (~144k), distinct per-frame MD5s.
- **Dependencies/integration role:** Baseline non-predictive YUV420 output.
- **Risks/study notes:** Strong guard against accidental prediction defaults.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_yuv422_left`
- **Purpose:** Encoder regression for UTVIDEO YUV422 `left`.
- **Key symbols/config:** `extradata` MD5 `7d613a...`, `352x288`, 50 frames, packet sizes ~86–93k.
- **Dependencies/integration role:** Verifies YUV422 predictive encoding stability.
- **Risks/study notes:** Good mid-band reference between 420 and 444 size behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_yuv422_median`
- **Purpose:** Encoder regression for UTVIDEO YUV422 `median`.
- **Key symbols/config:** Same stream/extradata, mode-specific size/hash profile.
- **Dependencies/integration role:** Predictor-mode differential check in YUV422 path.
- **Risks/study notes:** Useful for regression triage by comparing against `left`/`none`.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_yuv422_none`
- **Purpose:** Encoder regression for UTVIDEO YUV422 no-prediction mode.
- **Key symbols/config:** Same metadata, largest sizes (~191k), unique MD5 per frame.
- **Dependencies/integration role:** Non-predictive baseline for YUV422 encoding.
- **Risks/study notes:** High sensitivity to any bitstream-format change.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_yuv444_left`
- **Purpose:** Encoder regression for UTVIDEO YUV444 `left`.
- **Key symbols/config:** `extradata` MD5 `e46c71...`, `352x288`, 50 frames, sizes ~138–145k.
- **Dependencies/integration role:** Covers 4:4:4 predictive encode path.
- **Risks/study notes:** High data volume gives strong hash-based confidence.

### `sources/multimedia/ffmpeg/tests/ref/fate/utvideoenc_yuv444_median`
- **Purpose:** Encoder regression for UTVIDEO YUV444 `median`.
- **Key symbols/config:** Same stream/extradata, packet sizes generally lower than `left`.
- **Dependencies/integration role:** Mode-pair validation for YUV444 encoder behavior.
- **Risks/study notes:** If only this file fails, investigate median predictor implementation before container/mux layers.

