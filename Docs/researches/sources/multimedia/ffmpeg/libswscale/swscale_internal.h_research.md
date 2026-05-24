# Research: sources/multimedia/ffmpeg/libswscale/swscale_internal.h

Source group: `group-023612-6674903cbcfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libswscale/rgb2rgb.h`

**Purpose**
- Public/internal declaration surface for low-level pixel-format converters used by `libswscale` RGB/YUV paths.
- Defines function-pointer ABI for runtime CPU-dispatched implementations (C baseline + arch-specific overrides).

**Important symbols / configuration**
- Large set of converter function pointers: `rgb24tobgr32`, `rgb32to16`, `rgb15to32`, etc.
- Byte permutation helpers: `shuffle_bytes_*`.
- Planar/packed YUV bridge functions: `yv12toyuy2`, `yuv422ptoyuy2`, `yv12touyvy`, `yuv422ptouyvy`.
- RGB↔YUV helpers: `ff_rgb24toyv12` pointer + `ff_rgb24toyv12_c` fallback.
- Init entrypoints: `ff_sws_rgb2rgb_init`, plus arch hooks (`*_aarch64`, `*_x86`, `*_riscv`, `*_loongarch`).
- Embedded precondition docs (width/height multiples) are contract-like and still relevant for some fast paths.

**Dependencies**
- `stdint.h` only directly; real dependencies are in implementation files and `swscale_internal.h` constants (`RY_IDX`, etc.).

**Integration role**
- Acts as the dispatch contract between generic swscale code and CPU-optimized conversion backends.
- Enables swscale init code to swap in best implementation per architecture.

**Risks**
- Many APIs encode assumptions on `src_size` granularity and pixel packing; misuse can overrun.
- Function pointers are mutable globals; init ordering/thread-safety matters.
- Stated dimension constraints may be violated by callers unless guarded higher up.

**Study notes**
- Track where `ff_sws_rgb2rgb_init()` is called and when pointers are overridden by arch code.
- Cross-check each pointer declaration against assignment sites to detect dead or uninitialized paths.

---

## `sources/multimedia/ffmpeg/libswscale/rgb2rgb_template.c`

**Purpose**
- C reference implementations for RGB/BGR bit-depth conversion, channel shuffles, planar/packed YUV repacking, and helper interleave/deinterleave routines.
- Provides default function-pointer assignments in `rgb2rgb_init_c()`.

**Important symbols / configuration**
- Core converters: `rgb24tobgr32_c`, `rgb32tobgr24_c`, `rgb15to16_c`, `rgb16to15_c`, `rgb{24,32}<->16/15`.
- Endianness-specialized behavior via `#if HAVE_BIGENDIAN`.
- Shuffle generator macro: `DEFINE_SHUFFLE_BYTES(...)`.
- Planar↔packed YUV kernels: `yuvPlanartoyuy2_c`, `yuvPlanartouyvy_c`, `yv12toyuy2_c`, `yuv422ptouyvy_c`, etc.
- Scaling helper: `planar2x_c`.
- RGB24→YV12 conversion: `ff_rgb24toyv12_c` using matrix coefficients and 2x2 chroma averaging.
- Packed YUV extractors: `extract_even*`, `extract_odd*`; used in `yuyvtoyuv{420,422}_c` and `uyvytoyuv{420,422}_c`.
- Registration hub: `rgb2rgb_init_c()` assigns all exported pointers.

**Dependencies**
- `libavutil/attributes.h` (`av_cold`) and numerous macros/constants from `swscale_internal.h` (`RY_IDX`, `RGB2YUV_SHIFT`, `AV_CEIL_RSHIFT`).

**Integration role**
- Baseline correctness path and fallback when SIMD/arch code unavailable.
- Also defines canonical semantics that optimized backends are expected to match.

**Risks**
- Frequent pointer casts (`uint8_t*` to `uint16_t*`/`uint32_t*`) can rely on alignment behavior.
- Some routines assume width multiples and packed layout conventions; invalid input shape can corrupt output.
- FIXME notes indicate chroma interpolation simplifications (quality/accuracy tradeoff).

