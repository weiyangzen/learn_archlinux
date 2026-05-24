# Research: sources/multimedia/ffmpeg/tests/filtergraphs/alphamerge_alphaextract_yuv

Source group: `group-023641-103791c31f38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/filtergraphs/alphamerge_alphaextract_rgb`
- **Purpose:** Round-trip alpha handling in RGB pipeline.
- **Key symbols/config:** `format=bgra`, `split`, `alphaextract`, then recombine via `alphamerge`.
- **Dependencies/integration:** Video filters `format`, `split`, `alphaextract`, `alphamerge`; `sws_flags=+accurate_rnd+bitexact` for deterministic test output.
- **Risks/study notes:** Validates alpha-plane preservation across extract/merge stages; useful for catching channel-order regressions.

### `sources/multimedia/ffmpeg/tests/filtergraphs/alphamerge_alphaextract_yuv`
- **Purpose:** Same alpha extract/merge validation but starting from YUV.
- **Key symbols/config:** `format=yuv420p` before `split -> alphaextract -> alphamerge`.
- **Dependencies/integration:** Same core filters as RGB variant, with YUV pixel-format path.
- **Risks/study notes:** Helps detect differences between RGB and YUV alpha semantics/conversion paths.

### `sources/multimedia/ffmpeg/tests/filtergraphs/anequalizer`
- **Purpose:** Exercise `anequalizer` parameter parsing and extreme gain behavior.
- **Key symbols/config:** `c0 f=200 w=200 g=-80 t=1` (channel 0, narrowband EQ setup with heavy attenuation).
- **Dependencies/integration:** Audio filter `anequalizer`.
- **Risks/study notes:** Extreme negative gain can expose numeric stability/clamping issues.

### `sources/multimedia/ffmpeg/tests/filtergraphs/channelmap_one_int`
- **Purpose:** Validate integer-index channel remapping.
- **Key symbols/config:** `map=1|2|0|5|3|4:channel_layout=5.1`.
- **Dependencies/integration:** `channelmap` with explicit output layout.
- **Risks/study notes:** Good regression target for index-based reorder correctness.

### `sources/multimedia/ffmpeg/tests/filtergraphs/channelmap_one_str`
- **Purpose:** Validate named-channel remapping syntax.
- **Key symbols/config:** `map=FR|FL:channel_layout=stereo` (left/right swap).
- **Dependencies/integration:** `channelmap` symbolic channel labels.
- **Risks/study notes:** Catches parser/label-resolution bugs distinct from integer mapping.

### `sources/multimedia/ffmpeg/tests/filtergraphs/colorkey`
- **Purpose:** Test chroma keying and compositing flow.
- **Key symbols/config:** `[1]colorkey=black:0.2:0.5` then overlay onto `[0]` at `10:main_h-overlay_h-10`.
- **Dependencies/integration:** `colorkey` + `overlay`; deterministic `sws_flags`.
- **Risks/study notes:** Sensitive to color-threshold interpretation and alpha blending behavior.

### `sources/multimedia/ffmpeg/tests/filtergraphs/compand`
- **Purpose:** Validate dynamic-range compander curve parsing/application.
- **Key symbols/config:** `points=-80/-80|-9/-9|0/-5.3|20/2.9`.
- **Dependencies/integration:** `compand` audio filter.
- **Risks/study notes:** Piecewise transfer curves are common parser and interpolation regression points.

### `sources/multimedia/ffmpeg/tests/filtergraphs/concat`
- **Purpose:** Test A/V segment concatenation with matching nominal frame rates.
- **Key symbols/config:** Three `testsrc` + three `sine`; `concat=v=1:a=1:n=3`.
- **Dependencies/integration:** Sources (`testsrc`, `sine`) and `concat`.
- **Risks/study notes:** Verifies segment boundary handling for both audio and video streams.

### `sources/multimedia/ffmpeg/tests/filtergraphs/concat-vfr`
- **Purpose:** Concat test with differing per-segment video rates (VFR-like stress).
- **Key symbols/config:** `testsrc` at `r=5`, `r=15`, `r=8`; same `concat=v=1:a=1:n=3`.
- **Dependencies/integration:** Same as `concat`, but timestamp/rate variability path.
- **Risks/study notes:** Targets PTS continuity and rate-transition behavior in concat.

### `sources/multimedia/ffmpeg/tests/filtergraphs/crazychannels`
- **Purpose:** Stress-test very high channel-count audio graph, mapping, and split logic.
- **Key symbols/config:** 66 sine inputs (`0x42`), `join=inputs=0x42:channel_layout=ambisonic 7+stereo`, `atrim=end_sample=1024`, huge `channelmap`, then `channelsplit`.
- **Dependencies/integration:** `sine`, `join`, `atrim`, `channelmap`, `channelsplit`; complex channel-layout naming.
- **Risks/study notes:** High risk area for parser limits, channel index off-by-one, layout-name resolution, and performance edge cases.

