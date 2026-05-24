# Research: sources/multimedia/ffmpeg/libavfilter/vf_separatefields.c

Source group: `group-023524-84ecabe09464`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/vf_scroll.c`
- **Purpose:** Spatial wrap-around scroll of video planes with per-frame horizontal/vertical offsets.
- **Key symbols/options:** `ScrollContext`, `scroll_slice()`, `scroll()`, options `h|horizontal`, `v|vertical`, `hpos`, `vpos` (runtime speed changes supported).
- **Dependencies:** `av_pix_fmt_desc_get`, planar pixel format descriptors, `ff_filter_execute` slice threading.
- **Integration role:** Regular video filter (`ff_vf_scroll`) with many planar YUV/GBR/GRAY formats; allocates new output frame and copies props.
- **Risks:** Float accumulation (`h_pos`, `v_pos`) can drift over long runs; modulo and chroma subsampling rounding may create subtle chroma phase shifts.

### `sources/multimedia/ffmpeg/libavfilter/vf_selectivecolor.c`
- **Purpose:** Photoshop-like selective color correction by color ranges (reds/yellows/…/blacks) in RGB-domain frames.
- **Key symbols/options:** `SelectiveColorContext`, `register_range()`, `parse_psfile()`, `comp_adjust()`, generated `selective_color_*_{8,16}` kernels; options include per-range CMYK strings, `correction_method` (`absolute|relative`), `psfile`.
- **Dependencies:** `drawutils` RGBA map, `mid_pred` macro, FFmpeg side utilities for file mapping and pixel descriptors.
- **Integration role:** Slice-threaded metadata-preserving transform (`ff_vf_selectivecolor`) on packed RGB/BGR/RGBA/BGRA 8/16-bit formats.
- **Risks:** Parsing uses `sscanf` without strict token validation; PS file parsing mutates mapped buffer pointer/size during reads, so unmap correctness depends on API expectations.

### `sources/multimedia/ffmpeg/libavfilter/vf_separatefields.c`
- **Purpose:** Splits interlaced frames into two field-height frames, doubling frame rate and halving height.
- **Key symbols/options:** `SeparateFieldsContext.second` buffering, `extract_field()`, `flush_frame()`, custom `activate()` EOF handling.
- **Dependencies:** `av_pix_fmt_count_planes`, frame flag semantics (`INTERLACED`, `TOP_FIELD_FIRST`), filter link status forwarding macros.
- **Integration role:** Temporal re-timer filter (`ff_vf_separatefields`) that rewrites time base/frame rate and emits field sequence.
- **Risks:** PTS synthesis (`second->pts += inpicref->pts`) is unusual and worth verifying against expected timestamp model for all demuxer time bases.

### `sources/multimedia/ffmpeg/libavfilter/vf_setparams.c`
- **Purpose:** Metadata-only frame tagger for field order and color properties (range/primaries/TRC/colorspace/chroma location/alpha mode).
- **Key symbols/options:** `SetParamsContext`, large enum-backed AVOptions, `query_formats()` constraining advertised output color-space/range/alpha when forced.
- **Dependencies:** FFmpeg color enums (`AVCOL_*`, `AVCHROMA_LOC_*`, `AVALPHA_MODE_*`) and format negotiation helpers.
- **Integration role:** `setparams` plus split variants `setrange` and `setfield` (compile-time gated), all marked `AVFILTER_FLAG_METADATA_ONLY`.
- **Risks:** Can create signaling/content mismatch (metadata says one thing, samples unchanged), causing downstream conversion/display errors.

### `sources/multimedia/ffmpeg/libavfilter/vf_sharpen_npp.c`
- **Purpose:** GPU sharpen using NVIDIA NPP on CUDA frames.
- **Key symbols/options:** `NPPSharpenContext`, `nppiFilterSharpenBorder_8u_C1R`, CUDA context push/pop via `CHECK_CU`, option `border_type` (currently replicate only).
- **Dependencies:** CUDA hwframes (`AVHWFramesContext`), NPP headers/libs, FFmpeg CUDA internals.
- **Integration role:** Hardware-frame-aware filter (`FF_FILTER_FLAG_HWFRAME_AWARE`) accepting `AV_PIX_FMT_CUDA` and sharpening YUV420P/YUV444P surfaces.
- **Risks:** `nppsharpen_config_props()` ignores return value from `nppsharpen_config`; config failures may be silently lost. Error paths also collapse to `ENOMEM`, masking root cause.

### `sources/multimedia/ffmpeg/libavfilter/vf_shear.c`
- **Purpose:** Geometric shear transform with nearest/bilinear interpolation and configurable fill color.
- **Key symbols/options:** `ShearContext`, `filter_slice_nn*`, `filter_slice_bl*`, runtime options `shx`, `shy`, `fillcolor`, `interp`.
- **Dependencies:** `ff_draw_*` helpers for background fill, pixdesc subsampling/depth logic, slice threading.
- **Integration role:** Generic planar transform (`ff_vf_shear`) over many YUV/GBR/GRAY(+alpha) formats with runtime command support.
- **Risks:** Out-of-bounds samples are left as pre-filled background only; if `fillcolor=none`, untouched pixels rely on uninitialized buffer content unless upstream allocator clears.

### `sources/multimedia/ffmpeg/libavfilter/vf_showinfo.c`
- **Purpose:** Diagnostic logger for per-frame core properties, checksums/stats, and extensive side-data dumps.
- **Key symbols/options:** `ShowInfoContext`, `filter_frame()`, many `dump_*` helpers (HDR10+, Dolby Vision, film grain, ROI, detection boxes, etc.), options `checksum`, `udu_sei_as_ascii`.
- **Dependencies:** Broad `libavutil` metadata structs/APIs, adler32, pixel descriptor and timestamp helpers.
- **Integration role:** Metadata-only passthrough filter used for debugging/validation pipelines.
- **Risks:** Very high log volume and CPU overhead on checksum/stat paths; sensitive metadata payloads may be printed into logs.

### `sources/multimedia/ffmpeg/libavfilter/vf_showpalette.c`
- **Purpose:** Visualizes PAL8 frame palette as a 16x16 color grid image.
- **Key symbols/options:** `ShowPaletteContext.size`, `disp_palette()`, option `s` (cell size).
- **Dependencies:** Input PAL8 palette plane interpretation (`in->data[1]`), output RGB32 format negotiation.
- **Integration role:** Utility visualization filter (`PAL8 -> RGB32`) with output dimension `16 * size`.
- **Risks:** Assumes valid palette plane presence for each frame; malformed upstream PAL8 frames can produce undefined output.

### `sources/multimedia/ffmpeg/libavfilter/vf_shuffleframes.c`
- **Purpose:** Reorders frames in fixed-size groups according to a mapping expression.
- **Key symbols/options:** `ShuffleFramesContext.map/frames/pts`, `init()` parser for `mapping` tokens, `filter_frame()` group emission.
- **Dependencies:** frame cloning/freeing, simple tokenization via `av_strtok`.
- **Integration role:** Timeline-generic temporal rearranger; map value `-1` drops an output slot.
- **Risks:** Error propagation is weak when emitting multiple outputs (later success can overwrite earlier failure code). Reassigned PTS comes from output slot order, not cloned source frame PTS.

### `sources/multimedia/ffmpeg/libavfilter/vf_shufflepixels.c`
- **Purpose:** Permutes pixels horizontally, vertically, or by blocks, with optional inverse mapping.
- **Key symbols/options:** `ShufflePixelsContext`, map builders (`make_*_map`), kernels `shuffle_{horizontal,vertical,block}{8,16}`, options `mode`, `direction`, `w/h`, `seed`.
- **Dependencies:** LFG RNG, pixdesc plane geometry/depth, slice-thread execution.
- **Integration role:** Per-frame deterministic spatial permutation filter (map built once at config).
- **Risks:** In `block` mode, non-multiple frame dimensions leave edge areas outside full blocks; map coverage for those pixels must be validated to avoid undefined mapping reads.

### `sources/multimedia/ffmpeg/libavfilter/vf_shuffleplanes.c`
- **Purpose:** Rewires output plane pointers to arbitrary input plane indices.
- **Key symbols/options:** `ShufflePlanesContext.map[4]`, `query_formats()` validation against plane count/chroma class, `copy` safeguard when a plane is reused.
- **Dependencies:** pixel format descriptors, plane counting, frame copy/props APIs.
- **Integration role:** Lightweight planar routing filter for YUV/GBR/gray-like formats (non-paletted, non-hwaccel).
- **Risks:** Reused-plane mode forces full frame copy; performance hit for high-res content.

### `sources/multimedia/ffmpeg/libavfilter/vf_signalstats.c`
- **Purpose:** Computes luminance/chroma/saturation/hue statistics and anomaly metrics; can optionally highlight detected issues.
- **Key symbols/options:** `SignalstatsContext`, histograms (`histy/u/v/sat`), filters `TOUT/VREP/BRNG`, metadata keys `lavfi.signalstats.*`, options `stat`, `out`, `color`.
- **Dependencies:** YUV planar formats only, threaded per-slice analysis, temporary sat/hue auxiliary frames.
- **Integration role:** Analysis filter that attaches numeric metadata and optional marked-up output frames.
- **Risks:** Heavy CPU/memory footprint (histograms up to `1<<depth`, extra frames, previous-frame clone). Mixed float/int math for hue/sat may differ slightly across platforms.

### `sources/multimedia/ffmpeg/libavfilter/vf_signature.c`
- **Purpose:** Computes MPEG-7 video signatures, exports XML/binary signatures, and optionally performs multi-input similarity lookup.
- **Key symbols/options:** `SignatureContext` options (`detectmode`, thresholds, `filename`, `format`, `nb_inputs`), dynamic input pads, core `filter_frame()` signature extraction, `request_frame()` EOF export + lookup.
- **Dependencies:** `signature.h` types, inlined `signature_lookup.c`, bitwriter (`put_bits`), file I/O helpers.
- **Integration role:** Advanced multi-stream analysis/matching filter with dynamic-input graph behavior.
- **Risks:** Complex memory lifecycle with many early-return paths; failures can leak partial allocations. Algorithm has overflow-avoidance fallback (`divide`) that trades precision for safety.

### `sources/multimedia/ffmpeg/libavfilter/vf_siti.c`
- **Purpose:** Computes SI/TI (Spatial/Temporal Information) metrics and writes per-frame metadata.
- **Key symbols/options:** `SiTiContext`, Sobel kernels `X_FILTER/Y_FILTER`, `convolve_sobel()`, `calculate_motion()`, metadata keys `lavfi.siti.si` and `.ti`, option `print_summary`.
- **Dependencies:** YUV420/422 8-bit and 10-bit formats, limited/full range handling, per-frame float matrices.
- **Integration role:** Metadata-only quality-complexity analysis filter for QC workflows.
- **Risks:** `uninit()` summary divides by `nb_frames`; if no frames processed and summary enabled, this needs guarding.

### `sources/multimedia/ffmpeg/libavfilter/vf_smartblur.c`
- **Purpose:** Edge-aware blur via Gaussian smoothing plus thresholded restoration logic.
- **Key symbols/options:** `SmartblurContext` per-channel params (`luma/chroma/alpha radius/strength/threshold`), `alloc_sws_context()`, `blur()` threshold branches.
- **Dependencies:** libswscale (`SwsContext`, Gaussian vectors), planar YUV/gray formats.
- **Integration role:** Stylized denoise/smooth filter with per-plane behavior.
- **Risks:** `config_props()` does not check return values from `alloc_sws_context()`, so context setup failures may surface later as runtime faults.

### `sources/multimedia/ffmpeg/libavfilter/vf_spp.c`
- **Purpose:** Simple postprocessing/deblocking-like filter using block DCT, thresholding, and inverse DCT accumulation.
- **Key symbols/options:** `SPPContext`, threshold modes `hard|soft`, quality `log2_count`, optional fixed `qp`, B-frame QP policy, runtime `process_command("quality"/"level")`.
- **Dependencies:** `AVDCT` backend (`avcodec_dct_*`), QP extraction (`qp_table.h`), SIMD init hook `ff_spp_init_x86`.
- **Integration role:** CPU postprocess filter for many planar YUV/GBR/gray formats (8/9/10-bit paths included).
- **Risks:** Relies on QP availability unless forced `qp`; quality path has substantial compute cost and multiple temp buffers.

### `sources/multimedia/ffmpeg/libavfilter/vf_spp.h`
- **Purpose:** Internal header defining `SPPContext` and x86 init hook for `vf_spp`.
- **Key symbols/config:** `MAX_LEVEL`, `SPPContext` fields (DCT state, temp/src buffers, QP table cache, function pointers `store_slice`/`requantize`).
- **Dependencies:** `libavcodec/avdct.h`, `libavutil/video_enc_params.h`, `avfilter.h`.
- **Integration role:** Shared contract between generic SPP implementation and architecture-specific optimizations.
- **Risks:** Function-pointer based dispatch requires consistent initialization order (`preinit/config_input`) to avoid null call sites.

