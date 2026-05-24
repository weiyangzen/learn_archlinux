# Research: sources/multimedia/ffmpeg/libavfilter/vf_dnn_processing.c

Source group: `group-023513-2dfa56e4ab4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavfilter/vf_dnn_processing.c`
- **Purpose**: Generic video filter wrapper that runs a DNN model per frame (`dnn_processing`), with async result draining and limited pixel-format support.
- **Important symbols/config**: `DnnProcessingContext`, `ff_dnn_init/get_input/get_output/execute_model/get_result/flush`, options `dnn_backend={tensorflow|openvino|torch}`, `pix_fmts` whitelist, `check_modelinput_inlink()` validation, `prepare_uv_scale()` and `copy_uv_planes()` for YUV chroma handling when model affects only luma-like data.
- **Dependencies**: `dnn_filter_common.h` DNN abstraction, libswscale (`sws_getContext/sws_scale`) for UV resize, core lavfi scheduling (`activate`, status forward/ack).
- **Integration role**: Sits as a transform filter in lavfi; negotiates in/out geometry via `ff_dnn_get_output`, queues frames into backend, emits completed outputs asynchronously.
- **Risks**: Strict model-input constraints (dtype must be `DNN_FLOAT`, channel checks) cause hard failure; `flush_frame()` polls with `av_usleep`, potential latency; UV copy/scale paths are format-sensitive and easy to regress for chroma-subsampled formats.
- **Study notes**: Trace lifecycle `init -> config_input/output -> activate -> flush_frame -> uninit`; compare with other DNN filters to understand common async contract.

### FILE: `sources/multimedia/ffmpeg/libavfilter/vf_drawbox.c`
- **Purpose**: CPU draw primitives for `drawbox` and `drawgrid`; mutates writable input frames and supports expression-based geometry.
- **Important symbols/config**: `DrawBoxContext`, expression vars (`x,y,w,h,t,dar,sar,hsub,vsub`), options (`color`, `replace`, `box_source`), dispatch via `draw_region` vs `draw_region_rgb_packed`, region predicates `pixel_belongs_to_box/grid`.
- **Dependencies**: `av_expr_parse_and_eval` for runtime math, `av_parse_color`, pixel-format descriptor utilities, detection bbox side data (`AV_FRAME_DATA_DETECTION_BBOXES`).
- **Integration role**: Timeline-capable overlay-style filter; can use explicit params or per-frame detection side data to render boxes.
- **Risks**: Per-pixel loops are CPU-heavy at high resolutions; bbox side-data path mutates `s->x/y/w/h` per loop (statefulness matters); tabular expression re-evaluation loop may hide malformed expressions until final pass.
- **Study notes**: Focus on alpha semantics (`replace` vs blend) and packed vs planar codepaths; `process_command` rollback logic is important for runtime reconfiguration safety.

### FILE: `sources/multimedia/ffmpeg/libavfilter/vf_drawbox_vaapi.c`
- **Purpose**: Hardware-accelerated VAAPI variant of drawbox (`drawbox_vaapi`) using VPP composition passes.
- **Important symbols/config**: `DrawboxVAAPIContext`, expression parsing in `drawbox_vaapi_config_output`, rectangles `outer_rect/inner_rect`, cached `outer_frame`, options mirror CPU version (`x/y/w/h/t/color/replace`).
- **Dependencies**: `vaapi_vpp.h` helpers (`ff_vaapi_vpp_*`), VAAPI pipeline params/blend state, hardware frame contexts (`av_hwframe_ctx_alloc/init/get_buffer`).
- **Integration role**: Acts in hwframe pipelines; keeps data on GPU surfaces and composes box via multiple render-picture operations.
- **Risks**: Requires valid hw context; allocation/init failures are fatal; alpha blending behavior differs depending on `replace` and channel alpha; cached `outer_frame` lifecycle must remain coherent across config changes.
- **Study notes**: Compare output visual parity with CPU `drawbox` (especially border thickness/fill and alpha) since implementation strategy is fundamentally different.