**Study notes**
- Compare each C function to architecture overrides for bit-exactness.
- Verify how odd widths/heights are handled (some are supported via ceil-shifts, others expect even dimensions).

---

## `sources/multimedia/ffmpeg/libswscale/slice.c`

**Purpose**
- Manages slice/ring-buffer memory and constructs the internal filter descriptor pipeline for swscale processing.

**Important symbols / configuration**
- Memory lifecycle: `alloc_slice`, `alloc_lines`, `free_lines`, `free_slice`.
- Ring-buffer maintenance: `ff_rotate_slice`.
- Source binding into slice lines: `ff_init_slice_from_src`.
- Buffer priming helper: `fill_ones` (MMX-oriented initialization).
- Sizing logic: `get_min_buffer_size` computes required ring depth from vertical filter positions/sizes.
- Pipeline init/free: `ff_init_filters`, `ff_free_filters`.
- Descriptor chain setup includes optional gamma, luma/chroma fmt conversion, horizontal scale, vertical scale.

**Dependencies**
- `libavutil/mem.h` allocators/asserts; `swscale_internal.h` for `SwsInternal`, filter APIs, constants (`MAX_LINES_AHEAD`), pixel-format predicates.

**Integration role**
- Bridges static context configuration (filters, formats) to executable per-slice processing graph (`SwsFilterDescriptor[]` + `SwsSlice[]`).
- Critical for streaming/sliced scaling correctness and memory efficiency.

**Risks**
- Complex ownership flags (`should_free_lines`, ring aliasing) are error-prone under partial init/failure paths.
- Contiguous U/V line allocation assumption is hard requirement for older MMX vertical code.
- Off-by-one or bad sliceY/sliceH updates can cause stale-line reuse in ring mode.

**Study notes**
- Trace `descIndex[]`, `numSlice`, `numDesc` construction; it explains execution order used later in `ff_swscale`.
- Failure-path auditing is important: `goto cleanup` correctness relies on `ff_free_filters` idempotency.

---

## `sources/multimedia/ffmpeg/libswscale/swscale.c`

**Purpose**
- Main scaling/conversion engine and API glue for both legacy and dynamic graph-based frame workflows.

**Important symbols / configuration**
- Horizontal scaling cores: `hScale8To15_c`, `hScale8To19_c`, `hScale16To15_c`, `hScale16To19_c`.
- Range conversion math + kernels: `solve_range_convert`, `ff_sws_init_range_convert`, `lum/chrRange{To,From}Jpeg{,16}_c`.
- Core execution loop: `ff_swscale` (slice buffering, descriptor process passes, dithering/MMX behavior, alpha plane fill).
- Context init: `sws_init_swscale`, `ff_sws_init_scale`.
- Palette and XYZ transforms: `ff_update_palette`, `xyz12Torgb48_c`, `rgb48Toxyz12_c`, `ff_sws_init_xyzdsp`.
- Public operation path: `scale_internal` plus wrappers `sws_scale`, `sws_scale_frame`, `sws_frame_*`, `sws_send_slice`, `sws_receive_slice`.
- Validation/setup: `validate_params`, `sws_frame_setup`.
- Threaded output slicing: `ff_sws_slice_worker`.

**Dependencies**
- Heavy use of `libavutil` (pixdesc, mem, cpu, hwcontext, frame/buffer APIs), `swscale_internal.h`, and optional Vulkan path (`CONFIG_VULKAN`).

**Integration role**
- Orchestrates the full conversion pipeline from API-level frame/slice input to output, choosing unscaled fast paths, cascaded graphs, or full filtered scaling.
- Central point where architecture-specific output/input/range conversion function pointers are consumed.

**Risks**
- Highly stateful (`dstY`, `sliceDir`, `lastIn*Buf`): misuse across irregular slice ordering can fail.
- Alignment-sensitive SIMD paths can silently degrade performance or require special handling near tail lines.
- Multiple mode combinations (legacy/dynamic, cascaded, gamma, XYZ, threaded slicing) increase interaction complexity and regression risk.

