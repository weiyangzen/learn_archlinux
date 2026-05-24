# Research: sources/multimedia/ffmpeg/libavfilter/vf_cropdetect.c

Source group: `group-023511-39fd75cd79de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/vf_cropdetect.c`
- **Purpose**: Implements `cropdetect` auto-cropping metadata filter; detects active picture area via either black-border scanning or motion-vector+edge analysis.
- **Important symbols/config**:
  - `CropDetectContext`: state for bbox (`x1..y2`), thresholds (`limit`, `low/high`, `mv_threshold`), temporal smoothing (`window_size`, `bboxes`), buffers.
  - Modes: `MODE_BLACK` (line luminance thresholding) and `MODE_MV_EDGES` (MV side data + Sobel/Canny-like edge steps).
  - Runtime options: `limit`, `round`, `reset_count`, `skip`, `max_outliers`, `mode`, `low/high`, `mv_threshold`.
- **Dependencies**:
  - FFmpeg filter core (`avfilter.h`, `filters.h`, `video.h`), pixel helpers (`imgutils`, `pixdesc`), motion vectors (`motion_vector.h`), edge utilities (`edge_common.h`: blur/sobel/NMS/threshold).
- **Integration role**:
  - Metadata-only filter (`AVFILTER_FLAG_METADATA_ONLY`); writes `lavfi.cropdetect.*` keys and logs `crop=w:h:x:y` for downstream crop application.
  - Accepts many YUV/gray/RGB packed formats.
- **Risks/edge cases**:
  - `MODE_MV_EDGES` depends on `AV_FRAME_DATA_MOTION_VECTORS`; without it detection degrades and warns.
  - Threshold tuning is format/bitdepth-sensitive; `limit < 1` is scaled by bit depth.
  - Temporal median queue mutates `bboxes` arrays in-place via sort each frame.
- **Study notes**:
  - The `FIND` / `FIND_EDGE` macros drive main border search logic.
  - Rounding/alignment (`round`, even x/y, divisible w/h) is critical for chroma subsampling correctness.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_curves.c`
- **Purpose**: `curves` color remapping filter using per-channel lookup tables generated from control points/presets/Photoshop curves files.
- **Important symbols/config**:
  - `CurvesContext`: per-component point strings, LUTs (`graph[4]` incl. master), interpolation mode, plotting and runtime command state.
  - Interpolation: `INTERP_NATURAL` cubic spline and `INTERP_PCHIP` monotonic cubic Hermite.
  - Inputs: `preset`, `r/g/b/master/all`, `psfile`, `plot`, `interp`; runtime `process_command` rebuilds LUTs.
- **Dependencies**:
  - Eval/file/bprint utilities, pixdesc/drawutils, FFmpeg threading (`ff_filter_execute`), PS file parser via `av_file_map`.
- **Integration role**:
  - Processes RGB/GBR planar+packed 8/16-bit families; chooses packed vs planar slice kernel.
  - Acts as standard pixel-transform stage (not metadata-only), thread-sliced.
- **Risks/edge cases**:
  - Point parsing enforces strictly increasing x (quantized to LUT domain), otherwise fails.
  - `parse_psfile()` maps/unmaps using advanced pointer state; correctness depends on careful buffer/size handling.
  - Frequent runtime commands trigger full LUT reparse/rebuild cost.
- **Study notes**:
  - Master curve post-composes channel curves (`graph[i] = master[graph[i]]`).
  - Good reference for robust LUT construction + interpolation algorithm choices in filter code.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_datascope.c`
- **Purpose**: Multi-tool analysis file containing three visualization filters: `datascope`, `pixscope`, `oscilloscope`.
- **Important symbols/config**:
  - `DatascopeContext`: table-like per-pixel numeric display over selected region; modes `mono/color/color2`, optional axis labels, hex/dec.
  - `PixscopeContext`: magnified sample window + per-channel stats (avg/min/max/rms/std) overlay.
  - `OscilloscopeContext`: samples along configurable line and draws per-channel waveform/trace + optional grid/stats/scope line.
- **Dependencies**:
  - Draw subsystem (`FFDrawContext`, `ff_draw_*`, blend/fill), font data (`xga_font_data.h`), pixdesc/intreadwrite.
  - Threaded execution for datascope rendering slices.
- **Integration role**:
  - Debug/inspection visualization filters for video pipelines; emit modified frames with overlays.
  - Runtime-configurable through `process_command` hooks.
