# Research: sources/multimedia/ffmpeg/tests/ref/fate/filter-asegment-timestamps-absolute

Source group: `group-023649-8ffe0db6c226`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-afade-iqsin`
- **Purpose:** Golden FATE reference for `afade` using the `iqsin` curve.
- **Key config/symbols:** 44.1 kHz stereo `pcm_s16le`; packet rows use `stream,dts,pts,samples,size,checksum`.
- **Dependencies/integration:** Validates `afade` curve math and deterministic sample output in FATE compare.
- **Risks/study notes:** Shares a long identical tail with many other audio refs; only early-frame hashes discriminate curve behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-afade-log`
- **Purpose:** Reference output for `afade` with logarithmic fade profile.
- **Key config/symbols:** Same audio format as above; checksum divergence appears mainly in initial fade region.
- **Dependencies/integration:** Exercises log gain mapping in `afade` filter path.
- **Risks/study notes:** Easy to miss regressions if only end-of-stream checked, because late packets match common baseline.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-afade-qsin`
- **Purpose:** Reference for `afade` with `qsin` curve.
- **Key config/symbols:** 44.1 kHz stereo frame list; early checksums differ from `iqsin`/`log`.
- **Dependencies/integration:** Confirms alternate curve implementation and boundary timing.
- **Risks/study notes:** Compare first ~20 packets when debugging; tail converges to shared content.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-agate`
- **Purpose:** Golden output for `agate` (audio gate).
- **Key config/symbols:** Standard 44.1 kHz stereo packet table; repeating checksum motifs indicate gated repeating structure.
- **Dependencies/integration:** Validates threshold/attack/release envelope behavior.
- **Risks/study notes:** Gate dynamics are sensitive to internal float/math changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-alimiter`
- **Purpose:** Reference for `alimiter` filter.
- **Key config/symbols:** 44.1 kHz stereo; packet hashes show controlled peak limiting transformations.
- **Dependencies/integration:** Covers limiter gain reduction and output clamping path.
- **Risks/study notes:** Minor DSP changes can shift many downstream hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-allrgb`
- **Purpose:** Reference for `allrgb` source filter.
- **Key config/symbols:** Rawvideo `4096x4096`, tb `1/5`; identical checksums across 5 frames.
- **Dependencies/integration:** Ensures deterministic generation of full RGB cube frame pattern.
- **Risks/study notes:** Very large frame size; memory/layout regressions show quickly.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-allyuv`
- **Purpose:** Reference for `allyuv` source filter.
- **Key config/symbols:** Rawvideo `4096x4096`; stable per-frame checksum.
- **Dependencies/integration:** Validates YUV color-space variant of exhaustive color source.
- **Risks/study notes:** Similar structure to `allrgb`; only checksum and color mapping differ.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-aloop`
- **Purpose:** Golden output for `aloop`.
- **Key config/symbols:** 48 kHz mono; repeated identical frame checksum across long span.
- **Dependencies/integration:** Confirms sample-looping logic and timestamp progression.
- **Risks/study notes:** Loop boundary handling (offset/size) is primary regression point.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-alphaextract_alphamerge_rgb`
- **Purpose:** Reference for RGB alpha round-trip (`alphaextract` + `alphamerge`).
- **Key config/symbols:** Rawvideo `352x288`, size `405504`; 50 sequential frame hashes.
- **Dependencies/integration:** Verifies alpha plane extraction/merge correctness for RGB family.
- **Risks/study notes:** Pixel-format conversions can silently break alpha precision.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-alphaextract_alphamerge_yuv`
- **Purpose:** YUV counterpart of alpha extract/merge validation.
- **Key config/symbols:** Same geometry but smaller size (`253440`) due YUV layout.
- **Dependencies/integration:** Tests alpha path through YUV pipeline and plane alignment.
- **Risks/study notes:** Chroma subsampling interactions can cause subtle mismatch.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-amerge`
- **Purpose:** Reference for basic `amerge`.
- **Key config/symbols:** 44.1 kHz stereo packet hashes; visible phase where merged content diverges from baseline.
- **Dependencies/integration:** Ensures channel interleave/merge ordering.
- **Risks/study notes:** Channel-map assumptions are common break source.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-amerge-mode`
- **Purpose:** Reference for nontrivial merge mode/channel layout behavior.
- **Key config/symbols:** Output layout string: `6 channels (FL+FR+UNK+UNK+FC+FC)`, packet size `49152`.
- **Dependencies/integration:** Validates handling of unknown/duplicate channel labels during merge.
- **Risks/study notes:** Layout normalization code changes can alter expected mapping.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-anequalizer`
- **Purpose:** Golden output for `anequalizer`.
- **Key config/symbols:** 44.1 kHz stereo; first packets include a zero-content frame (`da39e3c9`).
- **Dependencies/integration:** Covers IIR/FIR EQ response and per-band processing.
- **Risks/study notes:** Numerics and filter-state initialization are fragile.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-anullsink`
- **Purpose:** Reference for `anullsink` graph behavior.
- **Key config/symbols:** Single small mono frame at 22.05 kHz.
- **Dependencies/integration:** Confirms sink consumption/timing rather than heavy signal transform.
- **Risks/study notes:** Mostly graph plumbing test.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-apad`
- **Purpose:** Reference for `apad`.
- **Key config/symbols:** Standard audio stream plus final tiny zero packet (`10` samples, checksum `0x00000000`).
- **Dependencies/integration:** Validates padding injection at stream end.
- **Risks/study notes:** Off-by-one and EOS conditions are key.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-asegment-samples-absolute`
- **Purpose:** Multi-output sample-count segmentation with absolute behavior.
- **Key config/symbols:** Three output streams (`#tb 0/1/2`); split points around samples `10000` and `20000`.
- **Dependencies/integration:** Exercises `asegment` split logic and stream routing.
- **Risks/study notes:** Precise packet slicing and remainder handling are critical.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-asegment-samples-relative`
- **Purpose:** Relative-mode sample segmentation reference.
- **Key config/symbols:** Same emitted table as absolute sample variant in this case.
- **Dependencies/integration:** Ensures mode toggle consistency for equivalent boundaries.
- **Risks/study notes:** Useful paired diff against absolute test when behavior diverges.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-asegment-timestamps-absolute`
- **Purpose:** Timestamp-based segmentation (absolute).
- **Key config/symbols:** Three streams; split at absolute timestamp-like points (`44100`, `132300`), with partial packets.
- **Dependencies/integration:** Validates timestamp-domain segmentation semantics.
- **Risks/study notes:** Timebase math and rounding can shift boundary packets.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-asegment-timestamps-relative`
- **Purpose:** Relative timestamp segmentation reference.
- **Key config/symbols:** Same visible table as absolute variant for provided fixture.
- **Dependencies/integration:** Confirms relative mode implementation under same chosen cuts.
- **Risks/study notes:** Keep paired with absolute test to catch future mode drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-aselect`
- **Purpose:** Reference for `aselect` predicate filtering.
- **Key config/symbols:** Output begins at later timestamp (`45056`) and emits contiguous subset.
- **Dependencies/integration:** Ensures expression evaluation and frame acceptance path.
- **Risks/study notes:** Timestamp predicates are sensitive to timebase changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-asetnsamples-nopad`
- **Purpose:** Reference for `asetnsamples` fixed block sizing without padding.
- **Key config/symbols:** Re-chunked into `512`-sample packets; final packet short (`408` samples).
- **Dependencies/integration:** Validates rechunking and no-pad EOS behavior.
- **Risks/study notes:** Output length and final packet size are primary assertions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-asetnsamples-pad`
- **Purpose:** `asetnsamples` with padding enabled.
- **Key config/symbols:** Mostly 512-sample packets; final packet padded to full size (different terminal checksum vs nopad).
- **Dependencies/integration:** Confirms zero-padding path.
- **Risks/study notes:** Distinguish from nopad by terminal frame only.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-asetrate`
- **Purpose:** Reference for `asetrate` metadata rate change.
- **Key config/symbols:** Sample data unchanged pattern, but header sample rate/timebase is `20000`.
- **Dependencies/integration:** Tests rate retagging (no resample) semantics.
- **Risks/study notes:** Downstream timestamp interpretation depends on this metadata.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-atrim-duration`
- **Purpose:** `atrim` by duration reference.
- **Key config/symbols:** Single short packet at start `4410`, duration `441`.
- **Dependencies/integration:** Validates duration constraint.
- **Risks/study notes:** Duration boundary rounding is key.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-atrim-mixed`
- **Purpose:** Mixed-parameter `atrim` behavior.
- **Key config/symbols:** Two packets with non-frame-aligned boundaries (`1025` start, partial tail).
- **Dependencies/integration:** Ensures combined sample/time trimming rules.
- **Risks/study notes:** Mixed constraints are regression-prone.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-atrim-samples`
- **Purpose:** Sample-index-based trim reference.
- **Key config/symbols:** Tiny output (`54` samples).
- **Dependencies/integration:** Verifies exact sample window extraction.
- **Risks/study notes:** Off-by-one at sample indices.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-atrim-time`
- **Purpose:** Time-based trim reference.
- **Key config/symbols:** Two output packets from `4410` onward with partial final chunk.
- **Dependencies/integration:** Confirms time-to-sample conversion correctness.
- **Risks/study notes:** Timebase precision affects cut points.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-boxblur`
- **Purpose:** Reference output for `boxblur`.
- **Key config/symbols:** 50 rawvideo frames `352x288` with changing checksums.
- **Dependencies/integration:** Validates blur kernel application over sequence.
- **Risks/study notes:** SIMD/rounding changes alter per-frame hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-bwdif-mode0`
- **Purpose:** `bwdif` deinterlace mode 0 reference.
- **Key config/symbols:** 25 fps output, starts at frame index 9.
- **Dependencies/integration:** Tests frame-rate-preserving deinterlace path.
- **Risks/study notes:** Field parity and start-frame selection are sensitive.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-bwdif-mode1`
- **Purpose:** `bwdif` mode 1 (double-rate) reference.
- **Key config/symbols:** 50 fps timebase, interleaved generated/interpolated fields.
- **Dependencies/integration:** Validates bob/deinterlace doubling mode.
- **Risks/study notes:** Temporal ordering regressions show as alternating hash mismatches.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-bwdif10`
- **Purpose:** 10-bit pipeline coverage for `bwdif`.
- **Key config/symbols:** Same geometry as SD test but doubled frame size (`1244160`).
- **Dependencies/integration:** Ensures high-bit-depth deinterlace code path.
- **Risks/study notes:** Bit-depth conversions and dithering are risk points.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-channelsplit`
- **Purpose:** `channelsplit` output hash reference.
- **Key config/symbols:** Two stream-level SHA256 lines (`0,a,...` and `1,a,...`).
- **Dependencies/integration:** Verifies deterministic per-channel extraction.
- **Risks/study notes:** Channel order assumptions directly affect SHA outputs.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-chorus`
- **Purpose:** Reference for `chorus` effect.
- **Key config/symbols:** 22.05 kHz mono, 2048-sample packets.
- **Dependencies/integration:** Covers delay-modulated mixing behavior.
- **Risks/study notes:** Delay-line initialization and modulation precision matter.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-chromashift-smear`
- **Purpose:** `chromashift` with smear edge handling.
- **Key config/symbols:** 5 frames at `320x240`; distinct checksum sequence.
- **Dependencies/integration:** Validates chroma-plane displacement + smear policy.
- **Risks/study notes:** Border behavior differs from wrap variant.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-chromashift-wrap`
- **Purpose:** `chromashift` with wrap policy.
- **Key config/symbols:** Same dimensions/frame count as smear; different hashes.
- **Dependencies/integration:** Tests wrapping displacement behavior.
- **Risks/study notes:** Good A/B with smear for edge-policy regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-codecview`
- **Purpose:** `codecview` visualization reference.
- **Key config/symbols:** 5 output frames from indices 1..5.
- **Dependencies/integration:** Exercises debug-overlay drawing for codec internals.
- **Risks/study notes:** Overlay changes or parser flags affect hashes quickly.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-codecview-mvs`
- **Purpose:** Motion-vector visualization (`codecview-mvs`) reference.
- **Key config/symbols:** Long run where many frames share one checksum, with periodic alternate checksum.
- **Dependencies/integration:** Validates availability and rendering of MV side data.
- **Risks/study notes:** Side-data timing/order is fragile across decoder updates.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-colorbalance`
- **Purpose:** Reference for `colorbalance` on YUV-like path.
- **Key config/symbols:** 3 frames `352x288`, size `304128`.
- **Dependencies/integration:** Tests tonal adjustments across shadows/midtones/highlights.
- **Risks/study notes:** Color math changes can be subtle but hash-visible.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-colorbalance-gbrap`
- **Purpose:** `colorbalance` on `gbrap`.
- **Key config/symbols:** Same frame geometry, larger packet size (`405504`) due planar RGBA.
- **Dependencies/integration:** Validates format-specific path.
- **Risks/study notes:** Plane ordering/alpha preservation.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-colorbalance-gbrap-16`
- **Purpose:** 16-bit `gbrap` colorbalance reference.
- **Key config/symbols:** Still `405504` size in this fixture; separate checksum baseline.
- **Dependencies/integration:** Covers high-depth computations.
- **Risks/study notes:** Quantization/rounding changes likely.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-colorbalance-rgba64`
- **Purpose:** `colorbalance` on `rgba64` path.
- **Key config/symbols:** Packet size `811008` (64-bit RGBA).
- **Dependencies/integration:** Verifies packed 16-bit RGBA handling.
- **Risks/study notes:** Endianness/packing regressions are common.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-colorchannelmixer`
- **Purpose:** Long-sequence reference for `colorchannelmixer`.
- **Key config/symbols:** 50 frames with per-frame hash variation.
- **Dependencies/integration:** Tests channel matrix mixing and optional alpha factors.
- **Risks/study notes:** Matrix coefficient parsing and clamp behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-colorlevels`
- **Purpose:** `colorlevels` reference (8-bit-like path).
- **Key config/symbols:** 50-frame sequence at `304128` bytes/frame.
- **Dependencies/integration:** Verifies per-channel in/out level remapping.
- **Risks/study notes:** Gamma/clip handling changes are detectable here.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-colorlevels-16`
- **Purpose:** High-bit-depth `colorlevels` reference.
- **Key config/symbols:** Frame size `608256` (16-bit).
- **Dependencies/integration:** Ensures 16-bit level mapping path correctness.
- **Risks/study notes:** Integer scaling precision is critical.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-colormatrix1`
- **Purpose:** Compact checksum ref for first `colormatrix` test.
- **Key config/symbols:** Single named hash line (`colormatrix1 ...`).
- **Dependencies/integration:** Quick regression sentinel for matrix conversion path.
- **Risks/study notes:** No packet granularity; only final digest diff available.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-colormatrix2`
- **Purpose:** Second `colormatrix` checksum reference.
- **Key config/symbols:** Single digest line (`colormatrix2 ...`).
- **Dependencies/integration:** Companion to `colormatrix1` for alternate settings.
- **Risks/study notes:** Needs paired interpretation with test command definitions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-compand`
- **Purpose:** Reference for `compand`.
- **Key config/symbols:** 44.1 kHz stereo; transformed hashes early, baseline-like later.
- **Dependencies/integration:** Validates compressor/expander transfer function and timing.
- **Risks/study notes:** Attack/decay and interpolation updates can shift many frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-concat`
- **Purpose:** A/V concat reference in default frame-rate mode.
- **Key config/symbols:** Two streams (video tb `1/5`, audio tb `1/44100`), includes inserted silent spans (`0x00000000` audio).
- **Dependencies/integration:** Tests timeline stitching, gap handling, and stream sync.
- **Risks/study notes:** Audio/video drift and padding behavior are main failure modes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-concat-vfr`
- **Purpose:** VFR concat reference with microsecond video timebase.
- **Key config/symbols:** Video tb `1/1000000`; mixed duration segments (`200000`, `66667`, `125000`).
- **Dependencies/integration:** Validates concat in variable frame duration conditions.
- **Risks/study notes:** Timestamp rescaling and rounding are critical.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-crazychannels`
- **Purpose:** Stress test for extreme channel layouts/splitting/remapping.
- **Key config/symbols:** Declares 66 outputs (ambisonic channels + FL/FR); per-stream packet checksums for one chunk.
- **Dependencies/integration:** Exercises channel-layout parser, ambisonic labels, and multi-output routing.
- **Risks/study notes:** High risk for layout-table regressions and mapping bugs.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-crop`
- **Purpose:** Digest sentinel for `crop`.
- **Key config/symbols:** Single line `crop <md5>`.
- **Dependencies/integration:** Fast pass/fail for crop result.
- **Risks/study notes:** Coarse-grained; no per-frame diagnostics here.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-crop_scale`
- **Purpose:** Combined crop+scale digest reference.
- **Key config/symbols:** Single named checksum.
- **Dependencies/integration:** Ensures filter chain order/interactions.
- **Risks/study notes:** Any scaler default change can flip digest.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-crop_scale_vflip`
- **Purpose:** Crop+scale+vflip digest reference.
- **Key config/symbols:** Single checksum line.
- **Dependencies/integration:** Validates chaining with geometric inversion.
- **Risks/study notes:** Coordinate origin conventions matter.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-crop_vflip`
- **Purpose:** Crop+vflip digest reference.
- **Key config/symbols:** Single digest.
- **Dependencies/integration:** Covers simpler geometric chain.
- **Risks/study notes:** Similar to above; verify axis handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-crystalizer`
- **Purpose:** Reference for `crystalizer` audio effect.
- **Key config/symbols:** 44.1 kHz stereo table appears identical to baseline fixture.
- **Dependencies/integration:** Confirms configured effect mode for this test command.
- **Risks/study notes:** If effect strength defaults change, this may diverge abruptly.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-curves`
- **Purpose:** Reference for `curves` color mapping.
- **Key config/symbols:** 5 frames at `640x480`, tb `1001/30000`.
- **Dependencies/integration:** Validates LUT/curve interpolation path.
- **Risks/study notes:** Curve parser and interpolation precision.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-dcshift`
- **Purpose:** `dcshift` audio filter reference.
- **Key config/symbols:** 44.1 kHz stereo; shifted-signal checksums.
- **Dependencies/integration:** Tests offset addition and limiter behavior.
- **Risks/study notes:** Clipping/limit code path sensitive to integer boundaries.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-decimate`
- **Purpose:** `decimate` video frame-drop reference.
- **Key config/symbols:** 24 fps output with long checksum sequence.
- **Dependencies/integration:** Validates duplicate-frame detection and cadence removal.
- **Risks/study notes:** Metric threshold tweaks can alter many kept/dropped frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-delogo`
- **Purpose:** Reference for `delogo`.
- **Key config/symbols:** 109 frames, `352x240`, custom tb `32768/982057`.
- **Dependencies/integration:** Confirms masked region reconstruction/interpolation.
- **Risks/study notes:** Boundary/feathering algorithm changes highly visible.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-drawbox`
- **Purpose:** `drawbox` overlay reference.
- **Key config/symbols:** 50 frames `352x288`, per-frame checksum evolution.
- **Dependencies/integration:** Tests rectangle draw logic and alpha blending.
- **Risks/study notes:** Coordinate rounding and color premultiplication are common issues.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-drawvg-interpreter`
- **Purpose:** Interpreter/parser self-test output for `drawvg` scripting.
- **Key config/symbols:** Logs command replay, expression eval traces, and expected parse errors (`-22`), plus proc/arg limit checks.
- **Dependencies/integration:** Validates grammar, semantic checks, and Cairo command translation.
- **Risks/study notes:** This is behavioral-log based; message wording changes can break ref even if functionally similar.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-drawvg-video`
- **Purpose:** Digest reference for full drawvg video rendering.
- **Key config/symbols:** Single hash line.
- **Dependencies/integration:** End-to-end drawvg rendering sentinel.
- **Risks/study notes:** Coarse output; pair with interpreter log for debugging.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-earwax`
- **Purpose:** `earwax` stereo widening effect reference.
- **Key config/symbols:** 44.1 kHz stereo, 20 packets.
- **Dependencies/integration:** Tests crossfeed/widening matrix effect.
- **Risks/study notes:** Channel coupling or coefficient changes impact hashes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-edgedetect`
- **Purpose:** Digest sentinel for `edgedetect`.
- **Key config/symbols:** Single named checksum.
- **Dependencies/integration:** Quick regression check for edge operator.
- **Risks/study notes:** No granular diagnostics.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-edgedetect-colormix`
- **Purpose:** `edgedetect` with color-mix option digest reference.
- **Key config/symbols:** Single checksum distinct from base edgedetect.
- **Dependencies/integration:** Covers alternate post-processing mode.
- **Risks/study notes:** Option default changes can invalidate both refs.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-ep2x`
- **Purpose:** `epx/ep2x` pixel-art scale filter reference.
- **Key config/symbols:** Output geometry `382x574`, 2 frames.
- **Dependencies/integration:** Validates edge-preserving 2x upscaler behavior.
- **Risks/study notes:** Neighbor-rule tweaks cause immediate hash drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-ep3x`
- **Purpose:** `ep3x` scale filter reference.
- **Key config/symbols:** Output `573x861`, 2 frames.
- **Dependencies/integration:** Tests 3x variant logic.
- **Risks/study notes:** Shares algorithmic risks with `ep2x`.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-extrastereo`
- **Purpose:** `extrastereo` reference.
- **Key config/symbols:** 44.1 kHz stereo table.
- **Dependencies/integration:** Validates stereo enhancement matrix.
- **Risks/study notes:** Coefficient or clipping behavior changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fade`
- **Purpose:** Video `fade` filter reference.
- **Key config/symbols:** 50 frames; repeated black/constant hash at head/tail, transitional hashes in middle.
- **Dependencies/integration:** Ensures fade-in/out timing and alpha application.
- **Risks/study notes:** Frame index boundaries are key assertions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-feedback-hflip`
- **Purpose:** `feedback` + horizontal flip chain reference.
- **Key config/symbols:** 25 frames at `320x240`.
- **Dependencies/integration:** Tests feedback buffer plus geometric transform.
- **Risks/study notes:** State-feedback ordering bugs can compound quickly.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-feedback-yadif`
- **Purpose:** `feedback` combined with `yadif` reference.
- **Key config/symbols:** 30-ish frames at SD interlaced geometry/timebase.
- **Dependencies/integration:** Covers interaction between temporal filter and deinterlacing.
- **Risks/study notes:** Field order and feedback temporal state are coupled risks.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fieldorder`
- **Purpose:** `fieldorder` filter reference.
- **Key config/symbols:** Video tb `2/25`, 25 frames with transformed checksums.
- **Dependencies/integration:** Verifies field dominance reordering.
- **Risks/study notes:** Interlaced assumptions and parity metadata handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-formats`
- **Purpose:** Text reference for channel layout formatting/parsing utilities.
- **Key config/symbols:** Large list of named layouts plus `ff_parse_channel_layout(...)` expected return codes.
- **Dependencies/integration:** Tests libavutil channel layout tables and parser semantics.
- **Risks/study notes:** API/layout taxonomy updates can require broad ref updates.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fps`
- **Purpose:** Generic `fps` filter reference (many duplicated/dropped frames).
- **Key config/symbols:** tb `1/30`, repeated checksums indicate frame hold/duplication decisions.
- **Dependencies/integration:** Validates resampling cadence logic.
- **Risks/study notes:** Rounding mode and start-time policy strongly affect output.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fps-cfr`
- **Purpose:** CFR-specific `fps` reference.
- **Key config/symbols:** Similar sequence to `filter-fps` for this fixture.
- **Dependencies/integration:** Confirms constant-frame-rate enforcement path.
- **Risks/study notes:** Compare with non-CFR and round-up/down variants for triage.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fps-down`
- **Purpose:** Downsampling frame-rate reference.
- **Key config/symbols:** tb `1/3`, 11 selected frames.
- **Dependencies/integration:** Tests frame dropping when output fps < input fps.
- **Risks/study notes:** Boundary frame choice at EOF/start is critical.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fps-down-eof-pass`
- **Purpose:** Downsample with EOF pass-through policy reference.
- **Key config/symbols:** Same visible output as `fps-down` in this fixture.
- **Dependencies/integration:** Covers EOF policy branch.
- **Risks/study notes:** Differences may only appear with other source durations.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fps-down-round-down`
- **Purpose:** Downsample using round-down policy.
- **Key config/symbols:** 10-frame output with shifted selection set.
- **Dependencies/integration:** Validates timestamp rounding mode.
- **Risks/study notes:** Good differential against round-up variant.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fps-down-round-up`
- **Purpose:** Downsample using round-up policy.
- **Key config/symbols:** 11 frames, includes additional early/late picks vs round-down.
- **Dependencies/integration:** Exercises alternate rounding branch.
- **Risks/study notes:** Off-by-one around interval boundaries.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fps-start-drop`
- **Purpose:** `fps` start policy = drop.
- **Key config/symbols:** Starts at source frame index 5; no backfill.
- **Dependencies/integration:** Validates initial-gap handling by dropping.
- **Risks/study notes:** Start-time alignment with timestamps is fragile.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fps-start-fill`
- **Purpose:** `fps` start policy = fill.
- **Key config/symbols:** Starts at frame 5 with duplicated fill frames.
- **Dependencies/integration:** Tests initial frame duplication/backfill logic.
- **Risks/study notes:** Fill policy easily regresses with timestamp normalization.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fps-up`
- **Purpose:** Upsampling frame-rate reference.
- **Key config/symbols:** tb `1/7`, duplicated source frames in known cadence.
- **Dependencies/integration:** Validates frame duplication for higher output fps.
- **Risks/study notes:** Dup cadence and rounding policy interplay.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fps-up-round-down`
- **Purpose:** Upsample with round-down policy.
- **Key config/symbols:** Similar cadence but duplication positions differ from default/up-round-up.
- **Dependencies/integration:** Covers specific rounding mode branch.
- **Risks/study notes:** Compare adjacent variants to isolate rounding bug.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-fps-up-round-up`
- **Purpose:** Upsample with round-up policy.
- **Key config/symbols:** Early extra duplication of first frame vs round-down.
- **Dependencies/integration:** Ensures opposite rounding semantics.
- **Risks/study notes:** First few frames are most diagnostic.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-framepack-columns`
- **Purpose:** `framepack` columns layout reference.
- **Key config/symbols:** Output dims `704x288`; 15 frames.
- **Dependencies/integration:** Tests stereo frame packing in column arrangement.
- **Risks/study notes:** Dimension math/layout offsets are key.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-framepack-frameseq`
- **Purpose:** `framepack` frame-sequential mode reference.
- **Key config/symbols:** tb `1/50`; alternating duplicated hashes per logical eye frame.
- **Dependencies/integration:** Validates temporal interleave of stereo views.
- **Risks/study notes:** Frame order mistakes show as swapped repetition pattern.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-framepack-lines`
- **Purpose:** `framepack` lines-interleave reference.
- **Key config/symbols:** Output dims `352x576`.
- **Dependencies/integration:** Tests scanline interleaving mode.
- **Risks/study notes:** Off-by-one line parity errors are common.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-framepack-sbs`
- **Purpose:** `framepack` side-by-side reference.
- **Key config/symbols:** Output `704x288`; hashes differ from columns/tab variants.
- **Dependencies/integration:** Validates horizontal stereo packing.
- **Risks/study notes:** SAR/aspect implications may matter downstream.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-framepack-tab`
- **Purpose:** `framepack` top-and-bottom reference.
- **Key config/symbols:** Output `352x576`.
- **Dependencies/integration:** Validates vertical stereo packing.
- **Risks/study notes:** Eye order/top-bottom convention must stay stable.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-framerate-12bit-down`
- **Purpose:** `framerate` interpolation/down-conversion reference on 12-bit data.
- **Key config/symbols:** 50 fps tb, frame size `307200`, 50 output frames.
- **Dependencies/integration:** Covers high-bit-depth frame interpolation and conversion path.
- **Risks/study notes:** Bit-depth handling + interpolation kernel changes can cause widespread hash churn.



