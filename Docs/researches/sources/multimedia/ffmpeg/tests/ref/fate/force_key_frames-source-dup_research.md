# Research: sources/multimedia/ffmpeg/tests/ref/fate/force_key_frames-source-dup

Source group: `group-023654-74e757d43741`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/force_key_frames-source-dup`
- **Purpose:** Golden FATE reference for a force-keyframe scenario (`source-dup`) in MPEG-2 video encoding.
- **Important fields:** `#tb 1/39`, `codec_id mpeg2video`, `2x2` frame size, long packet list with per-frame checksum-like values and `"Quality stats"` side data.
- **Dependencies:** Depends on deterministic encoder/muxer behavior and framecrc-style reporting format.
- **Integration role:** Used as exact expected output for a regression test; any line delta fails test.
- **Risks / study notes:** Periodic larger packets (`size 57` vs mostly `24`) likely mark keyframe-related cadence; very brittle to encoder-side changes or side-data formatting changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/fraps-v0`
- **Purpose:** Baseline decode reference for FRAPS variant v0.
- **Important fields:** `tb 1/25`, `rawvideo`, `312x216`, 20 sequential frames, fixed decoded size `101088`.
- **Dependencies:** FRAPS decoder + rawvideo frame checksum pipeline.
- **Integration role:** Confirms stable decode output across frame sequence.
- **Risks / study notes:** Sensitive to pixel-format conversion/path changes; frame count and per-frame checksum are strict.

### `sources/multimedia/ffmpeg/tests/ref/fate/fraps-v1`
- **Purpose:** Minimal FRAPS v1 decode fixture.
- **Important fields:** Single frame, `320x240`, `size 230400`.
- **Dependencies:** FRAPS v1 parser/decoder.
- **Integration role:** Smoke test for this variant.
- **Risks / study notes:** Very low coverage (single frame), so it catches gross breakage but not temporal issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/fraps-v2`
- **Purpose:** FRAPS v2 reference with sparse timestamps.
- **Important fields:** `tb 1/30`, `1024x768`, frames at `pts 0` and `5`, `size 1179648`.
- **Dependencies:** Decoder timestamp handling + frame extraction.
- **Integration role:** Validates output correctness with non-contiguous frame timing.
- **Risks / study notes:** Sparse sampling may miss intermittent frame errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/fraps-v3`
- **Purpose:** FRAPS v3 decode reference.
- **Important fields:** `512x384`, frames present at `0,1,2,3,5,6,8`, `size 589824`.
- **Dependencies:** FRAPS v3 decode path and timestamp propagation.
- **Integration role:** Checks decode correctness with gaps in frame indices.
- **Risks / study notes:** Good for gap handling; still partial temporal coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/fraps-v4`
- **Purpose:** FRAPS v4 decode baseline.
- **Important fields:** `640x512`, frames `0..6`, `size 491520`.
- **Dependencies:** FRAPS v4 bitstream support.
- **Integration role:** Regression guard for early-frame decode determinism.
- **Risks / study notes:** Limited duration; won’t catch long-run drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/fraps-v5`
- **Purpose:** Larger FRAPS v5 decode reference.
- **Important fields:** `288x168`, frames `0..57`, `size 145152`.
- **Dependencies:** FRAPS decoder stability over longer clip.
- **Integration role:** Better temporal coverage than v1–v4 fixtures.
- **Risks / study notes:** Still checksum-only (no perceptual tolerance).

### `sources/multimedia/ffmpeg/tests/ref/fate/frwu`
- **Purpose:** Reference for FRWU video decode test.
- **Important fields:** `tb 1/15`, `320x240`, `sar 1/1`, frames `0..9`, `size 153600`.
- **Dependencies:** FRWU decoder + raw frame checksum generation.
- **Integration role:** Ensures FRWU output consistency.
- **Risks / study notes:** Short sequence; mainly functional regression coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/g2m2`
- **Purpose:** GoToMeeting v2 decode reference.
- **Important fields:** `tb 1/1000`, `1024x768`, many irregular timestamps up to `10001`, `size 2359296`.
- **Dependencies:** G2M2 decoder, timestamp handling, framecrc pipeline.
- **Integration role:** Stresses non-uniform frame timing and repeated-content regions.
- **Risks / study notes:** Irregular DTS/PTS pattern is key test value; easy to break with timestamp policy changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/g2m3`
- **Purpose:** GoToMeeting v3 decode reference.
- **Important fields:** `tb 1001/24000`, `1280x996`, sparse frame list, `size 3824640`.
- **Dependencies:** G2M3 decode path and rational timebase handling.
- **Integration role:** Validates decode + timing for a different G2M profile.
- **Risks / study notes:** Sparse frame coverage; mainly format/timestamp correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/g2m4`
- **Purpose:** GoToMeeting v4 decode reference.
- **Important fields:** `tb 1/10`, `1280x1024`, mixed contiguous and gapped frames, `size 3932160`.
- **Dependencies:** G2M4 decoder robustness.
- **Integration role:** Regression check for this codec generation with timing discontinuities.
- **Risks / study notes:** As with other raw checksum refs, changes in conversion path can invalidate all lines.

