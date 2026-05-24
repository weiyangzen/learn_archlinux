# Research: sources/multimedia/ffmpeg/libavfilter/avf_showspectrum.c

Source group: `group-023501-2b52c6b3c475`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/avf_showfreqs.c`
- **Purpose**: Audio-to-video spectrum line/bar/dot renderer (`showfreqs`) using FFT per channel; supports magnitude, phase, and group delay views.
- **Important symbols/config**:
  - `ShowFreqsContext`: FFT state, windowing, channel selection (`channels`), scaling (`ascale`, `fscale`), averaging, overlap/hop.
  - Options: `win_size`, `win_func`, `overlap`, `averaging`, `cmode` (combined/separate), `mode` (line/bar/dot), `data`.
  - `plot_freq()` + `plot_freqs()` are the rendering core.
- **Dependencies**:
  - `libavutil/tx.h` (`av_tx_init`, FFT execution), `window_func.h`, channel-layout parsing, color parsing.
  - Lavfi core helpers: `ff_inlink_consume_samples`, `ff_filter_frame`, frame/timebase helpers.
- **Integration role**: Leaf visualization filter in lavfi; consumes FLTP audio and emits RGBA video.
- **Risks**:
  - `DELAY` path references `f-1` at `f==0` (`RE(f-1, ch)`/`IM(f-1, ch)`), which is a potential OOB read.
  - Overlap near `1.0` can collapse `hop_size` and fail.
  - Large `win_size`/many channels can allocate substantial memory.
- **Study notes**:
  - Good example of windowed overlap-add style ingestion (`memmove` + append `hop_size`).
  - Useful for understanding lavfi “sample batch -> one video frame” pacing.

## `sources/multimedia/ffmpeg/libavfilter/avf_showspatial.c`
- **Purpose**: Stereo-only spatial visualizer (`showspatial`) mapping inter-channel level/phase differences into a 2D color plot.
- **Important symbols/config**:
  - `ShowSpatialContext`: two FFT pipelines (`fft[2]`), FIFO buffering, hop scheduling from `rate`.
  - `draw_spatial()`: computes `l/r` magnitude, phase delta, maps to `(x,y)` and GBR intensities.
- **Dependencies**:
  - `AVAudioFifo` for sliding window buffering.
  - `av_tx` FFT API; slice-thread execution via `ff_filter_execute(..., 2)`.
- **Integration role**: Visualization filter from stereo FLTP -> GBRP video, with its own activation loop and FIFO drain/peek.
- **Risks**:
  - Derived terms like `l/sum` and `r/sum` can hit `sum==0` edge cases (NaN/Inf sensitivity).
  - Hard stereo constraint limits reuse in arbitrary channel layouts.
- **Study notes**:
  - Clear template for “FIFO + fixed analysis window + independent per-channel FFT jobs”.

## `sources/multimedia/ffmpeg/libavfilter/avf_showspectrum.c`
- **Purpose**: Full spectrogram engine for both streaming (`showspectrum`) and single-image (`showspectrumpic`) outputs, with many palettes/scales/sliding modes.
- **Important symbols/config**:
  - `ShowSpectrumContext`: large state for FFT/IFFT, buffers, color accumulation, legend text, frame cache (pic mode).
  - Options cover display (`mode`, `orientation`, `slide`), data (`magnitude/phase/uphase`), frequency mapping (`fscale`, `start/stop`), dynamics (`drange`, `limit`, `gain`), palettes and opacity.
  - `run_channel_fft()`: standard FFT path or zoomed path (chirp-z-like transform when `stop` set, using FFT+IFFT).
  - `plot_spectrum_column()`: combines channel color buffers and writes one column/row with slide semantics.
- **Dependencies**:
  - `av_tx` FFT/IFFT, `window_func`, `xga_font_data` for legend text, lavfi threading/execution.
- **Integration role**: Flagship audio spectrum visualization filter; interacts deeply with lavfi scheduling and timestamping.
- **Risks**:
  - High memory footprint (per-channel FFT/color/magnitude/phase buffers; pic mode stores all input frames).
  - `unwrap()` uses `x[FFMIN(i + 1, N)]` which can index `N` at the tail (possible OOB read).
  - Reconfiguration paths are complex; easy area for leaks/regressions if dimensions/options change repeatedly.
- **Study notes**:
  - Strong reference implementation for palette mapping in YUV and for multiple output pacing models (`auto fps`, fullframe sliding, single-pic accumulation).

## `sources/multimedia/ffmpeg/libavfilter/avf_showvolume.c`
- **Purpose**: Per-channel volume meter (`showvolume`) with optional channel labels, dB readout, fade trail, and persistent peak marker.
- **Important symbols/config**:
  - `ShowVolumeContext`: color expression LUT, meter mode (`peak`/`rms`), orientation, display scale (`lin`/`log`), persistent max buffers.
  - `init()` parses `color` expression (`AVExpr`) over variables `VOLUME`, `CHANNEL`, `PEAK`.
  - `filter_frame()` computes per-channel metric and draws bars directly into RGBA frame.
- **Dependencies**:
  - `libavutil/eval`, channel-layout naming, font bitmap drawing.
  - Lavfi sample batching via `ff_inlink_consume_samples`.
- **Integration role**: Lightweight monitoring UI filter for audio pipelines.
- **Risks**:
  - `log10(0)` paths can yield `-inf` (text/expression behavior depends on caller options and signal).
  - Large channel counts scale output height and per-frame draw cost linearly.
- **Study notes**:
  - Good example of precomputing per-pixel color LUT from an expression for runtime speed.

## `sources/multimedia/ffmpeg/libavfilter/avf_showwaves.c`
- **Purpose**: Waveform oscilloscope (`showwaves`) and waveform single picture (`showwavespic`) from S16 audio.
- **Important symbols/config**:
  - Modes: `point`, `line`, `p2p`, `cline`; scales: `lin/log/sqrt/cbrt`; draw modes: `scale/full`.
  - Function-pointer dispatch in `config_output()` selects `get_h` and `draw_sample` implementation by mode/pixfmt/scale.
  - Streaming mode uses circular `history`; pic mode queues all input frames in linked list and renders at EOF.
- **Dependencies**:
  - Lavfi core scheduling + pixel/audio format negotiation.
  - Channel layout, color parsing helpers.
- **Integration role**: General-purpose time-domain visualizer (real-time or offline single-frame summary).
- **Risks**:
  - `showwavespic` stores all audio frames until EOF (memory growth for long inputs).
  - Very large `w`/`n` combinations can inflate history buffer and CPU.
- **Study notes**:
  - Useful for studying rational-time/sample bookkeeping (`q`, `c`, `n`) to map samples to columns deterministically.

## `sources/multimedia/ffmpeg/libavfilter/avfilter.c`
- **Purpose**: Core libavfilter runtime implementation: filter/link lifecycle, option init, frame queueing, scheduling/activation, command processing, timeline enable.
- **Important symbols/config**:
  - Construction/linking: `ff_filter_alloc`, `avfilter_link`, `ff_filter_config_links`.
  - Frame flow: `ff_filter_frame`, `ff_inlink_consume_frame/samples`, `ff_request_frame`.
  - Scheduler: `ff_filter_set_ready`, `filter_activate_default`, `ff_filter_activate`.
  - Timeline/commands: `set_enable_expr`, `evaluate_timeline_at_frame`, command queue functions.
- **Dependencies**:
  - Internal subsystems: `framequeue`, `framepool`, audio/video buffer alloc helpers.
  - `libavutil` options, expressions, frame metadata, channel layout.
- **Integration role**: The execution backbone that all visualization filters above rely on for negotiation, buffering, PTS, and backpressure.
- **Risks**:
  - Complex state machine (`frame_wanted_out`, `frame_blocked_in`, `status_in/out`) is sensitive to edge-case ordering.
  - EOF/status PTS fallback (`guess_status_pts`) is explicitly “not reliable” in some cases.
- **Study notes**:
  - Read together with the large scheduling comment block; it explains most activation behaviors seen in individual filters.

## `sources/multimedia/ffmpeg/libavfilter/avfilter.h`
- **Purpose**: Public libavfilter API contract for applications and external integrators.
- **Important symbols/config**:
  - Core types: `AVFilter`, `AVFilterContext`, `AVFilterLink`, `AVFilterGraph`.
  - Capability flags: threading, timeline support, metadata-only, dynamic pads, hw-device.
  - Graph APIs: parse/create/init/link/config/request, command APIs, graph segment APIs.
- **Dependencies**:
  - Exposes libavutil foundational types (`AVFrame`, `AVBufferRef`, rationals, dicts, layouts).
- **Integration role**: Defines ABI-facing structures/functions that `avfilter.c` implements and filters consume.
- **Risks**:
  - Mix of public and internal-only fields in `AVFilterLink` requires strict API discipline by callers.
  - Advanced segment API is powerful but easy to misuse without clear ownership/lifecycle handling.
- **Study notes**:
  - Best paired with `avfilter.c` to map API calls to runtime behavior and understand which fields are safe for external use.