### `sources/multimedia/ffmpeg/tests/filtergraphs/custom_rematrix`
- **Purpose:** Exercise custom channel reorder + downmix/rematrix path.
- **Key symbols/config:** `aresample,channelmap=...:8 channels (...),aresample,aformat=cl=stereo[OUT]`.
- **Dependencies/integration:** `aresample`, `channelmap`, `aformat` (libswresample-heavy path).
- **Risks/study notes:** Useful for catching rematrix coefficient/layout negotiation regressions.

### `sources/multimedia/ffmpeg/tests/filtergraphs/firequalizer`
- **Purpose:** Broad coverage of `firequalizer` options and expression modes.
- **Key symbols/config:** Multiple `firequalizer` stages (`fft2`, `gain`, `gain_entry`, `multi`, `zero_phase`, `wfunc=nuttall`), followed by `volume` and `atrim`.
- **Dependencies/integration:** `firequalizer`, expression parser, FFT path, multichannel logic.
- **Risks/study notes:** Complex expression and multi-stage setup is good for parser/state carryover bugs.

### `sources/multimedia/ffmpeg/tests/filtergraphs/gradfun`
- **Purpose:** Test debanding filter with conditional enable.
- **Key symbols/config:** `format=gray`, `perms=random`, `gradfun=10:8:enable='not(between(n,5,10))'`.
- **Dependencies/integration:** `gradfun` plus frame index expression evaluation.
- **Risks/study notes:** Conditional activation checks frame-number gating and state transitions.

### `sources/multimedia/ffmpeg/tests/filtergraphs/hqdn3d`
- **Purpose:** Test denoiser enable/disable over time.
- **Key symbols/config:** `perms=random, hqdn3d=enable='not(between(t,5,6))'`.
- **Dependencies/integration:** `hqdn3d` with timestamp-based expression.
- **Risks/study notes:** Temporal expression gating can expose timing and state re-entry issues.

### `sources/multimedia/ffmpeg/tests/filtergraphs/hstack`
- **Purpose:** Minimal smoke test for horizontal stacking.
- **Key symbols/config:** `hstack` with defaults.
- **Dependencies/integration:** `hstack` filter negotiation/default behavior.
- **Risks/study notes:** Good baseline for auto-format and dimension matching assumptions.

### `sources/multimedia/ffmpeg/tests/filtergraphs/iamf_5_1_4`
- **Purpose:** Extract channel groups for IAMF-style 5.1.4 bed components.
- **Key symbols/config:** Multiple `channelmap` outputs: `FRONT`, `SIDE`, `CENTER`, `LFE`, `TOP_FRONT`, `TOP_BACK`.
- **Dependencies/integration:** `channelmap`; likely fed to IAMF packaging tests downstream.
- **Risks/study notes:** Mapping correctness is critical for object/bed spatial semantics.

### `sources/multimedia/ffmpeg/tests/filtergraphs/iamf_7_1_4`
- **Purpose:** Channel extraction for IAMF-style 7.1.4 layout pieces.
- **Key symbols/config:** `FRONT`, `BACK`, `CENTER`, `LFE`, `SIDE`, `TOP_FRONT`, `TOP_BACK`.
- **Dependencies/integration:** `channelmap` with expanded base bed channels.
- **Risks/study notes:** Distinguishing `BACK` vs `SIDE` mappings is a common regression point.

### `sources/multimedia/ffmpeg/tests/filtergraphs/iamf_9_1_6`
- **Purpose:** Build many named stems for larger IAMF-style scene configurations.
- **Key symbols/config:** Outputs include `FRONT`, `BACK`, `CENTER`, `LFE`, `FRONT_CENTER`, `SIDE`, `TOP_FRONT`, `TOP_BACK`, `TOP_SIDE`, `STEREO`; some reuse same source indices.
- **Dependencies/integration:** `channelmap` repeated branching.
- **Risks/study notes:** Reused mappings likely intentional for descriptor/stem wiring tests; easy place for label-routing mistakes.

### `sources/multimedia/ffmpeg/tests/filtergraphs/iamf_ambisonic_1`
- **Purpose:** Split first-order ambisonic-like channels into mono stems.
- **Key symbols/config:** Four `channelmap=...:mono` outputs `MONO0..MONO3`.
- **Dependencies/integration:** `channelmap` mono extraction path.
- **Risks/study notes:** Basic sanity check for per-channel stem extraction in ambisonic workflows.