- **Risks/edge cases**:
  - Overlay-heavy, CPU-bound on high resolutions.
  - Position/size math has many bounds/overlap branches; UI placement can clip.
  - `pixscope` enforces min input resolution 640x480.
- **Study notes**:
  - `pick_color8/16` + `reverse_color8/16` are reusable patterns for format-agnostic sampling.
  - Useful example of combining analysis statistics and direct pixel annotation in one pass.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_dblur.c`
- **Purpose**: `dblur` directional blur using recursive IIR-style passes parameterized by angle/radius.
- **Important symbols/config**:
  - `DBlurContext`: user params (`angle`, `radius`, `planes`) and derived coefficients (`b0,b1,q,c,R3`).
  - `set_params()` maps geometric blur settings into recursion coefficients.
  - `filter_horizontally()` performs directional forward/backward recursive filtering depending on sign of `R3`.
- **Dependencies**:
  - Pixel format descriptors, AV frame/video helpers, broad format support including 8/16-bit and float planar.
- **Integration role**:
  - In-place if writable, otherwise alloc/copy; per-plane selective blur.
- **Risks/edge cases**:
  - Float-depth copy loops use `memcpy` inside inner `x` loop (appears inefficient/possibly suspicious).
  - Single shared float buffer sized by luma dimensions; plane-size handling relies on careful iteration logic.
  - Recursive filters can be numerically sensitive for extreme radius/angle.
- **Study notes**:
  - Good target for verifying float-path correctness/perf.
  - Understand `R3` branch to reason about orientation-specific recursion direction.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_dctdnoiz.c`
- **Purpose**: `dctdnoiz` denoises RGB/GBRP via overlapping 2D DCT blocks and coefficient thresholding/expression weighting.
- **Important symbols/config**:
  - `DCTdnoizContext`: block geometry (`n`, `bsize`, `overlap`, `step`), per-thread expressions/slices, overlap weights.
  - Fast 8x8/16x16 DCT/IDCT kernels (`fdct*`, `idct*`), macro-generated frequency filter funcs.
  - Optional expression mode (`expr`) versus sigma threshold (`th = 3*sigma`).
- **Dependencies**:
  - `av_expr` parser/evaluator, threaded slice execution, explicit color decorrelation/correlation transforms (3x3 DCT basis).
- **Integration role**:
  - Full-frame transform pipeline: decorrelate color -> per-plane block DCT denoise -> re-correlate.
  - Works on limited formats (`RGB24`, `BGR24`, `GBRP`).
- **Risks/edge cases**:
  - Borders not fitting block grid are left untreated (warned in logs).
  - Memory footprint is high (multiple float frame buffers + per-thread slices + weights).
  - Expression evaluation per coefficient is expensive and may impact determinism/perf.
- **Study notes**:
  - Weight-map precomputation is key to overlap-add correctness.
  - Strong example of thread-partitioning with context overlap handling.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_deband.c`
- **Purpose**: `deband` reduces color banding by stochastic neighbor sampling and conditional local replacement.
- **Important symbols/config**:
  - `DebandContext`: thresholds per plane (`1thr..4thr`), `range`, `direction`, `blur`, `coupling`.
  - Precomputed random offset fields `x_pos/y_pos` per luma pixel using deterministic `frand`.
  - Four kernels: 8/16-bit and coupled/uncoupled plane decisions.
- **Dependencies**:
  - Pixdesc/format negotiation with special coupling-restricted format list (`query_formats`).
- **Integration role**:
  - Standard frame-in/frame-out filter, slice-threaded; copies props and processes selected planes.
- **Risks/edge cases**:
  - Coupling mode requires compatible no-subsampling format set; otherwise excluded at format query.
  - Randomized offsets are deterministic but content-adaptive behavior can still be parameter-sensitive.
  - Threshold scaling by bit depth can over/under-smooth if not tuned.
- **Study notes**:
  - `blur` toggles between average-difference criterion and all-neighbors-within-threshold criterion.
  - Nice example of separating format constraints at negotiation stage.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_deblock.c`
- **Purpose**: `deblock` attenuates block-edge artifacts using weak/strong directional boundary smoothing.
- **Important symbols/config**:
  - `DeblockContext`: filter type (`WEAK`/`STRONG`), block size, four thresholds (`alpha/beta/gamma/delta`), plane mask.
  - Macro-generated specialized horizontal/vertical functions for 8-bit and >8-bit paths.