### `sources/multimedia/ffmpeg/tests/ref/fate/g722-encode`
- **Purpose:** Audio encode/decode validation reference for G.722 path (reported as PCM output checksums).
- **Important fields:** Frame-checksum format v2, `MD5`, `tb 1/16000`, mono, `duration 1024` samples/frame, final short frame `768`.
- **Dependencies:** G.722 codec chain + frame checksum machinery.
- **Integration role:** Ensures deterministic per-frame PCM results after encode test flow.
- **Risks / study notes:** Highly sensitive to DSP/math changes; final partial frame handling is important.

### `sources/multimedia/ffmpeg/tests/ref/fate/g722dec-1`
- **Purpose:** G.722 decode reference (non-MD5 framecrc style).
- **Important fields:** `tb 1/16000`, mono PCM, mostly `duration 2048`, final `684`.
- **Dependencies:** G.722 decoder sample-accurate output.
- **Integration role:** Long-run decode regression guard.
- **Risks / study notes:** Tail-frame duration/size is a common off-by-one failure point.

### `sources/multimedia/ffmpeg/tests/ref/fate/g723_1-dec-1`
- **Purpose:** G.723.1 decode fixture (short sample).
- **Important fields:** `tb 1/8000`, `duration 240`, `size 480`, 2 frames.
- **Dependencies:** G.723.1 decoder framing.
- **Integration role:** Minimal sanity check.
- **Risks / study notes:** Too short for broad behavioral coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/g723_1-dec-2`
- **Purpose:** G.723.1 decode reference, medium-length.
- **Important fields:** 26 frames, constant `duration 240`/`size 480`.
- **Dependencies:** Decoder state evolution across many subframes.
- **Integration role:** Verifies continuity and deterministic output over longer stream.
- **Risks / study notes:** Good for stateful predictor/regression issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/g723_1-dec-3`
- **Purpose:** Another G.723.1 decode vector.
- **Important fields:** 33 frames, same 240-sample cadence.
- **Dependencies:** Alternate bitstream pattern coverage.
- **Integration role:** Expands corpus diversity for decoder correctness.
- **Risks / study notes:** Keep alongside other vectors; single-vector fixes can overfit.

### `sources/multimedia/ffmpeg/tests/ref/fate/g723_1-dec-4`
- **Purpose:** Very short G.723.1 decode test.
- **Important fields:** 4 frames only.
- **Dependencies:** Packet parse + initial state handling.
- **Integration role:** Fast-check fixture.
- **Risks / study notes:** Limited value beyond startup-path regression.

