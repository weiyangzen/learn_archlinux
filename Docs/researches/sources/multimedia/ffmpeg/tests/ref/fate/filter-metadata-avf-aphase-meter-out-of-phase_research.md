# Research: sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-avf-aphase-meter-out-of-phase

Source group: `group-023650-6f706c391354`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-framerate-12bit-up`
- **Purpose:** Golden reference for `framerate` upsampling on a 12-bit path.
- **Key config/symbols:** `#tb 1/60`, `320x240`, `rawvideo`, constant `size=307200`, per-frame CRC list for 60 frames.
- **Dependencies/integration:** Used by FATE ref-compare (likely framemd5-like) to validate deterministic output.
- **Risks:** Sensitive to pixel-format math, dithering, SIMD path changes, and rounding differences.
- **Study notes:** Sequential PTS and unique CRCs indicate synthesized/interpolated frames rather than pure duplication.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-framerate-down`
- **Purpose:** Reference for `framerate` down-conversion behavior.
- **Key config/symbols:** `#tb 1/1`, single output frame, `320x240`, `size=115200`.
- **Dependencies/integration:** Sanity guard for aggressive frame-rate reduction path.
- **Risks:** Very low coverage (single frame) may miss temporal edge bugs.
- **Study notes:** Good smoke test; weak for cadence/scene-change behavior.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-framerate-up`
- **Purpose:** Reference for non-12bit `framerate` up-conversion.
- **Key config/symbols:** `#tb 1/10`, 10 frames, `320x240`, `size=115200`.
- **Dependencies/integration:** Regression anchor for interpolated frame generation.
- **Risks:** Algorithm tweaks can shift many CRCs at once.
- **Study notes:** First frame checksum matches downsample case, then generated sequence diverges.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-frei0r-filter`
- **Purpose:** Validate frei0r effect filter output.
- **Key config/symbols:** `#tb 1/1`, 5 frames, `320x240`, `size=307200`.
- **Dependencies/integration:** Requires frei0r integration path in lavfi test environment.
- **Risks:** External plugin ABI/version differences can break determinism.
- **Study notes:** Short deterministic checksum sequence; useful for plugin wiring correctness.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-frei0r-filter-unaligned`
- **Purpose:** Validate frei0r filter with unaligned frame width.
- **Key config/symbols:** `328x240`, `size=314880` (unaligned stride stress).
- **Dependencies/integration:** Same as frei0r filter tests plus memory alignment edge path.
- **Risks:** SIMD/alignment assumptions are common failure points.
- **Study notes:** Pairs well with aligned variant to catch stride bugs.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-frei0r-source`
- **Purpose:** Validate frei0r source generator behavior.
- **Key config/symbols:** `#tb 1/5`, `200x200`, identical CRC repeated for frames 0–4.
- **Dependencies/integration:** frei0r source plugin path in lavfi.
- **Risks:** Plugin state/timing changes could make frames non-constant.
- **Study notes:** Repeated checksum implies expected static output.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-fsync-down`
- **Purpose:** Reference for `fsync` down-rate operation.
- **Key config/symbols:** `#tb 1/7`, 7 frames, `320x240`.
- **Dependencies/integration:** Validates frame sync cadence mapping.
- **Risks:** Timebase rounding/regression across mux/filter timing code.
- **Study notes:** Unique CRC per output frame suggests sampling/picking strategy.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-fsync-up`
- **Purpose:** Reference for `fsync` up-rate operation.
- **Key config/symbols:** `#tb 1/57`, many repeated adjacent CRCs (frame duplication cadence).
- **Dependencies/integration:** Exercises fsync temporal expansion path.
- **Risks:** Small timing changes alter duplication pattern and many checksums.
- **Study notes:** Clear multi-repeat cadence; good for sync math validation.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-gradfun`
- **Purpose:** Validate `gradfun` debanding filter output on larger clip.
- **Key config/symbols:** `352x288`, `#tb 1/25`, 50 frames.
- **Dependencies/integration:** lavfi gradfun implementation determinism.
- **Risks:** CPU-specific optimizations may alter output subtly.
- **Study notes:** Dense per-frame CRC stream gives strong regression coverage.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-gradfun-sample`
- **Purpose:** Sample-level gradfun validation on smaller stream.
- **Key config/symbols:** `320x240`, `#tb 1/10`, 20 frames, `size=76800`.
- **Dependencies/integration:** Companion to full gradfun test, likely faster smoke case.
- **Risks:** Lower coverage than full test.
- **Study notes:** Useful for quick detection of obvious algorithm drift.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-histogram-levels`
- **Purpose:** Validate histogram filter (`levels` mode) rendering output.
- **Key config/symbols:** Output dims `256x636`, `#tb 1/25`, 50 frames.
- **Dependencies/integration:** histogram visualization filter path.
- **Risks:** Rendering/layout changes or color math tweaks break CRC.
- **Study notes:** Non-source-like dimensions confirm composited analysis overlay output.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hls`
- **Purpose:** Reference for `hls` audio filter output (not HTTP packaging).
- **Key config/symbols:** Audio `pcm_s16le`, mono, `44100 Hz`, frame size `1152` samples, long sequence.
- **Dependencies/integration:** Audio filter math + metadata/timebase handling in lavfi.
- **Risks:** Floating-point/SIMD changes can perturb long CRC sequence.
- **Study notes:** Very long ref gives high confidence on temporal stability.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hls-append`
- **Purpose:** Validate append/concatenation behavior for the same `hls` audio output.
- **Key config/symbols:** Same payload CRC pattern as `filter-hls`, but PTS jumps by `26496`.
- **Dependencies/integration:** Timestamp offset logic in append pipeline.
- **Risks:** PTS-step logic regressions may pass payload CRC but fail timeline correctness.
- **Study notes:** Strong timing-focused companion to `filter-hls`.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hq2x`
- **Purpose:** Validate `hq2x` upscaler output.
- **Key config/symbols:** `382x574`, `#tb 1/25`, 2 frames.
- **Dependencies/integration:** hq2x scaler kernel implementation.
- **Risks:** Very small sample count; temporal issues under-covered.
- **Study notes:** Primarily functional checksum lock for upscale math.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hq3x`
- **Purpose:** Validate `hq3x` upscaler output.
- **Key config/symbols:** `573x861`, 2 frames.
- **Dependencies/integration:** hq3x scaling path.
- **Risks:** Same low temporal coverage caveat as hq2x.
- **Study notes:** Dimension scaling factor matches 3x behavior.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hq4x`
- **Purpose:** Validate `hq4x` upscaler output.
- **Key config/symbols:** `764x1148`, 2 frames.
- **Dependencies/integration:** hq4x scaler path.
- **Risks:** Limited frame count; mainly kernel correctness test.
- **Study notes:** Completes hq2x/3x/4x matrix.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hqdn3d`
- **Purpose:** Validate `hqdn3d` denoiser on full sequence.
- **Key config/symbols:** `352x288`, `#tb 1/25`, 50 frames.
- **Dependencies/integration:** spatiotemporal denoise algorithm stability.
- **Risks:** Noise-model or precision updates change many frame CRCs.
- **Study notes:** Good long-run temporal behavior coverage.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hqdn3d-sample`
- **Purpose:** Sample clip validation for `hqdn3d`.
- **Key config/symbols:** `320x240`, `#tb 1/9`, 73 frames.
- **Dependencies/integration:** Faster/lighter regression companion.
- **Risks:** Different source profile may miss some edge conditions.
- **Study notes:** Still substantial frame count for temporal denoise drift detection.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hstack`
- **Purpose:** Validate horizontal stacking filter output.
- **Key config/symbols:** `704x288`, `#tb 1/25`, 50 frames.
- **Dependencies/integration:** frame geometry/composition pipeline.
- **Risks:** Format conversion or alignment changes can alter checksums.
- **Study notes:** Width doubling pattern matches expected side-by-side composition.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hue1`
- **Purpose:** Digest-only reference for a `hue` test variant.
- **Key config/symbols:** `hue1 <md5>`.
- **Dependencies/integration:** FATE compares final artifact hash, not per-frame stream.
- **Risks:** Low observability; no frame-level debugging from this file alone.
- **Study notes:** Likely paired with command spec elsewhere in FATE makefiles.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hue2`
- **Purpose:** Digest-only reference for second `hue` variant.
- **Key config/symbols:** `hue2 <md5>`.
- **Dependencies/integration:** Same hash-based validation mechanism.
- **Risks:** Same limited diagnostics.
- **Study notes:** Useful as compact acceptance check.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hue3`
- **Purpose:** Digest-only reference for third `hue` variant.
- **Key config/symbols:** `hue3 <md5>`.
- **Dependencies/integration:** Hash compare in FATE harness.
- **Risks:** Coarse-grained failure signal.
- **Study notes:** Distinct hash indicates unique parameterization.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-hue4`
- **Purpose:** Digest-only reference for fourth `hue` variant.
- **Key config/symbols:** `hue4 <md5>`.
- **Dependencies/integration:** Final-output checksum gating.
- **Risks:** No intermediate trace data.
- **Study notes:** Completes hue test set.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-idet`
- **Purpose:** Validate `idet`-related filtered output stream.
- **Key config/symbols:** `352x432`, `#tb 1/25`, 25 frames.
- **Dependencies/integration:** interlace-detection path + downstream frame emission.
- **Risks:** Detection threshold/field logic tweaks can shift output.
- **Study notes:** Altered height suggests processing/analysis transform in graph.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-interlace`
- **Purpose:** Validate `interlace` filter output.
- **Key config/symbols:** `#tb 2/25` (half-rate style), `352x288`, 25 frames.
- **Dependencies/integration:** field weaving/timing behavior.
- **Risks:** Timebase and field-order regressions are likely failure modes.
- **Study notes:** Timebase change is key expected signature.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-interlace-complex`
- **Purpose:** Validate complex interlace graph variant.
- **Key config/symbols:** Same structural header as simple interlace but different CRC sequence.
- **Dependencies/integration:** interlace + extra filtergraph ops.
- **Risks:** Graph-order changes could break deterministic CRC.
- **Study notes:** Good paired test for simple vs composed behavior.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-lavd-life`
- **Purpose:** Validate lavfi source `life`.
- **Key config/symbols:** `40x40`, `#tb 1/5`, 10 frames, very small payload `4800`.
- **Dependencies/integration:** procedural source state evolution.
- **Risks:** RNG/seed/state update changes can alter all frames.
- **Study notes:** Compact but effective for source determinism.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-lavd-scalenorm`
- **Purpose:** Validate `scalenorm` source/filter output.
- **Key config/symbols:** `128x96`, `#tb 1/5`, 10 frames.
- **Dependencies/integration:** normalization/scaling routine in lavfi source domain.
- **Risks:** Numeric normalization tweaks may shift CRC slowly over frames.
- **Study notes:** First half has close CRC neighborhood, later frames diverge more.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-lavd-testsrc`
- **Purpose:** Validate `testsrc` source determinism over longer run.
- **Key config/symbols:** `320x240`, `#tb 1/7`, 70 frames.
- **Dependencies/integration:** synthetic source timing/color pattern generation.
- **Risks:** Timestamp, phase, or color math changes can cascade.
- **Study notes:** Strong baseline for many graph tests that use `testsrc`.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-mcdeint-fast`
- **Purpose:** Validate `mcdeint` in fast mode.
- **Key config/symbols:** `720x576`, `sar 16/15`, starts at PTS 9, 30 frames.
- **Dependencies/integration:** motion-compensated deinterlacer + selected speed preset.
- **Risks:** Motion search heuristics are highly implementation-sensitive.
- **Study notes:** PTS offset implies warm-up/priming before stable output.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-mcdeint-medium`
- **Purpose:** Validate `mcdeint` medium mode.
- **Key config/symbols:** Same stream envelope as fast mode; different CRC sequence from frame 10 onward.
- **Dependencies/integration:** preset-specific algorithm branch.
- **Risks:** Preset option parsing or branch routing bugs.
- **Study notes:** Direct compare with fast variant is useful for preset differentiation.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-median`
- **Purpose:** Digest-only reference for `median` filter test.
- **Key config/symbols:** `median <md5>`.
- **Dependencies/integration:** Output artifact hash compare.
- **Risks:** Limited debugging detail on mismatch.
- **Study notes:** Lightweight acceptance guard.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-mergeplanes`
- **Purpose:** Validate `mergeplanes` channel/plane recombination.
- **Key config/symbols:** `352x288`, `#tb 1/25`, `size=304128`, 50 frames.
- **Dependencies/integration:** planar format handling, plane mapping config.
- **Risks:** Plane order mistakes can silently produce plausible-looking but wrong output.
- **Study notes:** Good long-sequence checksum coverage for plane mapping stability.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-meta-4560-rotate0`
- **Purpose:** Mixed media metadata/reference test for a specific MOV asset (`rotate0`).
- **Key config/symbols:** Includes file hash+size, then dual streams: video `480x272@1/30` and audio mono `44100`.
- **Dependencies/integration:** demux/decode + metadata normalization + interleaved stream checksuming.
- **Risks:** Container metadata interpretation, stream interleaving, or codec defaults can drift.
- **Study notes:** Presence of audio zero CRC at initial packet is notable and likely expected.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-avf-aphase-meter-mono`
- **Purpose:** Validate metadata emission from `aphasemeter` on mono/in-phase input.
- **Key config/symbols:** `lavfi.aphasemeter.phase=1.000000` for all reported PTS.
- **Dependencies/integration:** filter metadata tagging path, not frame CRC.
- **Risks:** Tag naming/precision changes break ref despite equivalent behavior.
- **Study notes:** Constant +1 phase is expected for perfectly in-phase mono signal.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-avf-aphase-meter-out-of-phase`
- **Purpose:** Validate `aphasemeter` metadata on out-of-phase signal.
- **Key config/symbols:** `lavfi.aphasemeter.phase=-1.000000`.
- **Dependencies/integration:** same metadata export mechanism as mono case.
- **Risks:** Sampling window or sign convention changes can flip outcomes.
- **Study notes:** Clean sign inversion from mono test confirms discriminator behavior.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-cropdetect`
- **Purpose:** Validate `cropdetect` metadata on mostly stable content.
- **Key config/symbols:** Repeated tags: `w=720 h=352 x=0 y=68`, `limit=0.094118`.
- **Dependencies/integration:** per-frame metadata emission and geometry rounding.
- **Risks:** Threshold/rounding changes alter suggested crop rectangle.
- **Study notes:** Early frames empty, then stable crop recommendation.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-cropdetect1`
- **Purpose:** Validate `cropdetect` on variable/complex scene.
- **Key config/symbols:** Crop boxes change across PTS (832x288, 864x304, 880x496, etc.).
- **Dependencies/integration:** dynamic detection logic.
- **Risks:** Scene-dependent instability; brittle against algorithm tuning.
- **Study notes:** Useful for verifying adaptation, not just steady-state output.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-cropdetect2`
- **Purpose:** Additional `cropdetect` scenario with different timebase/sizes.
- **Key config/symbols:** PTS step `512`; crop dimensions vary from ~1200x1088 to 784x896/912.
- **Dependencies/integration:** detection across differing content sections.
- **Risks:** High sensitivity to prefiltering and threshold defaults.
- **Study notes:** Captures abrupt geometry changes well.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-ebur128`
- **Purpose:** Validate long-form loudness metadata from `ebur128`.
- **Key config/symbols:** Tags `M`, `S`, `I`, `LRA`, `LRA.low/high` across long timeline.
- **Dependencies/integration:** loudness gating/integration state machine and metadata serialization.
- **Risks:** Floating-point and gating algorithm changes cause widespread drift.
- **Study notes:** Starts at silence floor, then converges and evolves; very high coverage for temporal loudness behavior.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-freezedetect`
- **Purpose:** Validate `freezedetect` event tags.
- **Key config/symbols:** Mostly `pts=N`, with event tags at freeze-end points (`freeze_start`, `freeze_end`, `freeze_duration=2`).
- **Dependencies/integration:** event detection + metadata injection timing.
- **Risks:** Threshold/window changes shift event frame boundaries.
- **Study notes:** Two freeze events detected in the sample.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-readvitc-def`
- **Purpose:** Validate `readvitc` default-threshold extraction.
- **Key config/symbols:** `found` toggles 0/1; decoded `tc_str` for middle frames only.
- **Dependencies/integration:** VITC decoder + metadata tags.
- **Risks:** Threshold/noise handling can cause false negatives.
- **Study notes:** Boundary frames not found, center frames decoded successfully.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-readvitc-thr`
- **Purpose:** Validate `readvitc` with threshold-tuned config.
- **Key config/symbols:** `found=1` for all 5 frames, sequential `tc_str`.
- **Dependencies/integration:** threshold parameter path in readvitc filter.
- **Risks:** Parameter default changes may collapse distinction vs `-def`.
- **Study notes:** Demonstrates improved detection sensitivity.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-scdet`
- **Purpose:** Validate scene-change detector (`scdet`) metadata.
- **Key config/symbols:** Tags `lavfi.scd.score`, `mafd`, and `time` at detected points.
- **Dependencies/integration:** scene-change algorithm and event thresholding.
- **Risks:** Minor math/tuning changes alter event set and scores.
- **Study notes:** Sparse event-only output; designed for trigger validation, not every-frame stats.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-scenedetect`
- **Purpose:** Validate legacy/alternate scene score metadata (`lavfi.scene_score`).
- **Key config/symbols:** Event PTS align with `scdet` set, scores in `[0,1]`.
- **Dependencies/integration:** scene score export path.
- **Risks:** Normalization changes can break exact numeric match.
- **Study notes:** Useful cross-check against `scdet` event timing.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-signalstats-yuv420p`
- **Purpose:** Validate `signalstats` metadata for 8-bit-like yuv420p sample.
- **Key config/symbols:** Constant luma/chroma stats (`Y=235`, `U/V=128`), bit-depth tags present.
- **Dependencies/integration:** stats computation + metadata key naming.
- **Risks:** Field naming/rounding changes can break reference.
- **Study notes:** Single-frame canonical baseline for metadata correctness.

### FILE: `sources/multimedia/ffmpeg/tests/ref/fate/filter-metadata-signalstats-yuv420p10`
- **Purpose:** Validate `signalstats` metadata for 10-bit yuv420p path.
- **Key config/symbols:** Scaled constants (`Y=943`, `U/V=514`), higher bit-depth tags.
- **Dependencies/integration:** high-bit-depth stats path.
- **Risks:** Bit-depth scaling regressions are common here.
- **Study notes:** Complements yuv420p test to ensure depth-aware correctness.