### `sources/multimedia/ffmpeg/tests/filtergraphs/lavr_mix_output_zero`
- **Purpose:** Exercise libavresample/libswresample mix behavior when converting unusual layout to `3.0`.
- **Key symbols/config:** `channelmap=channel_layout=FL|FR|LFE|BC` then `aformat=channel_layouts=3.0`.
- **Dependencies/integration:** `atrim`, `channelmap`, `aformat` (mix/downmix negotiation).
- **Risks/study notes:** Targets edge behavior where expected output channels may require zero-fill or rematrix defaults.

### `sources/multimedia/ffmpeg/tests/filtergraphs/mergeplanes`
- **Purpose:** Validate `mergeplanes` invocation and output format negotiation.
- **Key symbols/config:** `format=yuv420p,mergeplanes=0:yuv444p`.
- **Dependencies/integration:** `mergeplanes` + pixel-format conversion path.
- **Risks/study notes:** Plane-map argument compactness can hide parser ambiguity; verify expected plane sourcing rules.

### `sources/multimedia/ffmpeg/tests/filtergraphs/mov-channel-description`
- **Purpose:** Generate isolated single-channel outputs for MOV channel-description testing.
- **Key symbols/config:** `pan` to `FL/FR/FC/LFE/BL/BR/DL/DR` as separate outputs.
- **Dependencies/integration:** `pan` filter and channel-label metadata expectations in MOV workflows.
- **Risks/study notes:** Helps detect channel label metadata drift vs actual sample routing.

### `sources/multimedia/ffmpeg/tests/filtergraphs/mov-mp4-pcm`
- **Purpose:** Build PCM outputs across several layout sizes for MOV/MP4 testing.
- **Key symbols/config:** `pan` to `mono`, `stereo`, `2.1`, `5.1`, `7.1`, all duplicating `c0`.
- **Dependencies/integration:** `pan` + muxing tests for layout/channel count signaling.
- **Risks/study notes:** Ensures container/channel-layout descriptors are validated independently from content diversity.

### `sources/multimedia/ffmpeg/tests/filtergraphs/overlay`
- **Purpose:** Basic overlay composition test.
- **Key symbols/config:** `[1:v] scale=50:50`, then `[0:v][over] overlay=20:20`.
- **Dependencies/integration:** `scale`, `overlay`; deterministic `sws_flags`.
- **Risks/study notes:** Baseline for coordinate placement and alpha/composition correctness.

### `sources/multimedia/ffmpeg/tests/filtergraphs/overlay-dvdsub-2397`
- **Purpose:** Overlay subtitle stream onto video.
- **Key symbols/config:** `[0:v][0:s:1]overlay`.
- **Dependencies/integration:** `overlay` handling bitmap subtitle input (`dvdsub`) and video.
- **Risks/study notes:** Mixed stream-type negotiation (video + subtitle) is a frequent failure surface.

### `sources/multimedia/ffmpeg/tests/filtergraphs/overlay_nv12`
- **Purpose:** Overlay in NV12-related workflow with explicit format handling.
- **Key symbols/config:** Split, prep overlay with `scale+pad`, main to `format=nv12`, `overlay ... format=yuv420`, final `format=yuv420p`.
- **Dependencies/integration:** `split`, `scale`, `pad`, `format`, `overlay`.
- **Risks/study notes:** Semiplanar/chroma-layout conversions can cause subtle chroma or alignment regressions.

### `sources/multimedia/ffmpeg/tests/filtergraphs/overlay_nv21`
- **Purpose:** Same as NV12 case but NV21 main path.
- **Key symbols/config:** Main forced to `format=nv21`; overlay output normalized similarly.
- **Dependencies/integration:** Same filter chain as NV12 variant.
- **Risks/study notes:** Distinguishes UV order handling (NV12 vs NV21).

### `sources/multimedia/ffmpeg/tests/filtergraphs/overlay_rgb`
- **Purpose:** Test overlay with RGB compositing output mode.
- **Key symbols/config:** `overlay=240:16:format=rgb`.
- **Dependencies/integration:** `split`, `scale`, `pad`, `overlay`.
- **Risks/study notes:** Catches color-space/path differences versus YUV overlay modes.

### `sources/multimedia/ffmpeg/tests/filtergraphs/overlay_yuv420`
- **Purpose:** Overlay test targeting `yuv420` mode.
- **Key symbols/config:** `overlay=240:16:format=yuv420`.
- **Dependencies/integration:** Standard split/scale/pad/overlay chain.
- **Risks/study notes:** Useful baseline for the most common planar 4:2:0 path.