### `sources/multimedia/ffmpeg/tests/ref/fate/g723_1-dec-5`
- **Purpose:** Long G.723.1 decode reference.
- **Important fields:** Many frames through `pts 23760`, fixed 240/480 cadence.
- **Dependencies:** Long-run decoder stability.
- **Integration role:** Catches cumulative state drift and boundary errors.
- **Risks / study notes:** High sensitivity to rounding and postfilter changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/g723_1-dec-6`
- **Purpose:** Additional long G.723.1 decode vector.
- **Important fields:** Similar 240-sample frame structure across large range.
- **Dependencies:** Stateful decode path under different content distribution.
- **Integration role:** Cross-checks robustness against another stream profile.
- **Risks / study notes:** Useful to differentiate content-specific regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/g723_1-dec-7`
- **Purpose:** Short/medium G.723.1 decode vector.
- **Important fields:** 11 frames, standard 240/480 layout.
- **Dependencies:** Core decoder path.
- **Integration role:** Quick variant coverage.
- **Risks / study notes:** Complements longer vectors, but not sufficient alone.

### `sources/multimedia/ffmpeg/tests/ref/fate/g723_1-dec-8`
- **Purpose:** Large G.723.1 decode vector with many frames.
- **Important fields:** Extends to `pts 28560`, consistent frame structure.
- **Dependencies:** Decoder + timestamp/sample count consistency.
- **Integration role:** High-coverage regression target for this codec family.
- **Risks / study notes:** Strong guard for cumulative decoder-state defects.

### `sources/multimedia/ffmpeg/tests/ref/fate/g726-encode-2bit`
- **Purpose:** G.726 encode path reference at 2-bit mode (output checked as PCM checksums in this test flow).
- **Important fields:** Frame-checksum v2 MD5, `tb 1/8000`, `duration 512`, final `384`.
- **Dependencies:** G.726 codec configuration for 2-bit/sample mode.
- **Integration role:** Ensures deterministic output for low-bitrate mode.
- **Risks / study notes:** Bitrate-mode specific; keep aligned with 3/4/5-bit companions.

### `sources/multimedia/ffmpeg/tests/ref/fate/g726-encode-3bit`
- **Purpose:** Same as above for 3-bit G.726 mode.
- **Important fields:** Same cadence (`512`, tail `384`) with different MD5 sequence.
- **Dependencies:** Mode-specific quantizer/packing behavior.
- **Integration role:** Regression separation by bitrate mode.
- **Risks / study notes:** Helps isolate mode-dependent bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/g726-encode-4bit`
- **Purpose:** G.726 4-bit encode reference.
- **Important fields:** Same structural framing; unique MD5 fingerprints.
- **Dependencies:** 4-bit ADPCM branch.
- **Integration role:** Validates common telephony-grade mode.
- **Risks / study notes:** Any shared-core optimization can break all mode refs.

### `sources/multimedia/ffmpeg/tests/ref/fate/g726-encode-5bit`
- **Purpose:** G.726 5-bit encode reference.
- **Important fields:** Same frame cadence with mode-specific hashes.
- **Dependencies:** Highest-bitrate G.726 variant under test set.
- **Integration role:** Completes mode matrix (2/3/4/5-bit).
- **Risks / study notes:** Useful for detecting packing/math issues not visible in lower modes.

### `sources/multimedia/ffmpeg/tests/ref/fate/g726le-encode`
- **Purpose:** G.726 little-endian encode reference with both file-level and frame-level checks.
- **Important fields:** Top lines include output file MD5 and byte size (`24000`), followed by audio framecrc entries (`duration 2040`, tail `1080`).
- **Dependencies:** G.726LE bitstream writer + decode/checksum path + file artifact generation.
- **Integration role:** Verifies exact encoded bytestream identity and decoded-frame consistency.
- **Risks / study notes:** Dual checks are strict; even container/header-level changes can fail test.

### `sources/multimedia/ffmpeg/tests/ref/fate/gapless-mp3`
- **Purpose:** Hash-based regression reference for gapless MP3 outputs.
- **Important fields:** Multiple MD5 lines for `gapless-mp3.out-{1,2,3}` plus repeated standalone hash line.
- **Dependencies:** MP3 gapless decode/trim behavior and deterministic output files.
- **Integration role:** Confirms expected per-output artifacts in a multi-output test.
- **Risks / study notes:** Exact meaning of standalone repeated hash should be read with the paired FATE rule; avoid changing output naming/order without updating this ref.

