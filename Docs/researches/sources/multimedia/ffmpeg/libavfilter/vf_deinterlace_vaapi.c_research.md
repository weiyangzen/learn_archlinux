# Research: sources/multimedia/ffmpeg/libavfilter/vf_deinterlace_vaapi.c

Source group: `group-023512-721b59965b19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/vf_deinterlace_d3d12.c`
- **Purpose**: Hardware deinterlacing filter for `AV_PIX_FMT_D3D12` using D3D12 video processing; supports bob/custom/default method selection and frame-rate vs field-rate output.
- **Key symbols/config**: `DeinterlaceD3D12Context`, `MAX_REFERENCES=8`, options `method` (`default|bob|custom`), `mode` (`frame|field`), `deint` (`all|interlaced`), queue state (`queue_depth`, `num_past_frames`, `num_future_frames`).
- **Core flow**: lazy processor init on first frame (`deint_d3d12_configure_processor`), reference queue fill/steady/flush phases, GPU process call via `ID3D12VideoProcessCommandList_ProcessFrames`, fence propagation into output hw frame sync context.
- **Dependencies**: FFmpeg hwcontext (`hwcontext_d3d12va`), D3D12 COM interfaces (`ID3D12VideoDevice`, `ID3D12VideoProcessor`, fences/queues), filter graph timing (`FilterLink` frame rate/time base updates).
- **Integration role**: D3D12-native deinterlacer in hw pipeline; preserves GPU residency and emits synchronized hw frames for downstream filters/encoders.
- **Risks**: strict resource state assumptions (`COMMON -> VIDEO_PROCESS_*`), queue depth hard limit can reject capable hardware needs, fallback logic may silently degrade method quality, field-rate PTS synthesis is nontrivial and sensitive at EOF/short streams.
- **Study notes**: compare queue/PTS logic against VAAPI implementation; verify interop with upstream D3D12 decode surfaces and fence ownership (`AddRef`/release lifecycle).

### `sources/multimedia/ffmpeg/libavfilter/vf_deinterlace_vaapi.c`
- **Purpose**: VAAPI deinterlacing filter over VA surfaces with selectable algorithms and optional auto-deinterlace behavior.
- **Key symbols/config**: `DeintVAAPIContext`, `deint_caps`, `pipeline_caps`, options `mode` (`bob|weave|motion_*|default`), `rate` (`frame|field`), `auto`.
- **Core flow**: query driver caps, build deinterlace parameter buffer, compute required forward/backward references, queue frames until references available, render one or two outputs per input.
- **Dependencies**: `vaapi_vpp` helper layer (`ff_vaapi_vpp_*`), VA-API caps queries (`vaQueryVideoProcFilterCaps`, `vaQueryVideoProcPipelineCaps`), FFmpeg hw frames.
- **Integration role**: canonical VAAPI deinterlace path with hardware reference management and output time-base/frame-rate adjustment.
- **Risks**: reference requirements may exceed `MAX_REFERENCES`, EOS handling relies on extra-delay path for field-rate timestamps, auto mode can bypass filtering on progressive frames which may surprise users expecting forced filtering.
- **Study notes**: this file is a close baseline for hardware deinterlacing queue behavior; useful to compare against D3D12 implementation for correctness parity.

### `sources/multimedia/ffmpeg/libavfilter/vf_dejudder.c`
- **Purpose**: Timestamp-only filter that smooths periodic judder by remapping PTS over a configurable cycle.
- **Key symbols/config**: `DejudderContext`, `cycle` option (2..240), ringbuffer + rolling indices (`i1..i4`), `new_pts` accumulator.
- **Core flow**: scales output `time_base` by `1/(2*cycle)` and frame_rate by `2*cycle`, updates rolling PTS model each frame, handles backward timestamp jumps with offset correction.
- **Dependencies**: no pixel manipulation; purely filter timing and frame metadata path.
- **Integration role**: temporal conditioning before/after telecine/pullup workflows where cadence jitter appears in timestamps.
- **Risks**: requires valid input PTS; VFR side effects from altered timing; startup warm-up (`start_count`) means initial frames are less representative.
- **Study notes**: formula comments are important; this filter modifies cadence semantics, not image content.