- **Dependencies**:
  - Pixdesc-driven geometry and bit depth; image copy helpers for non-writable input.
- **Integration role**:
  - Processes block boundaries plane-by-plane on configurable grid; runtime command updates thresholds/config.
- **Risks/edge cases**:
  - Boundary iteration is intricate (interior/last-row handling); off-by-one risks if modified.
  - Large `block` sizes can reduce effectiveness or miss fine artifacts.
  - Aggressive thresholds can blur detail.
- **Study notes**:
  - Useful reference for boundary-only filtering strategy vs full convolution.
  - Thresholds are normalized (0..1) then scaled to sample range.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_decimate.c`
- **Purpose**: `decimate` drops 1 frame per cycle based on block-difference metrics (post field-matching use case), optionally with clean-source dual input.
- **Important symbols/config**:
  - `DecimateContext`: per-cycle queue (`qitem` with `totdiff/maxbdiff`), thresholds (`dupthresh/scthresh`), block sizes, timing state.
  - Dynamic inputs: `main` and optional `clean_src` (`ppsrc` mode).
  - `mixed` mode supports partial decimation by switching to VFR timing.
- **Dependencies**:
  - Frame metric computation across planes/bit depths, dynamic input activation logic (`activate`), timestamp/timebase math.
- **Integration role**:
  - Decides drop index after each full cycle, forwards others with recomputed PTS/duration.
  - In `ppsrc`, metrics computed on preprocessed stream but output frames sourced from clean stream.
- **Risks/edge cases**:
  - Requires constant input frame rate; rejects invalid `frame_rate`.
  - Two-input synchronization complexity in `activate` can cause subtle EOF/flush behavior bugs if altered.
  - Threshold tuning directly affects duplicate vs scene-change decisions.
- **Study notes**:
  - `calc_diffs()` uses overlapping half-block windows to derive robust block maxima.
  - Good case study for AVFilter dynamic-input scheduling and VFR/CFR interaction.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_dedot.c`
- **Purpose**: `dedot` temporal 5-frame filter to reduce dot crawl (luma) and rainbow artifacts (chroma).
- **Important symbols/config**:
  - `DedotContext`: mode flags (`dotcrawl`, `rainbows`), thresholds (`lt/tl/tc/ct`), 5-frame ring (`frames[5]`), EOF drain state.
  - Depth-specialized kernels via macros: `dedotcrawl8/16`, `derainbow8/16`.
- **Dependencies**:
  - Timeline-internal activation model (`activate`), multithread execution for luma/chroma passes, pixdesc geometry.
- **Integration role**:
  - Buffers temporal neighborhood, outputs center frame after conditional correction, continues with synthetic tail frames on EOF.
- **Risks/edge cases**:
  - Needs sufficient temporal context; startup latency and EOF flush behavior are non-trivial.
  - Thresholds scaled by bit depth; mis-tuning can miss artifacts or introduce temporal blur.
- **Study notes**:
  - `activate` logic is central: frame queue shifting and EOF frame cloning determine correctness.
  - Good example of temporal filter with internal timeline semantics.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_deflicker.c`
- **Purpose**: `deflicker` smooths frame-to-frame luminance variation using sliding-window luminance statistics and gain scaling.
- **Important symbols/config**:
  - `DeflickerContext`: queue size (`size`), smoothing mode (`am/gm/hm/qm/cm/pm/median`), optional `bypass`.
  - Per-frame luma average from histogram (`calc_avgy8/16`), then multiplicative factor from chosen smoother.
  - Metadata output: original/new luminance and relative change.
- **Dependencies**:
  - `bufferqueue` for frame delay window, qsort for median mode, pixel-format-specific deflicker functions.
- **Integration role**:
  - Delayed-output temporal filter; operates primarily on luma plane and copies others unless bypass behavior changes copy start.
- **Risks/edge cases**:
  - Windowed buffering introduces latency and EOF tail handling complexity.
  - `POWER_MEAN` can be numerically unstable for large window sizes.
  - `comparef` uses rounded float difference for sort comparator (non-ideal comparator robustness).
- **Study notes**:
  - Clear pattern for temporal-statistics filters with queue + synthetic EOF draining.
  - Useful to validate metadata consumers relying on `lavfi.deflicker.*` keys.