### FILE: `sources/multimedia/ffmpeg/libavfilter/vf_drawtext.c`
- **Purpose**: Full-featured text renderer (`drawtext`) with expression expansion, font loading, shaping, glyph caching, box/border/shadow, and optional detection-label source.
- **Important symbols/config**: Large `DrawTextContext`; options include `text/textfile/font*`, position/alpha/color expressions, `text_align`, `y_align`, `box*`, `reload`, `text_source`, timecode, `ft_load_flags`; core flow in `draw_text()`, `measure_text()`, `load_glyph()`, `command()` reinit path.
- **Dependencies**: FreeType, HarfBuzz, optional FriBidi and Fontconfig, FF text expansion utilities, frame metadata and detection bbox side-data APIs.
- **Integration role**: Central subtitle/overlay-like lavfi component with runtime command support and per-frame dynamic expressions.
- **Risks**: Very stateful memory graph (glyph trees, line arrays, hb buffers) with many failure points; runtime `reinit` swaps full context and can be fragile; dynamic text from side data uses `strcpy/strcat` against preallocated buffer assumptions.
- **Study notes**: Read in layers: init/loading, shaping/metrics, rasterization/blending, runtime command handling; this file is a key reference for complex lavfi state management.

### FILE: `sources/multimedia/ffmpeg/libavfilter/vf_drawvg.c`
- **Purpose**: Vector-graphics scripting filter (`drawvg`) built on Cairo; includes a custom language (VGS) parser + interpreter.
- **Important symbols/config**: VGS command table (`vgs_commands`), parser structures (`VGSParser`, tokens, `VGSProgram`), eval state (`VGSEvalState`), expression functions (`pathlen`, `randomg`, `p`), filter options `script`/`file`.
- **Dependencies**: Cairo drawing API, `av_expr` evaluator, frame metadata dictionary, FF utilities for tokenization/string/memory.
- **Integration role**: Parses script once at init, executes per frame over writable RGB-like formats by drawing directly onto frame memory via Cairo surface.
- **Risks**: Script complexity/recursion bounded but still potentially expensive; parser has no recovery (first syntax error aborts); color/variable duality and `p()` side-channel behavior are subtle and may surprise maintainers.
- **Study notes**: Treat as mini-VM: parse to AST-like program, then switch-dispatch interpreter; good case study for embedding a DSL in lavfi.

### FILE: `sources/multimedia/ffmpeg/libavfilter/vf_edgedetect.c`
- **Purpose**: Edge detection filter implementing Canny-like pipeline with selectable output modes (`wires`, `colormix`, `canny`).
- **Important symbols/config**: `EdgeDetectContext`, per-plane buffers (`tmpbuf`, `gradients`, `directions`), thresholds `low/high` converted to 8-bit, `filter_planes` mask.
- **Dependencies**: `edge_common.h` kernels (`ff_gaussian_blur_8`, `ff_sobel_8`, `ff_non_maximum_suppression`, `ff_double_threshold`), pixel-format negotiation based on mode.
- **Integration role**: Per-frame planar processing stage in lavfi; may process in place when writable and mode allows.
- **Risks**: Allocations scale with frame size per plane; threshold tuning strongly affects output quality; mode-dependent format constraints can break graph negotiation.
- **Study notes**: Pipeline is explicit and educational for classical vision in FFmpeg; inspect `filter_planes` behavior for chroma-only or luma-only use cases.

### FILE: `sources/multimedia/ffmpeg/libavfilter/vf_elbg.c`
- **Purpose**: Posterization/quantization filter using ELBG clustering, optionally emitting `PAL8`.
- **Important symbols/config**: `ELBGFilterContext`, `codeword`/`codebook` buffers, `codebook_length`, `nb_steps`, `seed`, `pal8`, `use_alpha`; core call `avpriv_elbg_do`.
- **Dependencies**: `libavcodec/elbg.h` clustering engine, random generator `AVLFG`, pixel descriptor + RGBA map helpers.
- **Integration role**: Frame-level quantizer in lavfi; either rewrites source pixels to nearest codebook color or emits palette-indexed output.
- **Risks**: High memory/CPU cost at large resolutions and large codebooks; `pal8` restricted to max 256 entries; alpha handling changes quantization space and can alter visual stability frame-to-frame.
- **Study notes**: Good reference for wrapping codec-side algorithms inside filters and for dual-format output negotiation.

