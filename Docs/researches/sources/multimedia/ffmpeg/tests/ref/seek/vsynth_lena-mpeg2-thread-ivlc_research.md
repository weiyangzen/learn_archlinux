# Research: sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg2-thread-ivlc

Source group: `group-023680-0017797c0cc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-ffv1`
- **Purpose:** Golden seek-output reference for `vsynth_lena` encoded with FFV1; used to regression-check seek behavior.
- **Important symbols/config:** Repeating fields (`ret`, `st`, `flags`, `dts/pts`, `pos`, `size`) show keyframe landing around `dts` 0.0/0.48/0.96/1.44/1.92 and expected failures on out-of-range seeks (`ret:-1`).
- **Dependencies/integration role:** Consumed by FFmpeg FATE seek tests; depends on demuxer+codec timestamp/index behavior matching this exact trace.
- **Risks/study notes:** Very sensitive to encoder/index changes; byte `pos` and frame `size` shifts can fail tests even when decode quality is fine.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-flashsv`
- **Purpose:** Flash Screen Video seek reference for the same synthetic source.
- **Important symbols/config:** Similar seek sequence to FFV1 but with much larger packet sizes/offsets; keyframe-aligned returns at `dts` 0.0, 0.4/0.8/1.04/1.44/1.96 style boundaries.
- **Dependencies/integration role:** Verifies FlashSV demux/decode seek determinism under standardized probe requests.
- **Risks/study notes:** Coarse keyframe spacing causes nearest-keyframe fallback; timestamp rounding differences can alter expected landing frame.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-flv`
- **Purpose:** FLV-wrapped video seek reference output.
- **Important symbols/config:** Stable keyframe returns and `ret:-1` on negative target seeks; positions are compact (`pos` starts at 187) versus AVI-like starts.
- **Dependencies/integration role:** Guards FLV seek/index behavior across parser and decoder updates.
- **Risks/study notes:** Small timestamp decimal differences (`0.788000`, `2.836000`) indicate timebase rounding sensitivity.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-h261`
- **Purpose:** H.261 seek baseline for `vsynth_lena`.
- **Important symbols/config:** Regular seek landings at 0.48-step cadence, with expected failures for negative and post-end probes.
- **Dependencies/integration role:** Confirms H.261 demuxed stream seek consistency in FATE.
- **Risks/study notes:** Legacy codec path is fragile to parser/index refactors; this file is a strict behavior contract.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-h263`
- **Purpose:** H.263 seek reference.
- **Important symbols/config:** Nearly identical pattern to H.261 but with codec-specific `pos/size` values.
- **Dependencies/integration role:** Regression oracle for H.263 seek landing and timestamp conversion.
- **Risks/study notes:** Useful paired comparison with H.261 to isolate codec-vs-container causes of seek drift.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-h263p`
- **Purpose:** H.263+ seek reference.
- **Important symbols/config:** Same probe schedule, larger payload sizes than plain H.263, same failure pattern for out-of-range seeks.
- **Dependencies/integration role:** Validates H.263+ encode/decode seek stability.
- **Risks/study notes:** Bitstream-tooling changes can move keyframe byte offsets substantially while preserving timestamps.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-huffyuv`
- **Purpose:** HuffYUV seek reference.
- **Important symbols/config:** High, near-constant frame sizes with dense byte offsets; seek returns on many 0.2/0.4-aligned timestamps.
- **Dependencies/integration role:** Checks lossless intra-style stream seek determinism.
- **Risks/study notes:** Large fixed-size packets make `pos` progression predictable; good sanity case for index correctness.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-jpegls`
- **Purpose:** JPEG-LS seek baseline.
- **Important symbols/config:** Large packet sizes and deterministic keyframe seeking; standard ret/st/flags pattern.
- **Dependencies/integration role:** Ensures JPEG-LS path maintains expected seek map and timebase behavior.
- **Risks/study notes:** Compression-tuning or entropy changes may alter `size` values without changing temporal correctness.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-ljpeg`
- **Purpose:** Lossless JPEG seek reference.
- **Important symbols/config:** Near-constant ~95 KB frame sizes, consistent `dts` stepping, expected negative-seek failures.
- **Dependencies/integration role:** Regression anchor for LJPEG indexing and seek-to-keyframe semantics.
- **Risks/study notes:** Strong canary for muxer/index changes because frame size variance is low.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mjpeg`
- **Purpose:** MJPEG seek reference.
- **Important symbols/config:** Moderate packet sizes, standard keyframe returns, repeated fallback to earlier keyframes.
- **Dependencies/integration role:** Verifies MJPEG stream seek reproducibility in test harness.
- **Risks/study notes:** MJPEG often all-intra, so seek expectations are stricter on timestamp mapping than inter prediction.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg1`
- **Purpose:** MPEG-1 seek reference.
- **Important symbols/config:** `pts:NOPTS` dominates while `dts` is valid; fractional timestamps (`0.788334`) show 90k-clock conversions.
- **Dependencies/integration role:** Tests MPEG-1 parser/index behavior when presentation timestamps are absent in trace.
- **Risks/study notes:** `NOPTS` handling is a key regression area; dts-based seek logic changes will break this quickly.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg1b`
- **Purpose:** Alternate MPEG-1 configuration seek reference.
- **Important symbols/config:** Similar `NOPTS` behavior but different keyframe points (`dts` around 0.84/1.32/1.80).
- **Dependencies/integration role:** Provides variant coverage for MPEG-1 options and GOP layout effects.
- **Risks/study notes:** Good differential file against `mpeg1` to study option-induced seek shifts.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg2-422`
- **Purpose:** MPEG-2 4:2:2 profile seek reference.
- **Important symbols/config:** `pts:NOPTS`; bigger packets and distinct keyframe landings at ~0.88/1.36/1.84.
- **Dependencies/integration role:** Regression check for MPEG-2 profile-specific encode/decode seek behavior.
- **Risks/study notes:** Chroma/profile option changes can alter frame size and index spacing significantly.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg2-idct-int`
- **Purpose:** MPEG-2 with integer IDCT variant seek reference.
- **Important symbols/config:** Same probe choreography as other MPEG-2 refs with `pts:NOPTS` and predictable keyframe hits.
- **Dependencies/integration role:** Guards correctness when decode-side algorithm options are enabled.
- **Risks/study notes:** Decode-option toggles should not affect seek map; this file catches accidental coupling.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg2-ilace`
- **Purpose:** Interlaced MPEG-2 seek baseline.
- **Important symbols/config:** `NOPTS` plus interlace-driven bitrate/size profile; keyframe cadence remains deterministic.
- **Dependencies/integration role:** Ensures interlace path does not regress seek handling.
- **Risks/study notes:** Field/frame timestamp handling is a common source of off-by-one seek landings.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg2-ivlc-qprd`
- **Purpose:** MPEG-2 option-heavy (`ivlc`, `qprd`) seek reference.
- **Important symbols/config:** Same timestamp probe set; markedly different frame sizes and offsets from default MPEG-2.
- **Dependencies/integration role:** Covers advanced encoder-option combinations in seek regression suite.
- **Risks/study notes:** Option interactions can modify GOP/keyframe distribution; compare against `mpeg2-thread`/`mpeg2-422`.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg2-thread`
- **Purpose:** Threaded MPEG-2 seek reference.
- **Important symbols/config:** `NOPTS` behavior preserved with deterministic keyframe landings despite threading.
- **Dependencies/integration role:** Confirms multithreaded encode/decode path yields stable seek-visible output.
- **Risks/study notes:** Non-determinism from threading would show as `pos/size` drift; this file is a determinism guard.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg2-thread-ivlc`
- **Purpose:** Threaded MPEG-2 + IVLC variant seek reference.
- **Important symbols/config:** Similar structure to `mpeg2-thread` with slightly different offsets/sizes.
- **Dependencies/integration role:** Expands threaded-path coverage across entropy/codec-tool settings.
- **Risks/study notes:** Useful for detecting race-sensitive behavior tied to codec option toggles.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg4`
- **Purpose:** Baseline MPEG-4 ASP seek reference with explicit PTS values.
- **Important symbols/config:** Unlike many MPEG-2 refs, `pts` is present; some negative `flags:1` seeks return success and reset to start.
- **Dependencies/integration role:** Validates MPEG-4 parser/index fallback semantics in seek API.
- **Risks/study notes:** Mixed success/failure on negative probes is codec-specific behavior; avoid assuming uniform cross-codec semantics.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg4-adap`
- **Purpose:** MPEG-4 adaptive-option seek reference.
- **Important symbols/config:** `pts:NOPTS`, keyframes around 0.88/1.36/1.84, and standard invalid-seek failures.
- **Dependencies/integration role:** Captures seek impact of adaptive motion/decision settings.
- **Risks/study notes:** Compare with plain `mpeg4` to separate container/timestamp mode effects from codec-tool effects.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg4-adv`
- **Purpose:** MPEG-4 advanced setting seek baseline.
- **Important symbols/config:** PTS present; keyframe landing pattern resembles baseline MPEG-4 with changed sizes.
- **Dependencies/integration role:** Regression check for advanced-option code paths.
- **Risks/study notes:** Feature toggles can shift packetization while preserving temporal behavior; both are asserted here.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg4-error`
- **Purpose:** MPEG-4 with error-resilience-related options seek reference.
- **Important symbols/config:** Same seek probe structure, larger/burstier frame sizes at some positions.
- **Dependencies/integration role:** Ensures resilience tools do not break seek/index consistency.
- **Risks/study notes:** Error-tooling often touches headers/slices; index byte offsets are likely to move across encoder revisions.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg4-nr`
- **Purpose:** MPEG-4 noise-reduction option seek reference.
- **Important symbols/config:** PTS present; keyframe points consistent with baseline variants.
- **Dependencies/integration role:** Covers quality-filter option effect on seek-visible outputs.
- **Risks/study notes:** Denoising may alter compression and packet size enough to cause ref churn.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg4-nsse`
- **Purpose:** MPEG-4 NSSE optimization seek reference.
- **Important symbols/config:** Similar cadence with larger packet sizes than `mpeg4-nr`; standard ret behavior.
- **Dependencies/integration role:** Confirms optimization metric switches preserve seek correctness.
- **Risks/study notes:** Encoder decision metric changes can alter GOP internals and nearest-keyframe selection.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg4-qpel`
- **Purpose:** MPEG-4 QPEL option seek reference.
- **Important symbols/config:** `pts:NOPTS`; keyframes and byte offsets differ from non-QPEL variants.
- **Dependencies/integration role:** Tests quarter-pixel motion path impact on seek references.
- **Risks/study notes:** QPEL substantially changes motion coding, so `size/pos` diffs are expected and intentional.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg4-qprd`
- **Purpose:** MPEG-4 QPRD option seek baseline.
- **Important symbols/config:** `NOPTS`, larger mid-stream frame near `dts:0.400` indicates option-driven complexity spikes.
- **Dependencies/integration role:** Adds rate-distortion decision variant to seek regression coverage.
- **Risks/study notes:** Good file to detect subtle encoder-RDO changes affecting keyframe map.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg4-rc`
- **Purpose:** MPEG-4 rate-control variant seek reference.
- **Important symbols/config:** `NOPTS`, different bitrate distribution (`size` swings) while keeping seek pattern stable.
- **Dependencies/integration role:** Confirms rate-control logic does not destabilize keyframe seek behavior.
- **Risks/study notes:** RC algorithm updates frequently invalidate byte-level refs; temporal landing should still be inspected first.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-mpeg4-thread`
- **Purpose:** Threaded MPEG-4 seek reference.
- **Important symbols/config:** `NOPTS`, larger packet sizes, deterministic repeatable landings at expected keyframe times.
- **Dependencies/integration role:** Validates threaded MPEG-4 path for deterministic seek outputs.
- **Risks/study notes:** Threading can introduce nondeterministic encoding decisions; this file is a stability canary.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-msmpeg4`
- **Purpose:** MSMPEG4 seek reference.
- **Important symbols/config:** PTS populated; structure mirrors MPEG-4-family refs with codec-specific sizes.
- **Dependencies/integration role:** Regression guard for legacy Microsoft MPEG-4 variant handling.
- **Risks/study notes:** Legacy codec maintenance is sparse; parser or bitstream cleanups can cause unintended seek changes.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-msmpeg4v2`
- **Purpose:** MSMPEG4v2 seek baseline.
- **Important symbols/config:** Very similar to MSMPEG4 with shifted offsets/sizes.
- **Dependencies/integration role:** Ensures variant-specific decoding/index logic remains stable.
- **Risks/study notes:** Best analyzed alongside `msmpeg4` to pinpoint variant regressions quickly.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-rgb`
- **Purpose:** Raw RGB video seek reference.
- **Important symbols/config:** Constant frame size (`304128`) and linear `pos` increments; ideal deterministic seek case.
- **Dependencies/integration role:** Serves as near-ground-truth seek/index sanity check without inter-frame compression complexity.
- **Risks/study notes:** Any deviation here often points to container/index or timestamp bugs, not codec complexity.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-roqvideo`
- **Purpose:** ROQ video seek capability reference.
- **Important symbols/config:** Only initial read succeeds; almost all seeks return `ret:-1` (both stream and global), indicating effectively non-seekable behavior in this scenario.
- **Dependencies/integration role:** Negative-control case documenting expected seek failure semantics.
- **Risks/study notes:** Important not to “fix” into false-positive success; failures are the expected contract.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-rv10`
- **Purpose:** RealVideo 1.0 seek reference.
- **Important symbols/config:** Mixed behavior: some `st:-1 flags:1` seeks fail, while negative `st:0 flags:1` probes may succeed by snapping to start.
- **Dependencies/integration role:** Captures RV10-specific fallback semantics and keyframe landing.
- **Risks/study notes:** Seek API behavior is less uniform than MPEG refs; parser fallback paths are critical.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-rv20`
- **Purpose:** RealVideo 2.0 seek reference.
- **Important symbols/config:** Similar mixed-success seek behavior to RV10 with variant-specific sizes/offsets.
- **Dependencies/integration role:** Regression oracle for RV20 demux/decoder seek interactions.
- **Risks/study notes:** Compare RV10/RV20 together to detect shared Real demuxer regressions vs codec-specific ones.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-snow`
- **Purpose:** Snow codec seek reference (compact bitrate variant).
- **Important symbols/config:** Very small packet sizes and standard keyframe-aligned seek returns.
- **Dependencies/integration role:** Tests Snow path with low-size frames and normal seek probes.
- **Risks/study notes:** High compression can amplify bitstream sensitivity to encoder tweaks.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-snow-ll`
- **Purpose:** Snow low-latency/alternate Snow configuration seek reference.
- **Important symbols/config:** Much larger packets than `snow`; same seek sequence and failure pattern.
- **Dependencies/integration role:** Option-variant companion to `snow`, broadening codec-option seek coverage.
- **Risks/study notes:** Large difference from `snow` makes this a useful pair for option-effect debugging.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-svq1`
- **Purpose:** Sorenson Video 1 seek reference.
- **Important symbols/config:** Similar to MPEG-4-style traces; some negative `flags:1` seeks succeed by returning initial keyframe.
- **Dependencies/integration role:** Guards legacy SVQ1 parser/index seek behavior.
- **Risks/study notes:** Legacy codecs may intentionally have permissive fallback behavior; preserve expected quirks.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-wmv1`
- **Purpose:** WMV1 seek reference.
- **Important symbols/config:** PTS present; stable keyframe seek returns and expected out-of-range failures.
- **Dependencies/integration role:** Regression baseline for WMV1 handling in demux/decode seek path.
- **Risks/study notes:** WMV/ASF-related timestamp rounding can create subtle drift; watch decimal timestamp precision.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-wmv2`
- **Purpose:** WMV2 seek reference.
- **Important symbols/config:** Near-identical structure to WMV1 with slightly shifted byte offsets and frame sizes.
- **Dependencies/integration role:** Variant coverage for WMV family seek consistency.
- **Risks/study notes:** Useful differential against WMV1 for isolating codec-level vs container-level regressions.

## `sources/multimedia/ffmpeg/tests/ref/seek/vsynth_lena-yuv`
- **Purpose:** Raw YUV seek reference.
- **Important symbols/config:** Constant frame size (`152064`) and predictable linear offsets; deterministic seek behavior similar to RGB.
- **Dependencies/integration role:** Core sanity case for rawvideo seek/index behavior under the same probe script.
- **Risks/study notes:** Strong baseline when debugging compressed-codec anomalies; if this fails, inspect global seek/index logic first.