**Study notes**
- Read `scale_internal` first to understand mode switching and pointer normalization.
- Then map `ff_swscale` loop to descriptor chain from `ff_init_filters` to understand line production/consumption invariants.

---

## `sources/multimedia/ffmpeg/libswscale/swscale.h`

**Purpose**
- External libswscale API header: public enums, `SwsContext` options, and scaling/conversion function declarations.

**Important symbols / configuration**
- Enums: `SwsDither`, `SwsAlphaBlend`, `SwsScaler`, `SwsFlags`, `SwsIntent`.
- Public context struct `SwsContext` with modern dynamic options and legacy fields.
- Modern API: `sws_scale_frame`, `sws_frame_setup`, format/colorspace test functions.
- Legacy API: `sws_init_context`, `sws_scale`, `sws_frame_start/send_slice/receive_slice/end`, `sws_getContext`.
- Colorspace APIs: `sws_getCoefficients`, `sws_setColorspaceDetails`, `sws_getColorspaceDetails`.
- Filter/vector utility types: `SwsVector`, `SwsFilter`.

**Dependencies**
- Public FFmpeg headers (`avutil.h`, `frame.h`, `pixfmt.h`, logging/version headers).

**Integration role**
- Stable ABI boundary for applications and other FFmpeg components.
- Encodes transition from legacy stateful slice API to dynamic frame/graph API.

**Risks**
- Mixed legacy + modern fields can confuse users; some flags/scaler bits are deprecated but still accepted.
- ABI caution: `SwsContext` extensible only by appending fields; internal size/layout not ABI-guaranteed.
- Incorrect use of slice alignment rules in legacy receive API leads to errors.

**Study notes**
- Distinguish “dynamic mode” (`sws_scale_frame`) vs “legacy initialized mode” semantics.
- Check deprecation notes before relying on old flag-style scaler selection.

---

## `sources/multimedia/ffmpeg/libswscale/swscale_internal.h`

**Purpose**
- Internal contract for libswscale core: private context (`SwsInternal`), helpers, function-pointer types, slice/filter structures, and init hooks.

**Important symbols / configuration**
- `SwsInternal` is the central mutable state: options, filter coeffs/positions, ring buffers, function pointers, temporary buffers, threading/graph state.
- Predicate helpers for pixel-format traits: `isYUV`, `isPlanarYUV`, `isAnyRGB`, `usePal`, `isSwappedChroma`, etc.
- Output/input function typedefs (`yuv2planar*`, `yuv2packed*`, `planar*_YV12_fn`) define pipeline call signatures.
- Slice model: `SwsPlane`, `SwsSlice`, `SwsFilterDescriptor`.
- Internal APIs: filter/slice init (`ff_init_filters`, `ff_init_slice_from_src`), runtime scaling (`ff_swscale`), per-arch init hooks.
- Static assertions lock struct offsets for x86 asm compatibility.

**Dependencies**
- `config.h`, `graph.h`, `swscale.h`, multiple libavutil/libavfilter internals, atomics.

**Integration role**
- Connects all implementation units (`slice.c`, `swscale.c`, arch backends, descriptors) through shared data model and function signatures.
- Carries both algorithmic metadata (filters/ranges) and platform-tuned execution state.

**Risks**
- Offset-sensitive asm coupling means struct field movement can break x86 paths; guarded by `static_assert` but still maintenance-heavy.
- Large state surface increases chance of partially initialized or inconsistent state when error paths are hit.
- Many inline predicates depend on accurate `AVPixFmtDescriptor`; bad descriptors propagate widely.

**Study notes**
- Use this header as the map of swscale architecture: dataflow is largely inferable from `SwsInternal` + descriptor structs.
- When debugging, inspect `desc[]`, `slice[]`, `lastIn*Buf`, `dstY`, and function pointers first; they explain most runtime behavior.

