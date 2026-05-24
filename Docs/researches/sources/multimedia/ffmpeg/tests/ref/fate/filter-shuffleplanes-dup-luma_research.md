# Research: sources/multimedia/ffmpeg/tests/ref/fate/filter-shuffleplanes-dup-luma

Source group: `group-023652-47e8ec183bc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-select`
- **Purpose:** Golden ref for `select` video filtering; keeps a sparse subset of frames.
- **Key config/symbols:** `#tb 1/25`, rawvideo `352x432`, output PTS sequence is non-contiguous (e.g., 1,5,7,...49).
- **Integration/risk/study:** Validates expression-based frame gating and PTS preservation; brittle to any change in selection expression semantics.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-select-alternate`
- **Purpose:** Alternate `select` behavior baseline (every other frame style output).
- **Key config/symbols:** `#tb 1/25`, `352x288`, even PTS sequence `0..48 step 2`.
- **Integration/risk/study:** Complements `filter-select`; catches regressions in parity/alternation logic.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-select-buffering`
- **Purpose:** Tests `select` with buffering/hold behavior on synthetic source.
- **Key config/symbols:** `320x240`, PTS `500..524`, identical checksum repeated.
- **Integration/risk/study:** Guards against queue/drain bugs where selected output should remain stable frame-to-frame.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-select-ffprobe`
- **Purpose:** ffprobe-side reference of packet timeline after selection pipeline.
- **Key config/symbols:** Packet PTS `0..24`, `pts_time` increments `0.04` (25 fps).
- **Integration/risk/study:** Verifies mux/probe-visible timing continuity, not just frame checksums.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-separatefields`
- **Purpose:** Baseline for `separatefields` deinterlacing primitive.
- **Key config/symbols:** `#tb 1/50`, height halved to `352x144`, many output frames (`0..99`).
- **Integration/risk/study:** Confirms field split doubles temporal rate; sensitive to parity/order mistakes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-setdar`
- **Purpose:** Digest-only validation for `setdar`.
- **Key config/symbols:** Single hash line `setdar 9903...`.
- **Integration/risk/study:** Fast integrity check; low observability (no per-frame diagnostics).

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-setpts`
- **Purpose:** Reference for `setpts` timestamp remapping.
- **Key config/symbols:** `#tb 1/1000`, same frame payload size but non-uniform PTS progression (`0..1399`).
- **Integration/risk/study:** Ensures timing transform correctness independent of pixel content.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-setsar`
- **Purpose:** Digest-only validation for `setsar`.
- **Key config/symbols:** Hash matches `setdar` test payload (`9903...`).
- **Integration/risk/study:** Confirms aspect metadata transform path; weak for debugging drift.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-showpalette`
- **Purpose:** Baseline for palette visualization filter over long sequence.
- **Key config/symbols:** `48x48`, many repeated CRC runs then transitions, `#tb 1/35`.
- **Integration/risk/study:** Checks palette stability/change detection behavior across timeline.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-shuffleframes`
- **Purpose:** Validates frame reordering (`shuffleframes`).
- **Key config/symbols:** PTS stays sequential while checksums reflect reordered source frames.
- **Integration/risk/study:** Detects ordering table regressions and off-by-one mapping errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-shuffleplanes-dup-luma`
- **Purpose:** Validates plane remap with luma duplication.
- **Key config/symbols:** Frame size jumps to `405504` (format/plane layout impact), `352x288`.
- **Integration/risk/study:** Covers per-plane routing logic and format negotiation side effects.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-shuffleplanes-swapuv`
- **Purpose:** Baseline for U/V chroma swap.
- **Key config/symbols:** Same geometry/size as source-like path, CRC differs every frame.
- **Integration/risk/study:** Guards color plane index regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-silenceremove`
- **Purpose:** Audio `silenceremove` behavior reference.
- **Key config/symbols:** `pcm_s16le`, mono, `44100 Hz`, variable packet durations near boundaries.
- **Integration/risk/study:** Confirms trimming boundaries and residual chunk sizing; sensitive to threshold/window tuning changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-smptebars`
- **Purpose:** Generator filter baseline (`smptebars`).
- **Key config/symbols:** `320x240`, `#tb 1/5`, constant checksum across frames.
- **Integration/risk/study:** Ensures deterministic pattern generation.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-smptehdbars`
- **Purpose:** HD bars generator baseline.
- **Key config/symbols:** Same geometry/timebase as above, doubled frame byte size (`230400`) due to pixel format.
- **Integration/risk/study:** Verifies HD color bar implementation and format defaults.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-spp`
- **Purpose:** Reference for `spp` postprocessing filter.
- **Key config/symbols:** Short output sequence (`PTS 1..5`), `352x288`.
- **Integration/risk/study:** Small sample catches gross algorithmic drift, not long-term artifacts.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-abr-ml`
- **Purpose:** Stereo3D layout conversion baseline (`abr` -> `ml`).
- **Key config/symbols:** Output `352x144`, `#tb 1/25`.
- **Integration/risk/study:** Checks one conversion edge in stereo mode graph.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-abr-mr`
- **Purpose:** Stereo3D conversion (`abr` -> `mr`).
- **Key config/symbols:** Same dims/timebase as prior, distinct CRC set.
- **Integration/risk/study:** Verifies right-eye mapping variant.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-al-sbsl`
- **Purpose:** Stereo3D conversion (`al` -> `sbsl`).
- **Key config/symbols:** Width doubles to `704x288`, `#tb 2/25`.
- **Integration/risk/study:** Ensures side-by-side packing and timebase adaptation.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-ar-abl`
- **Purpose:** Stereo3D conversion (`ar` -> `abl`).
- **Key config/symbols:** Height doubles `352x576`, `#tb 2/25`.
- **Integration/risk/study:** Covers above-below packing orientation.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-abl`
- **Purpose:** Stereo3D conversion (`sbsl` -> `abl`).
- **Key config/symbols:** `176x576`, `#tb 1/25`.
- **Integration/risk/study:** Validates unpack + repack path with reduced width.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-abr`
- **Purpose:** Stereo3D conversion (`sbsl` -> `abr`).
- **Key config/symbols:** `176x576`, distinct checksum trajectory.
- **Integration/risk/study:** Complements prior mode to catch left/right inversion.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-agmc`
- **Purpose:** Stereo3D anaglyph conversion variant.
- **Key config/symbols:** `176x288`, full-size bytes despite half width (format effect).
- **Integration/risk/study:** Covers color-matrix path; sensitive to coefficient changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-agmd`
- **Purpose:** Anaglyph mode `agmd` baseline.
- **Key config/symbols:** Same geometry as related anaglyph tests.
- **Integration/risk/study:** Differentiates algorithm mode selection.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-agmg`
- **Purpose:** Anaglyph mode `agmg`.
- **Key config/symbols:** `176x288`, unique CRC fingerprints.
- **Integration/risk/study:** Ensures mode-specific channel mixing.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-agmh`
- **Purpose:** Anaglyph mode `agmh`.
- **Key config/symbols:** Same envelope, different output hashes.
- **Integration/risk/study:** Catches accidental mode aliasing.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-al`
- **Purpose:** Stereo3D conversion to `al`.
- **Key config/symbols:** `#tb 1/50`, smaller frame bytes `76032`.
- **Integration/risk/study:** Tests frame-rate/timebase effect plus spatial transform.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-arbg`
- **Purpose:** Stereo3D conversion mode `arbg`.
- **Key config/symbols:** `176x288`, short 5-frame sample.
- **Integration/risk/study:** Part of broad mode-matrix coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-arcc`
- **Purpose:** Stereo3D conversion mode `arcc`.
- **Key config/symbols:** Same structural metadata, distinct CRC set.
- **Integration/risk/study:** Ensures per-mode shader/matrix differences survive refactors.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-arcd`
- **Purpose:** Stereo3D conversion mode `arcd`.
- **Key config/symbols:** `176x288`, 5 output frames.
- **Integration/risk/study:** Detects wrong enum dispatch.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-arcg`
- **Purpose:** Stereo3D conversion mode `arcg`.
- **Key config/symbols:** Same timing/dims as sibling tests.
- **Integration/risk/study:** Guards green-channel dominant anaglyph path.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-arch`
- **Purpose:** Stereo3D conversion mode `arch`.
- **Key config/symbols:** `176x288`, unique CRCs.
- **Integration/risk/study:** Covers mode-specific calibration branch.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-argg`
- **Purpose:** Stereo3D conversion mode `argg`.
- **Key config/symbols:** Same envelope, different hashes.
- **Integration/risk/study:** Completes anaglyph/retarget matrix grid.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-aybc`
- **Purpose:** Stereo3D conversion mode `aybc`.
- **Key config/symbols:** `176x288`, 5 frames.
- **Integration/risk/study:** Verifies Y-based color transform variant.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-aybd`
- **Purpose:** Stereo3D conversion mode `aybd`.
- **Key config/symbols:** Same metadata schema as `aybc`.
- **Integration/risk/study:** Catches incorrect mode table mapping.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-aybg`
- **Purpose:** Stereo3D conversion mode `aybg`.
- **Key config/symbols:** 5-frame CRC signature.
- **Integration/risk/study:** Adds coverage for alternate Y-channel blend.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-aybh`
- **Purpose:** Stereo3D conversion mode `aybh`.
- **Key config/symbols:** Same dimensions/timebase class.
- **Integration/risk/study:** Ensures full `stereo3d` mode family remains deterministic.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereo3d-sbsl-sbsr`
- **Purpose:** Stereo3D conversion (`sbsl` -> `sbsr`).
- **Key config/symbols:** Returns to `352x288`.
- **Integration/risk/study:** Validates side-by-side eye swap behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-stereotools`
- **Purpose:** Audio `stereotools` processing reference.
- **Key config/symbols:** stereo PCM, `4096`-sample packets at `44100 Hz`.
- **Integration/risk/study:** Confirms channel-domain transform stability over many blocks.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-swaprect`
- **Purpose:** Spatial region swap filter baseline.
- **Key config/symbols:** `352x288`, full 0..49 frame run.
- **Integration/risk/study:** Detects coordinate math or clipping regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-tblend`
- **Purpose:** Temporal blend filter reference.
- **Key config/symbols:** Starts from PTS 1 (needs previous frame), continuous 1..49.
- **Integration/risk/study:** Good sentinel for frame history handling and blend arithmetic.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-telecine`
- **Purpose:** Telecine cadence insertion baseline.
- **Key config/symbols:** `#tb 4/125`, mixed repeated/intermediate-looking CRC sequence.
- **Integration/risk/study:** Ensures cadence pattern and output timing are preserved.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-testsrc2-rgb24`
- **Purpose:** `testsrc2` generator in `rgb24`.
- **Key config/symbols:** `320x240`, `#tb 1/7`, long deterministic 0..69 output.
- **Integration/risk/study:** Verifies RGB path of generator and conversion.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-testsrc2-rgba`
- **Purpose:** `testsrc2` in `rgba`.
- **Key config/symbols:** Larger packet size (`307200`) due to alpha channel.
- **Integration/risk/study:** Covers alpha-filled generator path.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-testsrc2-yuv420p`
- **Purpose:** `testsrc2` in `yuv420p`.
- **Key config/symbols:** Packet size `115200`, deterministic 70-frame run.
- **Integration/risk/study:** Baseline for subsampled YUV generator output.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-testsrc2-yuv444p`
- **Purpose:** `testsrc2` in `yuv444p`.
- **Key config/symbols:** Packet size `230400`, no chroma subsampling.
- **Integration/risk/study:** Catches format-specific generator/conversion regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-thumbnail`
- **Purpose:** Digest-only check for `thumbnail` filter.
- **Key config/symbols:** Single hash `8b54...`.
- **Integration/risk/study:** Fast pass/fail; no frame-level debug visibility.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-tile`
- **Purpose:** Digest-only check for `tile` compositor.
- **Key config/symbols:** Hash `9311...`.
- **Integration/risk/study:** Useful smoke check for layout output identity.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-tiltandshift`
- **Purpose:** Main `tiltandshift` filter baseline (default format class).
- **Key config/symbols:** `352x288`, 50-frame sequence.
- **Integration/risk/study:** Sensitive to kernel/blur parameter math changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-tiltandshift-410`
- **Purpose:** `tiltandshift` under 4:1:0-like chroma format.
- **Key config/symbols:** Packet size `114048`.
- **Integration/risk/study:** Validates chroma-subsampled edge handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-tiltandshift-422`
- **Purpose:** `tiltandshift` under 4:2:2.
- **Key config/symbols:** Packet size `202752`.
- **Integration/risk/study:** Ensures per-format plane stepping is correct.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-tiltandshift-444`
- **Purpose:** `tiltandshift` under 4:4:4.
- **Key config/symbols:** Packet size `304128`.
- **Integration/risk/study:** High-chroma-detail path regression guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-tpad-add`
- **Purpose:** `tpad` add-mode baseline.
- **Key config/symbols:** `#tb 1/2`, padded color frame hash before/after source segment.
- **Integration/risk/study:** Verifies insertion of synthetic padding frames.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-tpad-add-duration`
- **Purpose:** `tpad` add-mode with duration-based config.
- **Key config/symbols:** Output matches `filter-tpad-add` sample.
- **Integration/risk/study:** Confirms duration and frame-count options are equivalent here.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-tpad-clone`
- **Purpose:** `tpad` clone-mode baseline.
- **Key config/symbols:** Boundary frames replicate adjacent source hashes.
- **Integration/risk/study:** Checks freeze-frame cloning semantics vs solid-color add.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-transpose`
- **Purpose:** Spatial transpose filter reference.
- **Key config/symbols:** Dimensions swapped to `288x352`.
- **Integration/risk/study:** Detects orientation/stride handling regressions.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-trim-duration`
- **Purpose:** `trim` by duration baseline.
- **Key config/symbols:** Single retained frame at PTS 10.
- **Integration/risk/study:** Good for boundary interpretation of duration units.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-trim-frame`
- **Purpose:** `trim` by frame index/window.
- **Key config/symbols:** Keeps PTS `3..9`.
- **Integration/risk/study:** Catches off-by-one frame inclusion errors.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-trim-mixed`
- **Purpose:** `trim` with mixed criteria.
- **Key config/symbols:** Output PTS `1..9`.
- **Integration/risk/study:** Validates rule combination precedence.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-trim-time`
- **Purpose:** `trim` by time boundaries.
- **Key config/symbols:** Keeps first two frames (`0,1`).
- **Integration/risk/study:** Confirms timebase conversion in trims.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-unsharp`
- **Purpose:** `unsharp` filter reference (`8-bit` style path).
- **Key config/symbols:** 50-frame checksum stream at `352x288`.
- **Integration/risk/study:** Sensitive to convolution precision/rounding changes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-unsharp-yuv420p10`
- **Purpose:** `unsharp` on `yuv420p10`.
- **Key config/symbols:** `#tb 1/2`, packet size `230400`, 20 frames.
- **Integration/risk/study:** Captures high-bit-depth arithmetic correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-untile`
- **Purpose:** `untile` filter baseline.
- **Key config/symbols:** Output `160x120`, `#tb 1/8`.
- **Integration/risk/study:** Ensures tile extraction order and indexing.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-untile-yuv422p`
- **Purpose:** `untile` under `yuv422p`.
- **Key config/symbols:** Same geometry as above, larger bytes (`38400`).
- **Integration/risk/study:** Validates format-dependent row/plane math.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-vectorscope_color`
- **Purpose:** Vectorscope filter color mode baseline.
- **Key config/symbols:** `256x256`, short 3-frame sample.
- **Integration/risk/study:** Checks color plot accumulation rendering.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-vectorscope_color2`
- **Purpose:** Alternate vectorscope color config baseline.
- **Key config/symbols:** Same metadata, different CRCs.
- **Integration/risk/study:** Ensures option variants map to distinct output.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-vectorscope_color3`
- **Purpose:** Third vectorscope color variant.
- **Key config/symbols:** 3 frames, deterministic hashes.
- **Integration/risk/study:** Broadens parameter-space regression net.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-vectorscope_color4`
- **Purpose:** Fourth vectorscope color variant.
- **Key config/symbols:** Same frame envelope as sibling tests.
- **Integration/risk/study:** Guards against defaults bleeding into explicit modes.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-vectorscope_gray`
- **Purpose:** Grayscale vectorscope baseline.
- **Key config/symbols:** `256x256`, 3-frame output.
- **Integration/risk/study:** Validates monochrome rendering branch.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-vectorscope_xy`
- **Purpose:** `xy` plotting mode baseline.
- **Key config/symbols:** 3 deterministic checksums.
- **Integration/risk/study:** Ensures coordinate mapping mode stays correct.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-vflip`
- **Purpose:** Digest-only `vflip` baseline.
- **Key config/symbols:** hash `0de6...`.
- **Integration/risk/study:** Quick regression smoke for vertical flip.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-vflip_crop`
- **Purpose:** `vflip` combined with crop baseline.
- **Key config/symbols:** hash `f7d5...`.
- **Integration/risk/study:** Covers composed filter-graph behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-vflip_vflip`
- **Purpose:** Double-flip identity check.
- **Key config/symbols:** hash `fcb0...`.
- **Integration/risk/study:** Catches non-involutive bugs in flip implementation.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-vstack`
- **Purpose:** Vertical stack compositor baseline.
- **Key config/symbols:** Output height doubles to `352x576`.
- **Integration/risk/study:** Validates multi-input synchronization and layout.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-w3fdif-complex`
- **Purpose:** `w3fdif` deinterlacer complex mode reference.
- **Key config/symbols:** `720x576`, `SAR 16/15`, `#tb 1/50`, PTS start 18.
- **Integration/risk/study:** Benchmarks higher-quality branch; expensive and sensitive to algorithm tuning.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-w3fdif-simple`
- **Purpose:** `w3fdif` simple mode baseline.
- **Key config/symbols:** Same envelope as complex mode with different CRCs.
- **Integration/risk/study:** Confirms mode switch materially changes output and stays deterministic.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-waveform_column`
- **Purpose:** Waveform monitor, column mode.
- **Key config/symbols:** `352x256`, CRC suffix pattern `...cd54` across frames.
- **Integration/risk/study:** Characteristic stability indicates consistent rendering scaffold with varying content.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-waveform_envelope`
- **Purpose:** Waveform envelope mode baseline.
- **Key config/symbols:** same geometry as column mode, fully varying CRCs.
- **Integration/risk/study:** Covers envelope accumulation logic and reset behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-waveform_row`
- **Purpose:** Waveform row mode baseline.
- **Key config/symbols:** `256x288`, recurring CRC suffix `...49a3`.
- **Integration/risk/study:** Verifies row-oriented rasterization path.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-waveform_uv`
- **Purpose:** UV waveform mode baseline.
- **Key config/symbols:** `352x512` (expanded scope view), CRC suffix `...21d6`.
- **Integration/risk/study:** Checks chroma-plane plotting and output canvas scaling.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-weave`
- **Purpose:** `weave` interlacing recomposition reference.
- **Key config/symbols:** `#tb 2/25`, `352x576`, 25 output frames.
- **Integration/risk/study:** Ensures correct field pairing/order in reweaving.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yadif-mode0`
- **Purpose:** `yadif` mode 0 baseline.
- **Key config/symbols:** `#tb 1/25`, `720x576`, `SAR 16/15`.
- **Integration/risk/study:** Reference for one-rate deinterlacing output.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yadif-mode1`
- **Purpose:** `yadif` mode 1 baseline.
- **Key config/symbols:** `#tb 1/50`, interstitial frames inserted (PTS every integer).
- **Integration/risk/study:** Validates bob-style doubled-rate behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yadif10`
- **Purpose:** `yadif` on 10-bit source.
- **Key config/symbols:** packet size `1244160`, same PAL geometry.
- **Integration/risk/study:** High bit-depth precision path regression guard.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yadif16`
- **Purpose:** `yadif` on 16-bit source.
- **Key config/symbols:** Same envelope as yadif10 with distinct hashes.
- **Integration/risk/study:** Checks widest-depth arithmetic correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-ayuv`
- **Purpose:** `yuvtestsrc` generator in `ayuv`.
- **Key config/symbols:** Constant checksum across frames (`5` frames).
- **Integration/risk/study:** Confirms deterministic static test pattern in this pixel format.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-ayuv64`
- **Purpose:** `yuvtestsrc` in `ayuv64`.
- **Key config/symbols:** doubled bytes (`614400`), constant CRC.
- **Integration/risk/study:** 16-bit alpha-YUV generator path check.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-nv24`
- **Purpose:** `yuvtestsrc` in `nv24`.
- **Key config/symbols:** `230400` bytes/frame, constant output hash.
- **Integration/risk/study:** Covers semi-planar 4:4:4 layout.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-p410`
- **Purpose:** `yuvtestsrc` in `p410`.
- **Key config/symbols:** `460800` bytes/frame, constant CRC.
- **Integration/risk/study:** Verifies 10-bit 4:4:4 packed-planar generation.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-v30xle`
- **Purpose:** `yuvtestsrc` in `v30xle`.
- **Key config/symbols:** `307200` bytes/frame, stable checksum.
- **Integration/risk/study:** Guards endian/packing path for v30xle.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-vuya`
- **Purpose:** `yuvtestsrc` in `vuya`.
- **Key config/symbols:** `307200` bytes/frame, constant CRC.
- **Integration/risk/study:** Checks channel order handling in packed alpha format.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-vyu444`
- **Purpose:** `yuvtestsrc` in `vyu444`.
- **Key config/symbols:** `230400` bytes, deterministic static output.
- **Integration/risk/study:** Validates packed VYU channel ordering.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-xv30le`
- **Purpose:** `yuvtestsrc` in `xv30le`.
- **Key config/symbols:** `307200` bytes/frame, constant checksum.
- **Integration/risk/study:** Coverage for extended 10-bit packed variant.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-xv36`
- **Purpose:** `yuvtestsrc` in `xv36`.
- **Key config/symbols:** `614400` bytes/frame, constant CRC.
- **Integration/risk/study:** High-bit-depth packed format generator validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-xv48`
- **Purpose:** `yuvtestsrc` in `xv48`.
- **Key config/symbols:** `614400` bytes/frame, stable hash.
- **Integration/risk/study:** Confirms 16-bit 4:4:4 packed output path.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-yuv444p`
- **Purpose:** `yuvtestsrc` in `yuv444p`.
- **Key config/symbols:** `230400` bytes/frame, constant checksum.
- **Integration/risk/study:** Baseline for planar 8-bit 4:4:4.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-yuv444p12`
- **Purpose:** `yuvtestsrc` in `yuv444p12`.
- **Key config/symbols:** `460800` bytes/frame, constant CRC.
- **Integration/risk/study:** 12-bit planar generator path coverage.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-yuva444p`
- **Purpose:** `yuvtestsrc` in `yuva444p`.
- **Key config/symbols:** `307200` bytes, constant output hash.
- **Integration/risk/study:** Ensures alpha plane creation with YUV444.

### `sources/multimedia/ffmpeg/tests/ref/fate/filter-yuvtestsrc-yuva444p12`
- **Purpose:** `yuvtestsrc` in `yuva444p12`.
- **Key config/symbols:** `614400` bytes/frame, static pattern checksum.
- **Integration/risk/study:** High-depth alpha-inclusive generator validation.

### `sources/multimedia/ffmpeg/tests/ref/fate/fits-demux`
- **Purpose:** FITS demux decode reference to `codec_id=fits` stream.
- **Key config/symbols:** `72x36`, 5 frames, `#tb 1/1`.
- **Integration/risk/study:** Verifies demux frame extraction/timestamps from FITS container.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsdec-bitpix-32`
- **Purpose:** FITS decode for `BITPIX=32` sample.
- **Key config/symbols:** rawvideo `102x109`, single frame hash.
- **Integration/risk/study:** Checks integer-to-pixel conversion for 32-bit data.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsdec-bitpix-64`
- **Purpose:** FITS decode for `BITPIX=64`.
- **Key config/symbols:** rawvideo `77x173`, single frame.
- **Integration/risk/study:** Covers 64-bit FITS numeric ingestion path.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsdec-blank_bitpix32`
- **Purpose:** FITS BLANK handling with 32-bit pixels.
- **Key config/symbols:** `256x256`, single-frame checksum.
- **Integration/risk/study:** Validates missing-value treatment in decoder.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsdec-ext_data_min_max`
- **Purpose:** FITS extension data min/max scaling test.
- **Key config/symbols:** `512x512`, single frame.
- **Integration/risk/study:** Guards normalization/range logic for extended headers.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsdec-gbrap16be`
- **Purpose:** FITS decode to `gbrap16be` path with file integrity lines.
- **Key config/symbols:** Embedded source MD5 + filesize, output `128x128`, `131072` bytes/frame.
- **Integration/risk/study:** Couples container checksum with decode checksum; good for fixture-corruption detection.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsdec-gbrp`
- **Purpose:** FITS decode to `gbrp`.
- **Key config/symbols:** Includes fixture MD5/size metadata; output `49152` bytes/frame.
- **Integration/risk/study:** Confirms planar RGB mapping from FITS data.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsdec-gbrp16be`
- **Purpose:** FITS decode to `gbrp16be`.
- **Key config/symbols:** fixture checksum + `103680` bytes source size; output `98304` bytes/frame.
- **Integration/risk/study:** Ensures 16-bit big-endian planar conversion.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsdec-gray`
- **Purpose:** FITS decode grayscale sample.
- **Key config/symbols:** fixture MD5/size lines and `16384` bytes output frame.
- **Integration/risk/study:** Baseline for mono FITS decode path.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsdec-multi`
- **Purpose:** Multi-frame FITS decode baseline.
- **Key config/symbols:** `72x36`, 5 rawvideo frames.
- **Integration/risk/study:** Validates multi-HDU or multi-frame sequencing behavior.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsenc-gbrap`
- **Purpose:** FITS encoder reference from `gbrap` input.
- **Key config/symbols:** output stream is `codec_id=fits`, 5 frames.
- **Integration/risk/study:** Covers encoder pixel-format path and reproducibility.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsenc-gbrap16be`
- **Purpose:** FITS encoder from `gbrap16be`.
- **Key config/symbols:** larger per-frame payload (`23040`) than 8-bit path.
- **Integration/risk/study:** Validates 16-bit/channel encoding correctness.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsenc-gbrp`
- **Purpose:** FITS encoder from `gbrp`.
- **Key config/symbols:** `8640` bytes/frame, 5-frame sample.
- **Integration/risk/study:** Checks planar RGB encoding route.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsenc-gbrp16be`
- **Purpose:** FITS encoder from `gbrp16be`.
- **Key config/symbols:** `17280` bytes/frame.
- **Integration/risk/study:** Guards endianness/bit-depth output packaging.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsenc-gray`
- **Purpose:** FITS encoder grayscale baseline.
- **Key config/symbols:** `2880` bytes/frame (notable FITS block multiple).
- **Integration/risk/study:** Useful for mono path and padding behavior checks.