### `sources/multimedia/ffmpeg/tests/filtergraphs/overlay_yuv420p10`
- **Purpose:** High bit-depth (10-bit 4:2:0) overlay path test.
- **Key symbols/config:** Both branches forced `yuv420p10`; overlay `format=yuv420p10`.
- **Dependencies/integration:** Bit-depth-aware `format` negotiation + `overlay`.
- **Risks/study notes:** Verifies precision-preserving composition and avoids silent 8-bit fallback.

### `sources/multimedia/ffmpeg/tests/filtergraphs/overlay_yuv422`
- **Purpose:** Overlay test in `yuv422` output mode.
- **Key symbols/config:** `overlay=240:16:format=yuv422`.
- **Dependencies/integration:** Standard overlay preparation chain.
- **Risks/study notes:** Tests horizontal chroma subsampling behavior in compositor.

### `sources/multimedia/ffmpeg/tests/filtergraphs/overlay_yuv422p10`
- **Purpose:** 10-bit overlay path with requested `yuv422p10` output.
- **Key symbols/config:** Inputs prepared as `yuv420p10`; overlay requested `format=yuv422p10`.
- **Dependencies/integration:** Format conversion + overlay in higher bit depth.
- **Risks/study notes:** Cross-subsampling + bit-depth transitions are high-risk for chroma precision issues.

### `sources/multimedia/ffmpeg/tests/filtergraphs/overlay_yuv444`
- **Purpose:** Overlay in full-chroma YUV mode.
- **Key symbols/config:** `overlay=240:16:format=yuv444`.
- **Dependencies/integration:** Standard overlay chain with 4:4:4 output request.
- **Risks/study notes:** Validates upsample/composition correctness when no chroma subsampling remains.

### `sources/multimedia/ffmpeg/tests/filtergraphs/overlay_yuv444p10`
- **Purpose:** 10-bit full-chroma overlay test.
- **Key symbols/config:** Branches to `yuv444p10`, overlay `format=yuv444p10`.
- **Dependencies/integration:** High bit-depth + full chroma overlay negotiation.
- **Risks/study notes:** Strong regression detector for precision and format propagation.

### `sources/multimedia/ffmpeg/tests/filtergraphs/scale2ref_keep_aspect`
- **Purpose:** Test reference-aware scaling with aspect preservation expressions.
- **Key symbols/config:** Two `testsrc` streams; `[main][ref] scale=rw/4:ow/dar`.
- **Dependencies/integration:** `scale` in two-input/reference-variable mode (`rw`, `ow`, `dar`).
- **Risks/study notes:** Expression-variable resolution/order is fragile; good parser/evaluator coverage.

### `sources/multimedia/ffmpeg/tests/filtergraphs/scalenorm`
- **Purpose:** Normalize varying frame sizes after unsafe concat.
- **Key symbols/config:** Two differently sized `testsrc`; `concat=unsafe=1`, then `scale=flags=+accurate_rnd+bitexact`.
- **Dependencies/integration:** `concat` dynamic-size path + `scale` reconfiguration behavior.
- **Risks/study notes:** Targets scaler reinit and deterministic output under size changes.

### `sources/multimedia/ffmpeg/tests/filtergraphs/select-alternate`
- **Purpose:** Frame-selection expression sanity check.
- **Key symbols/config:** `select=not(mod(n\,2))` (keep even frames).
- **Dependencies/integration:** `select` expression parser and frame index variable `n`.
- **Risks/study notes:** Escaping (`\,`) and boolean math are common syntax pitfalls.

### `sources/multimedia/ffmpeg/tests/filtergraphs/select-buffering`
- **Purpose:** Test multi-output select with classed routing over time.
- **Key symbols/config:** `select=n=3:e='lt(t,10)+gte(t,10)*lt(t,20)*2+gte(t,20)*3'[o1][o2][o3]`.
- **Dependencies/integration:** `select` buffering/routing to 3 outputs, timestamp-based expression.
- **Risks/study notes:** Good coverage for output index calculation and buffering behavior.

### `sources/multimedia/ffmpeg/tests/filtergraphs/setpts`
- **Purpose:** Validate timestamp-base and PTS rewrite logic.
- **Key symbols/config:** `settb=1/1000`, `setpts=1/(35*TB)*(N + 0.05*sin(...)):strip_fps=1`.
- **Dependencies/integration:** `settb`, `setpts`, expression engine (`N`, `TB`, `PI`, `sin`).
- **Risks/study notes:** Nonlinear/jittered PTS generation stresses downstream timing assumptions.

### `sources/multimedia/ffmpeg/tests/filtergraphs/vstack`
- **Purpose:** Minimal smoke test for vertical stacking.
- **Key symbols/config:** `vstack` with defaults.
- **Dependencies/integration:** `vstack` filter default negotiation.
- **Risks/study notes:** Complements `hstack` baseline for dimension/layout handling.