### `sources/multimedia/ffmpeg/libavfilter/vf_delogo.c`
- **Purpose**: Spatial inpainting-style logo removal by interpolating from border pixels around a user-defined rectangle.
- **Key symbols/config**: `DelogoContext`, expression options `x/y/w/h` (time/frame dependent), `show` debug border; internal `band=1`.
- **Core flow**: parse/evaluate expressions per frame (`n`, `t` vars), clamp region inside frame, process each plane via `apply_delogo` with SAR-aware weighted interpolation and border blending.
- **Dependencies**: expression engine (`av_expr_*`), planar formats only (YUV/GRAY families), pixel descriptor subsampling handling.
- **Integration role**: CPU-domain restoration filter for static/dynamic logo regions, often chained with denoise/sharpen after fill.
- **Risks**: only rectangular region; artifacts on textured/moving backgrounds; repeated per-frame expression re-evaluation can shift region unexpectedly if expressions are unstable.
- **Study notes**: chroma subsampling compensation (`AV_CEIL_RSHIFT` with lost-bit injection) is a key correctness detail.

### `sources/multimedia/ffmpeg/libavfilter/vf_derain.c`
- **Purpose**: DNN-based derain/dehaze frame filter (RGB24) using FFmpeg DNN abstraction.
- **Key symbols/config**: `DRContext`, option `filter_type` (`derain|dehaze`), `dnn_backend` (TensorFlow in this build path), `ff_dnn_execute_model`.
- **Core flow**: allocate output frame, run model inference, poll async result until ready, forward processed frame.
- **Dependencies**: `dnn_filter_common`, backend runtime (e.g., TensorFlow), model configuration external to this file.
- **Integration role**: learned restoration stage in video enhancement pipeline.
- **Risks**: blocking wait loop may stall throughput, error path leaks risk if async failure handling is incomplete, hard pixfmt restriction (`RGB24`) limits direct use in common YUV pipelines.
- **Study notes**: filter_type is declared but actual model-switch behavior likely lives in shared DNN setup; verify external model expectations.

### `sources/multimedia/ffmpeg/libavfilter/vf_deshake.c`
- **Purpose**: CPU stabilization via block SAD motion estimation, global motion/rotation inference, and affine warping.
- **Key symbols/config**: `DeshakeContext`, options for search window (`rx/ry`), `blocksize`, `contrast`, search mode (`exhaustive|less`), edge fill mode, optional stats `filename`.
- **Core flow**: detect per-block motion from prev frame, robust-ish aggregate via mode + trimmed angle mean, exponential smoothing (`avg`), invert residual jitter, apply transform (`ff_affine_transform`).
- **Dependencies**: pixelutils SAD function, transform helpers (`ff_get_matrix`, `ff_affine_transform`), planar YUV formats.
- **Integration role**: software fallback stabilizer without GPU dependency.
- **Risks**: single-frame reference is fragile on cuts/occlusion, hard requirement `rx` multiple-of-16, simplistic global model can fail on parallax/non-rigid motion, border fill artifacts depend on `edge`.
- **Study notes**: contrast gating and histogram voting dominate behavior; tuning `blocksize/contrast/rx/ry` is critical per content.

### `sources/multimedia/ffmpeg/libavfilter/vf_deshake_opencl.c`
- **Purpose**: GPU/OpenCL feature-based stabilization with motion-path smoothing and optional adaptive crop.
- **Key symbols/config**: `DeshakeOpenCLContext`, kernels for grayscale/Harris/refine/BRIEF/match/transform/crop, motion ringbuffers (`RingbufX/Y/Rot/ScaleX/ScaleY`), options `tripod`, `debug`, `adaptive_crop`, `smooth_strength`, `smooth_window_multiplier`.
- **Core flow**: `queue_frame` extracts matches and estimates affine (RANSAC + error minimization), stores absolute camera path; `filter_frame` applies Gaussian-smoothed path correction and transforms frame; `activate` manages buffering/EOF drain.
- **Dependencies**: OpenCL filter framework, framequeue/fifo infra, transform math, hardware frames (`AV_PIX_FMT_OPENCL`).
- **Integration role**: high-quality hw-accelerated stabilizer with lookahead smoothing and debug instrumentation.
- **Risks**: large state/memory footprint, many failure points in OpenCL resource lifecycle, fallback to zero-motion on low match counts can cause discontinuities, latency proportional to smoothing window.
- **Study notes**: architecture separates motion extraction and rendering cleanly; smoothing/window boundary handling (`data_start_offset/data_end_offset`) is central to stability around cuts.

### `sources/multimedia/ffmpeg/libavfilter/vf_despill.c`
- **Purpose**: Chroma spill suppression for green/blue screen composites on packed RGBA-family formats.
- **Key symbols/config**: `DespillContext`, options `type`, `mix`, `expand`, per-channel scales (`red/green/blue`), `brightness`, optional `alpha` rewrite.
- **Core flow**: per-pixel spillmap from dominant key color vs mixed other channels, apply scaled correction, optional alpha set from inverse spill.
- **Dependencies**: packed 8-bit ARGB/RGBA/ABGR/BGRA only; slice-threaded via `ff_filter_execute`.
- **Integration role**: keying cleanup stage before/after chroma-key compositing.
- **Risks**: aggressive scales clip channels; alpha mode repurposes alpha semantics; no linear-light processing (all 8-bit gamma-space math).
- **Study notes**: runtime-changeable options (`AV_OPT_FLAG_RUNTIME_PARAM`) make it suitable for live tuning.