### `sources/multimedia/ffmpeg/tests/ref/fate/fitsenc-gray16be`
- **Purpose:** FITS encoder grayscale 16-bit baseline.
- **Key config/symbols:** `5760` bytes/frame, 5-frame sequence.
- **Integration/risk/study:** Confirms higher-depth mono encoding.

### `sources/multimedia/ffmpeg/tests/ref/fate/flcl1905`
- **Purpose:** Demux/decode timing reference for FLCL1905 audio sample.
- **Key config/symbols:** Alternating `packet|...` and `frame|...`; repeated decoded frames with valid PTS then `N/A`; terminal tiny packet (`size=8`, `duration=44`).
- **Integration/risk/study:** High-value for parser edge cases, timestamp propagation, and drain behavior; risk area is duplicated-frame accounting.

### `sources/multimedia/ffmpeg/tests/ref/fate/flic-af11-palette-change`
- **Purpose:** FLIC decode reference emphasizing palette change behavior.
- **Key config/symbols:** `320x200`, long run with recurring cycles and late palette transition block.
- **Integration/risk/study:** Detects palette chunk handling regressions and looping consistency.

### `sources/multimedia/ffmpeg/tests/ref/fate/flic-af12`
- **Purpose:** FLIC AF12 decode baseline.
- **Key config/symbols:** `640x480`, `#tb 9/125`, 27-frame sample with deterministic hashes.
- **Integration/risk/study:** Exercises higher-resolution FLIC decode path and timing.

### `sources/multimedia/ffmpeg/tests/ref/fate/flic-magiccarpet`
- **Purpose:** FLIC sample from Magic Carpet asset.
- **Key config/symbols:** `320x200`, `#tb 1/14`, starts/ends with zero-checksum frame.
- **Integration/risk/study:** Good for frame-delta decode correctness and possible clear-frame handling.

### `sources/multimedia/ffmpeg/tests/ref/fate/flv-add_keyframe_index`
- **Purpose:** FLV mux/metadata test ensuring keyframe index insertion.
- **Key config/symbols:** fixture MD5+size lines; single video packet shown; `[FORMAT]` tags include `hasKeyframes=true`, `lastkeyframetimestamp=19`, `lastkeyframelocation=597963`.
- **Integration/risk/study:** Validates metadata authoring in container, critical for seekability; risk is silent metadata drift despite decodable payload.

