# Research: sources/multimedia/ffmpeg/tests/ref/fate/spdif-dca-master-core-remux

Source group: `group-023670-8c5712f9e030`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/shortest`
- **Purpose:** Golden `framecrc`-style reference for `-shortest` behavior with mixed video/audio streams.
- **Important config/symbols:** Video `mpeg4` at `1/25` TB (352x288), audio `ac3` at `1/44100` TB; interleaved packet lines include CRCs and side annotations (`Quality stats`, `F=0x0`).
- **Dependencies/integration:** Used by FATE harness to detect muxing/termination regressions in shortest-stop logic and timestamp ordering.
- **Risks:** Sensitive to packet ordering, encoder metadata changes, and timestamp rounding.
- **Study notes:** Verify final packet cutoff and that both streams stop consistently with expected shortest-stream semantics.

### `sources/multimedia/ffmpeg/tests/ref/fate/shortest-sub`
- **Purpose:** Reference for shortest behavior with subtitle + video in Matroska.
- **Important config/symbols:** MD5+size for output file; stream 0 `rawvideo` (`1x1`, TB `1/1000`), stream 1 `dvd_subtitle`; sparse subtitle packets (stream index `1`) among dense video ticks.
- **Dependencies/integration:** Validates subtitle timing/mux interaction and output determinism.
- **Risks:** Subtitle packet sparsity and zero-duration packets can regress easily with mux timestamp policy changes.
- **Study notes:** Track the first/last subtitle PTS and confirm no truncation beyond shortest target.

### `sources/multimedia/ffmpeg/tests/ref/fate/side_data_array`
- **Purpose:** Functional text oracle for side-data deduplication behavior.
- **Important config/symbols:** “Initial addition results with duplicates” vs “Final state after a single 'no-duplicates' addition”; includes H.26[45] unregistered SEI entries and spherical/content-light metadata.
- **Dependencies/integration:** Exercises side-data array APIs, especially duplicate handling policy.
- **Risks:** Enum/name changes or dedup key logic changes will alter expected lines.
- **Study notes:** Confirm dedup keeps one entry per type except intended replacement (`SEI message: 1337`).

### `sources/multimedia/ffmpeg/tests/ref/fate/sierra-vmd-audio`
- **Purpose:** Audio decode reference for Sierra VMD.
- **Important config/symbols:** Mono `pcm_s16le`, `22050 Hz`, TB `1/22050`; many fixed-size blocks then trailing all-zero CRC blocks.
- **Dependencies/integration:** Covers VMD demux + audio decode path and padding/end-of-stream handling.
- **Risks:** Decoder tail handling/silence fill changes can shift final CRC sequence.
- **Study notes:** Pay special attention to transition from non-zero to zero CRC packets near end.

### `sources/multimedia/ffmpeg/tests/ref/fate/sierra-vmd-video`
- **Purpose:** Video decode reference for Sierra VMD video stream.
- **Important config/symbols:** `rawvideo` 320x240, TB `1/10`; discontinuous frame numbers (missing ranges) are expected from source indexing.
- **Dependencies/integration:** Validates VMD frame extraction and timing mapping.
- **Risks:** Frame-drop/reorder logic changes can alter packet index continuity.
- **Study notes:** Confirm expected gaps are preserved and not “fixed” by accidental interpolation.

### `sources/multimedia/ffmpeg/tests/ref/fate/siff-demux`
- **Purpose:** Demux baseline for SIFF with both video and audio.
- **Important config/symbols:** Video codec id `vb` TB `1/12`; mono `pcm_u8` audio TB `1/22050`; regular audio packets every 22050 samples.
- **Dependencies/integration:** Exercises SIFF demux interleaving and stream metadata extraction.
- **Risks:** Interleave/timestamp policy changes can reorder packet lines.
- **Study notes:** Validate cadence: many video packets between periodic 1-second audio chunks.

### `sources/multimedia/ffmpeg/tests/ref/fate/smacker-audio`
- **Purpose:** Smacker audio decode reference.
- **Important config/symbols:** `pcm_s16le` mono at 22050 Hz; mostly 1564/1568-sample durations; trailing packets become zero CRC.
- **Dependencies/integration:** Tests Smacker demux + decode and end padding behavior.
- **Risks:** Block-size interpretation or tail truncation changes alter CRC cadence.
- **Study notes:** Check alternation pattern (1564/1568) and final partial block.

### `sources/multimedia/ffmpeg/tests/ref/fate/smacker-video`
- **Purpose:** Smacker video decode reference.
- **Important config/symbols:** `rawvideo` 320x200, TB `71/1000`; later long run of identical CRC `0xd5bc0e7e` indicates repeated/static frames.
- **Dependencies/integration:** Ensures decode correctness and frame repeat semantics.
- **Risks:** Palette/update handling changes can collapse or alter repeated-frame output.
- **Study notes:** Repeated CRC segment is a strong sentinel for deterministic static-frame decode.

### `sources/multimedia/ffmpeg/tests/ref/fate/smc`
- **Purpose:** QuickTime SMC video decode baseline.
- **Important config/symbols:** `rawvideo` 320x240, TB `1/10`, 120 frame entries.
- **Dependencies/integration:** Covers SMC decoder block unpacking and frame timing.
- **Risks:** Bitstream parsing edge-case fixes often shift many frame CRCs.
- **Study notes:** If one early CRC differs, expect cascade; isolate first mismatch frame.

### `sources/multimedia/ffmpeg/tests/ref/fate/smjpeg-demux`
- **Purpose:** SMJPEG demux reference with MJPEG video + ADPCM audio.
- **Important config/symbols:** Both streams TB `1/1000`; video frames roughly every 111 ms, audio frames every 23 ms (`adpcm_ima_smjpeg`).
- **Dependencies/integration:** Validates container interleaving and timestamp scaling.
- **Risks:** Rounding policy changes in millisecond TB can create drift in expected lines.
- **Study notes:** Check stable 111/23 cadence and monotonic mixed-stream ordering.

### `sources/multimedia/ffmpeg/tests/ref/fate/smvjpeg`
- **Purpose:** SMV JPEG-like video decode reference.
- **Important config/symbols:** `rawvideo` 128x160, TB `1/1`, 12 frames.
- **Dependencies/integration:** Tests demux/decode path and frame count extraction for SMVJPEG.
- **Risks:** Very small sample count makes any off-by-one immediately visible.
- **Study notes:** Good quick sanity test for format probing and basic decode.

### `sources/multimedia/ffmpeg/tests/ref/fate/source`
- **Purpose:** Static-analysis/reference output for source hygiene checks.
- **Important config/symbols:** Lists files missing standard license headers, headers without standard include guards, and clip-usage opportunities (empty here).
- **Dependencies/integration:** Driven by source-scanning tooling in FATE; not media decode.
- **Risks:** Legitimate file additions/renames can fail this test if list not updated.
- **Study notes:** Treat as policy baseline; update intentionally with review rationale.

### `sources/multimedia/ffmpeg/tests/ref/fate/sp5x`
- **Purpose:** SP5X demux/decode interleaving reference.
- **Important config/symbols:** Video TB `513/5000` (`rawvideo` 320x240), audio `pcm_s16le` at 8kHz TB `1/8000`; final short audio packet (`22` samples).
- **Dependencies/integration:** Validates unusual TB conversion and mixed stream packetization.
- **Risks:** Non-integer frame-rate conversions are rounding-sensitive.
- **Study notes:** Final short audio duration is key for EOF handling correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-aac-remux`
- **Purpose:** SPDIF remux output reference for AAC payload.
- **Important config/symbols:** Output MD5+size; stream shown as `codec_id aac`, TB `1/90000`, 2089-sample durations.
- **Dependencies/integration:** Verifies SPDIF encapsulation + demux recoverability.
- **Risks:** Header packing or sample-count mapping changes alter whole trace.
- **Study notes:** First-line metadata + consistent 2089-step PTS are primary sentinels.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-ac3-remux`
- **Purpose:** SPDIF AC3 remux baseline.
- **Important config/symbols:** MD5+size; `ac3`, `48000 Hz`, `5.1(side)`, TB `1/90000`; mostly `2880` duration with shorter final packet.
- **Dependencies/integration:** Ensures AC3-in-SPDIF packetization and terminal block handling.
- **Risks:** Final short packet duration is fragile across remux logic changes.
- **Study notes:** Compare final packet (`duration 2880` vs reduced last chunk) when debugging regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-dca-core-bswap`
- **Purpose:** Hash-only regression sentinel for DCA core byte-swap path.
- **Important config/symbols:** Single checksum string.
- **Dependencies/integration:** Used when detailed per-packet dump is unnecessary; validates full-output equivalence.
- **Risks:** Opaque failure signal (no packet-level localization).
- **Study notes:** On mismatch, rerun with verbose/framecrc generation to localize.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-dca-core-remux`
- **Purpose:** SPDIF DCA core remux baseline.
- **Important config/symbols:** MD5+size; `dts` stream, 48kHz, 5.1(side), TB `1/90000`; fixed 960-sample steps.
- **Dependencies/integration:** Verifies basic DTS-core encapsulation and extraction.
- **Risks:** DTS core/header parsing adjustments can shift all CRCs.
- **Study notes:** Short trace is good for quickly validating pipeline integrity.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-dca-master`
- **Purpose:** Hash-only reference for DTS-HD Master related SPDIF case.
- **Important config/symbols:** Single MD5-like token.
- **Dependencies/integration:** Coarse-grained regression gate for master-profile handling path.
- **Risks:** No structural diagnostics from this file alone.
- **Study notes:** Pair with `*-core` and `*-core-remux` tests for root-cause isolation.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-dca-master-core`
- **Purpose:** Hash-only sentinel for DTS-HD Master core extraction behavior.
- **Important config/symbols:** Single checksum token.
- **Dependencies/integration:** Confirms deterministic core extraction from master stream.
- **Risks:** Same observability limitation as other hash-only refs.
- **Study notes:** Use this to separate “core extraction” failures from remux formatting failures.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-dca-master-core-remux`
- **Purpose:** Detailed remux reference for DTS master-core in SPDIF.
- **Important config/symbols:** Very large MD5+size output; `dts` at 48kHz, TB `1/90000`, long sequence of 960-duration packets with CRCs.
- **Dependencies/integration:** Stress test for long-run determinism and timestamp stability.
- **Risks:** High sensitivity to tiny parser/bitstream or mux timestamp changes.
- **Study notes:** First mismatch frame index is critical; avoid comparing only final hash.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-eac3`
- **Purpose:** Hash-only baseline for E-AC3 SPDIF handling.
- **Important config/symbols:** Single checksum.
- **Dependencies/integration:** Quick regression gate before detailed remux checks.
- **Risks:** Limited debug information.
- **Study notes:** Use alongside `spdif-eac3-remux` for diagnostic depth.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-eac3-remux`
- **Purpose:** Detailed E-AC3 SPDIF remux reference.
- **Important config/symbols:** MD5+large file size; `eac3` stereo 48kHz TB `1/90000`; regular 2880-duration packets with per-packet CRC.
- **Dependencies/integration:** Verifies long stream encapsulation, sync stability, and packet integrity.
- **Risks:** Long-run traces amplify tiny drift/rounding changes.
- **Study notes:** Check consistency of duration=2880 and packet-size stability across the run.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-mlp`
- **Purpose:** Hash-only reference for MLP-over-SPDIF path.
- **Important config/symbols:** Single checksum.
- **Dependencies/integration:** Regression sentinel for MLP handling.
- **Risks:** No packet-level insight.
- **Study notes:** If failing, regenerate detailed dump around MLP frame boundaries.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-mp2-remux`
- **Purpose:** SPDIF remux baseline for MPEG audio payload (reported as `mp3` codec id in probe output).
- **Important config/symbols:** 48kHz stereo, TB `1/90000`, fixed 2160-duration packets.
- **Dependencies/integration:** Validates non-AC3/DTS SPDIF payload mapping and timestamp conversion.
- **Risks:** Codec-id reporting quirks can confuse expectations.
- **Study notes:** Confirm intended probe result (`mp3`) is historical/expected for this sample.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-mp3-remux`
- **Purpose:** SPDIF MP3 remux reference.
- **Important config/symbols:** 44.1kHz mono, TB `1/90000`, packet duration `2351`.
- **Dependencies/integration:** Tests fractional timebase mapping from 44.1k to 90k clock.
- **Risks:** Rounding/accumulation bugs show up quickly in PTS progression.
- **Study notes:** 2351-step cadence is the main invariant.

### `sources/multimedia/ffmpeg/tests/ref/fate/spdif-truehd`
- **Purpose:** Hash-only regression baseline for TrueHD SPDIF-related path.
- **Important config/symbols:** Single checksum.
- **Dependencies/integration:** Coarse validation of TrueHD handling.
- **Risks:** Opaque on failure.
- **Study notes:** Pair with MLP/TrueHD detailed traces when investigating.

### `sources/multimedia/ffmpeg/tests/ref/fate/speedhq-422`
- **Purpose:** Single-frame decode reference for SpeedHQ 4:2:2.
- **Important config/symbols:** `rawvideo` 112x64, TB `1/25`, one frame CRC.
- **Dependencies/integration:** Minimal correctness check for codec decode path.
- **Risks:** Single-sample test may miss temporal issues.
- **Study notes:** Best used with complementary multi-frame cases.

### `sources/multimedia/ffmpeg/tests/ref/fate/speedhq-422-singlefield`
- **Purpose:** Single-field variant reference for SpeedHQ 4:2:2.
- **Important config/symbols:** `rawvideo` 112x32, one frame; validates field handling.
- **Dependencies/integration:** Ensures single-field decode dimensions/packing are correct.
- **Risks:** Dimension regressions may pass full-frame tests but fail here.
- **Study notes:** Compare with `speedhq-422` to isolate field-vs-frame logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/spherical`
- **Purpose:** API behavior oracle for spherical video metadata helpers.
- **Important config/symbols:** Tests alloc, enum↔name mapping, round-trips, `av_spherical_tile_bounds()` outputs.
- **Dependencies/integration:** Covers libavutil spherical metadata API semantics.
- **Risks:** Enum extension/reordering breaks expected textual mapping.
- **Study notes:** “out of range: unknown” lines are deliberate compatibility checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/srtp`
- **Purpose:** SRTP encrypt/decrypt functional reference.
- **Important config/symbols:** Hex packet examples and repeated “Decrypted content matches input”.
- **Dependencies/integration:** Exercises RTP crypto/auth pipeline correctness.
- **Risks:** Crypto backend differences or nonce handling bugs can be subtle.
- **Study notes:** Multiple success lines imply repeated packet scenarios, not redundancy.

### `sources/multimedia/ffmpeg/tests/ref/fate/stereo3d`
- **Purpose:** API oracle for stereo3D metadata enums and helpers.
- **Important config/symbols:** alloc/create-side-data tests; type/view/primary-eye name mappings and round-trips.
- **Dependencies/integration:** Validates libavutil stereo3d metadata contract.
- **Risks:** Enum/name changes can break ABI expectations for downstream tools.
- **Study notes:** Negative-path checks (`nonexistent -> -1`, `out of range -> unknown`) are key.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-aqtitle`
- **Purpose:** Subtitle conversion/reference output (ASS script) for AQTitle input.
- **Important config/symbols:** ASS header/style defaults; many dialogue lines incl. multiline `\N`, long placeholder span `[ ... ]`.
- **Dependencies/integration:** Tests subtitle parser + ASS mux formatting.
- **Risks:** Charset handling and linebreak normalization can change text output.
- **Study notes:** Preserve timing precision and exact escaped formatting.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-ass-to-ass-transcode`
- **Purpose:** ASS→ASS transcode preservation reference.
- **Important config/symbols:** Rich ASS metadata, many styles, effects tags, and `Aegisub Extradata` blocks with escaped JSON-like payloads.
- **Dependencies/integration:** Ensures high-fidelity pass-through of advanced ASS constructs.
- **Risks:** Tag normalization or metadata stripping can silently lose authoring info.
- **Study notes:** Extradata and complex override tags are highest-value regression targets.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-cc`
- **Purpose:** Closed-caption decode to ASS (non-realtime) baseline.
- **Important config/symbols:** Monospace style, positioned text via `{\an7}{\pos(...)}`, short finite dialogue durations.
- **Dependencies/integration:** Tests CC608/708 rendering pipeline in batch mode.
- **Risks:** Positioning and italics markup can regress independently of text content.
- **Study notes:** Compare with `sub-cc-realtime` for incremental display behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-cc-realtime`
- **Purpose:** Realtime CC rendering reference showing progressive text accumulation.
- **Important config/symbols:** Multiple dialogue updates with near-open-ended end time `9:59:59.99`; partial text growth per event.
- **Dependencies/integration:** Validates realtime caption state updates instead of finalized lines.
- **Risks:** Buffer update timing changes can alter intermediate lines.
- **Study notes:** Expected to look “fragmented”; that is the behavior under test.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-cc-scte20`
- **Purpose:** SCTE-20 caption decode to ASS reference.
- **Important config/symbols:** Positioned multiline captions and rolling text updates.
- **Dependencies/integration:** Exercises SCTE-20 parser and renderer mapping to ASS.
- **Risks:** Row/column mapping changes alter `\pos` and line wrapping.
- **Study notes:** Check overlap timing between successive lines.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-charenc`
- **Purpose:** Subtitle character-encoding conversion reference (non-Latin sample).
- **Important config/symbols:** Cyrillic text preserved in ASS output.
- **Dependencies/integration:** Validates charset decoding and Unicode path through subtitle conversion.
- **Risks:** Locale-dependent decoding or iconv changes can corrupt glyphs.
- **Study notes:** Exact Unicode content is the primary assertion, beyond timing.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-dvb`
- **Purpose:** DVB subtitle packet timing/CRC baseline.
- **Important config/symbols:** Subtitle stream TB `1/1000000`; alternating “full” and tiny (`size 14`) packets indicate page state updates.
- **Dependencies/integration:** Tests DVB subtitle demux/decode packetization and durations.
- **Risks:** PES timing interpretation changes can shift long microsecond timestamps.
- **Study notes:** Repeated tiny packets are expected control segments, not noise.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-jacosub`
- **Purpose:** JACOsub-to-ASS conversion reference.
- **Important config/symbols:** Demonstrates positioning/justification, comments, style tags, and multiline behavior.
- **Dependencies/integration:** Exercises JACOsub parser feature coverage.
- **Risks:** Comment stripping and alignment mapping are easy regression points.
- **Study notes:** This is intentionally feature-rich, not natural dialogue content.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-jacosub-remux`
- **Purpose:** JACOsub remux packet-level reference.
- **Important config/symbols:** Output file MD5+size, subtitle stream extradata hash, TB `1/100`, per-event duration and CRC.
- **Dependencies/integration:** Confirms remux preserves event timing and payload integrity.
- **Risks:** Timebase scaling (`1/100`) can change with muxer defaults.
- **Study notes:** Cross-check with textual `sub-jacosub` conversion behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-lrc-ms-ms-remux`
- **Purpose:** LRC remux textual baseline with millisecond precision formatting.
- **Important config/symbols:** Metadata tags (`ti/al/ar`), negative timestamp sample, timestamps like `[00:35.624]`.
- **Dependencies/integration:** Tests LRC parser/remux precision and robustness to negative time.
- **Risks:** Timestamp formatting normalization can change decimal digits.
- **Study notes:** Negative timestamp line is a crash-regression sentinel.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-lrc-ms-remux`
- **Purpose:** LRC remux baseline with centisecond-like formatting.
- **Important config/symbols:** Same lyric content as above, timestamps mostly two decimals (`[00:35.62]`).
- **Dependencies/integration:** Validates alternate LRC time formatting mode.
- **Risks:** Precision conversion may round differently across implementations.
- **Study notes:** Compare against `sub-lrc-ms-ms-remux` and `sub-lrc-remux` for formatting deltas only.

### `sources/multimedia/ffmpeg/tests/ref/fate/sub-lrc-remux`
- **Purpose:** Canonical LRC remux textual baseline.
- **Important config/symbols:** Similar tags/content; slight timestamp rounding differences vs `sub-lrc-ms-remux`.
- **Dependencies/integration:** Baseline for default LRC writer behavior.
- **Risks:** Small rounding changes can produce broad textual diffs despite same semantics.
- **Study notes:** Treat this trio (`sub-lrc*`) as precision/format policy tests rather than content tests.