### FILE: `sources/multimedia/ffmpeg/libavfilter/vf_entropy.c`
- **Purpose**: Metadata-only analyzer computing per-plane entropy (normal histogram entropy or diff-histogram entropy).
- **Important symbols/config**: `EntropyContext`, `mode={normal|diff}`, dynamic histogram sized by bit depth, metadata keys `lavfi.entropy.*` and normalized variants.
- **Dependencies**: Pixel-format descriptors, frame metadata dictionary APIs; supports many YUV/GBRP/GRAY depths.
- **Integration role**: Pass-through filter that annotates frames for downstream inspection/automation without modifying pixels.
- **Risks**: Histogram buffer size grows as `1<<depth`; per-frame full histogram scans are expensive on high bit depth; diff mode meaning is less standard than Shannon entropy and may be misinterpreted.
- **Study notes**: Useful for quality telemetry pipelines; check consumer expectations for metadata key naming and numeric ranges.

### FILE: `sources/multimedia/ffmpeg/libavfilter/vf_epx.c`
- **Purpose**: Pixel-art scaler using EPX algorithm with scale factor `n=2` or `n=3`.
- **Important symbols/config**: `EPXContext.n`, slice workers `epx2_slice` / `epx3_slice`, `AVFILTER_FLAG_SLICE_THREADS`, output size multiplication in `config_output`.
- **Dependencies**: Thread execution (`ff_filter_execute`), fixed RGBA-family pixel formats.
- **Integration role**: Spatial upscaler in filter graphs, optimized for crisp edge-preserving enlargement of low-res graphics.
- **Risks**: Limited format support (32-bit packed RGBA variants only); algorithm assumptions are hardcoded around single packed plane; quality characteristics may not suit natural video.
- **Study notes**: Good example of per-slice deterministic neighborhood transforms and lavfi thread partitioning.

### FILE: `sources/multimedia/ffmpeg/libavfilter/vf_eq.c`
- **Purpose**: Classic equalizer filter (`eq`) for brightness/contrast/saturation/gamma with expression-driven runtime control.
- **Important symbols/config**: `EQContext`, parsed expressions for each control, `eval` mode (`init` vs `frame`), LUT path (`create_lut/apply_lut`) vs fast process path (`eq->process`).
- **Dependencies**: `vf_eq.h` shared structures + default/x86 processing init, expression evaluator, planar YUV/gray formats.
- **Integration role**: Core color-adjust transform, timeline-capable and runtime command-updatable via `process_command`.
- **Risks**: Per-frame expression eval can add overhead; value clipping and gamma interactions can produce unintuitive results; command parsing failures keep previous expressions (safe but potentially confusing operationally).
- **Study notes**: Observe `check_values()` decision tree for performance behavior; chroma planes use saturation via contrast-like scaling.

### FILE: `sources/multimedia/ffmpeg/libavfilter/vf_eq.h`
- **Purpose**: Shared definitions/inline helpers for `vf_eq` implementation, including parameter structs and default C pixel adjuster.
- **Important symbols/config**: `var_names` (`n,r,t`), `EQParameters`/`EQContext`, `process_c()` fast integer adjustment, `ff_eq_init()` dispatch hook to x86 optimized path.
- **Dependencies**: `avfilter.h`, `libavutil/eval.h`, optional x86 asm init function.
- **Integration role**: Internal contract between generic `vf_eq.c` control logic and platform-specific processing backends.
- **Risks**: Header-level static symbols/functions require careful include discipline; integer math in `process_c()` is performance-oriented and can be subtle to modify safely.
- **Study notes**: Read alongside `vf_eq.c`; this file captures the data model and low-level pixel math assumptions.