### `sources/multimedia/ffmpeg/libavfilter/vf_detelecine.c`
- **Purpose**: Inverse telecine by applying user pattern of displayed fields per frame and reconstructing output frames/fields.
- **Key symbols/config**: `DetelecineContext`, options `first_field`, numeric `pattern` (default `"23"`), `start_frame` offset, internal field skip state (`nskip_fields`, `occupied`, `temp` frame).
- **Core flow**: validate pattern, compute output fps/time-base scaling from pattern ratio, buffer fields across frames as needed, emit 0–2 output frames depending on pattern state.
- **Dependencies**: software pixel formats only (explicit query excludes hwaccel/bitstream/pal), per-plane field copy with stride/chroma handling.
- **Integration role**: cadence restoration in film/video conversion chains.
- **Risks**: requires CFR input; wrong pattern/phase (`start_frame`) causes combing or cadence errors; state machine complexity around len==1/occupied edge cases.
- **Study notes**: pattern parser and field-combining logic are tightly coupled; test with known 3:2 and cut-in-the-middle inputs.

### `sources/multimedia/ffmpeg/libavfilter/vf_displace.c`
- **Purpose**: Pixel displacement using two map inputs (`xmap`, `ymap`) to warp source frame.
- **Key symbols/config**: `DisplaceContext`, `edge` mode (`blank|smear|wrap|mirror`), `FFFrameSync` for 3-input sync, planar vs packed execution paths.
- **Core flow**: framesync source/xmap/ymap, per-pixel offset `(map-128)`, sample according to edge policy, multithreaded slicing.
- **Dependencies**: 3 synchronized video streams with matching geometry; broad pixfmt support including planar YUV and packed RGB/RGBA.
- **Integration role**: general warp/distortion effect and map-driven compositing primitive.
- **Risks**: per-component displacement in packed path can produce color fringing; map stream time-base mismatch handled by framesync policy but may produce unintuitive holds/repeats.
- **Study notes**: edge handling is explicit and deterministic; good reference for multi-input filter synchronization patterns.

### `sources/multimedia/ffmpeg/libavfilter/vf_dnn_classify.c`
- **Purpose**: DNN classification on detected regions/targets, attaching class labels/confidences into detection bbox side data.
- **Key symbols/config**: `DnnClassifyContext`, options `confidence`, `labels`, `target`, backend (OpenVINO path enabled here), postproc callback `dnn_classify_post_proc`.
- **Core flow**: enqueue frames for async classification (`ff_dnn_execute_model_classification`), drain results in `activate`, optionally flush on EOF, write `classify_labels/confidences` per bbox.
- **Dependencies**: DNN common layer, pre-existing `AV_FRAME_DATA_DETECTION_BBOXES` side data expected, optional labels file parsing.
- **Integration role**: second-stage classifier in analytics pipeline (e.g., detector -> classifier -> draw/export).
- **Risks**: if side data absent postproc errors; synchronous polling with sleeps in flush path can add tail latency; label file robustness depends on line length/format.
- **Study notes**: appends model name to bbox header `source`; this enables provenance tracking across chained analytics filters.

### `sources/multimedia/ffmpeg/libavfilter/vf_dnn_detect.c`
- **Purpose**: DNN object detection filter producing `AV_FRAME_DATA_DETECTION_BBOXES`; supports SSD and YOLO-family post-processing.
- **Key symbols/config**: `DnnDetectContext`, options `model_type`, `confidence`, `labels`, YOLO params (`cell_w/cell_h/nb_classes/anchors`), backend (`TF`/`OV`).
- **Core flow**: run async model, backend-specific postproc (`ssd`, `yolo`, `yolov3/v4`), for YOLO collect candidates into FIFO then NMS-like overlap pruning via IOU/confidence.
- **Dependencies**: DNN abstraction, detection bbox side-data API, dynamic fifo for temporary candidate boxes.
- **Integration role**: primary analytics detector stage feeding overlays, tracking, or downstream `dnn_classify`.
- **Risks**: misconfigured YOLO parameters cause invalid decoding; overlap suppression is simple pairwise logic (not full NMS variants), output-shape assumptions are strict and backend-specific.
- **Study notes**: `config_input` derives model scale dimensions from runtime model input layout; crucial for coordinate remapping correctness.

