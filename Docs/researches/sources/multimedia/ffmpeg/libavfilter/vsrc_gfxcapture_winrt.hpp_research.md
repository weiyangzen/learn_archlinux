# Research: sources/multimedia/ffmpeg/libavfilter/vsrc_gfxcapture_winrt.hpp

Source group: `group-023532-895039c5a6d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_gfxcapture_winrt.cpp`
- **Purpose:** Windows Graphics Capture (WinRT) source backend for FFmpeg `gfxcapture`, capturing a monitor/window into D3D11 hardware frames and outputting filtered video frames.
- **Important symbols/config:** `GfxCaptureContextCpp/Wgc/D3D`, `load_functions()`, `start_wgc_thread()/stop_wgc_thread()`, `run_on_wgc_thread()`, `find_capture_source()`, `prepare_render_resources()`, `render_capture_to_frame()`, `ff_gfxcapture_*` entrypoints.
- **Dependencies:** Win32/WinRT APIs (`graphicscapture`, `coremessaging`, `d3d11`, `d3dcompiler`, `dwmapi`), COM/WRL, FFmpeg hwcontext D3D11VA APIs, shader source from `vsrc_gfxcapture_shader.h`.
- **Integration role:** Implements init/config/activate/uninit hooks used by the `gfxcapture` filter path; bridges asynchronous WinRT capture callbacks to FFmpeg’s pull-based frame production.
- **Risks:** Tight thread/timeout coupling (1s waits), potential capture interruption on queue delays; many runtime API loads can fail on older Windows; resize/crop math depends on window-frame heuristics and may misalign on unusual window decorations.
- **Study notes:** Focus on lifecycle ordering: device setup → WGC thread init → frame pool/session callbacks → `process_frame_if_exists()` → render to D3D11 frame. Thread-safe shutdown paths and callback cancellation are central.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_gfxcapture_winrt.hpp`
- **Purpose:** C++ utility/header layer for WinRT capture backend.
- **Important symbols/config:** `FFComObject`, `FFTypedCBHandler`, `create_cb_handler`, `Win32Callback`, `make_win32_callback`, RAII deleters (`hmodule_ptr_t`, `handle_ptr_t`), MinGW forward declarations for missing WinRT interfaces.
- **Dependencies:** Windows headers/COM (`wrl`, `roapi`, `windows.foundation`), FFmpeg config macros (`HAVE_*` feature probes).
- **Integration role:** Provides compatibility and callback glue consumed by `vsrc_gfxcapture_winrt.cpp`.
- **Risks:** COM interface emulation relies on correct UUID/ABI declarations; portability edge cases if toolchain headers diverge.
- **Study notes:** This file is mostly infrastructure; behavior-critical logic is in `.cpp`.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_gradients.c`
- **Purpose:** Procedural gradient video source filter with multiple gradient geometries and animated rotation.
- **Important symbols/config:** `GradientsContext`, options (`type`, `speed`, `nb_colors`, `x0..y1`, `seed`, `duration`), projection function `project()`, per-depth draw paths (`draw_gradients_slice*`), `activate()`.
- **Dependencies:** FFmpeg frame/filter APIs, RNG (`AVLFG`), pixel-format descriptors, math (`atan2f`, `fmodf`, etc.).
- **Integration role:** Generates RGBA/RGBA64/GBRAPF32 frames directly in source filter pipeline (`ff_vsrc_gradients`).
- **Risks:** Type-specific math/normalization can produce abrupt transitions for spiral/circular modes; per-pixel CPU loops are expensive at large resolutions.
- **Study notes:** Key idea is decoupling spatial projection from color interpolation, then selecting depth-specific writer.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_life.c`
- **Purpose:** Conway’s Game of Life source filter with configurable rules, random or file-seeded initial state, optional “mold” decay coloring.
- **Important symbols/config:** `LifeContext`, `parse_rule()`, `init_pattern_from_file()`, `evolve()`, draw paths `fill_picture_monoblack`/`fill_picture_rgb`, options (`rule`, `stitch`, `mold`, colors, seed, ratio).
- **Dependencies:** FFmpeg file and random utilities, frame/filter APIs, pixel-format selection logic in `query_formats()`.
- **Integration role:** Source generator producing evolving simulation frames (`ff_vsrc_life`), switching output format based on selected visual mode.
- **Risks:** `evolve()` is branch-heavy and scalar; large grids are CPU-intensive. Rule parsing accepts two encodings; malformed strings fail hard.
- **Study notes:** Buffer ping-pong (`buf[2]`) and bitmask rules (`born_rule/stay_rule`) are core mechanics.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_mandelbrot.c`
- **Purpose:** Mandelbrot fractal renderer with zoom animation, coloring modes, morph perturbation, and cache-based acceleration.
- **Important symbols/config:** `MBContext`, enums `Outer/Inner`, caches (`point_cache/next_cache`), `draw_mandelbrot()`, interpolation shortcut `interpol()`, options for scale/iterations/bailout/morph/coloring.
- **Dependencies:** FFmpeg frame/filter/memory APIs, math functions, scalar fractal iteration.
- **Integration role:** Standalone source filter (`ff_vsrc_mandelbrot`) emitting `AV_PIX_FMT_0BGR32`.
- **Risks:** Very compute-heavy; cache can saturate (`cache too small` log) reducing speedups; numerical behavior depends on bailout/iteration choices.
- **Study notes:** Performance strategy is reuse/interpolate previous-frame points when zooming; disabled when morphing.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_mptestsrc.c`
- **Purpose:** MPEG-focused synthetic test source for visualizing transform/block/motion-related artifacts.
- **Important symbols/config:** `MPTestContext`, DCT basis generation (`init_idct()`, `idct()`), per-test drawers (`dc_test`, `freq_test`, `amp_test`, `cbp_test`, `mv_test`, `ring*`), test sequencing via `max_frames`.
- **Dependencies:** FFmpeg source-filter APIs and pixel format descriptor for chroma subsampling.
- **Integration role:** Emits YUV420P diagnostic frames to stress codec behavior (`ff_vsrc_mptestsrc`).
- **Risks:** Hardcoded 512x512 and YUV420P reduce generality; float IDCT reference path is not performance-oriented.
- **Study notes:** Useful as deterministic regression input for codec tuning and artifact inspection.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_perlin.c`
- **Purpose:** Grayscale Perlin noise generator with configurable octaves/persistence/scaling over x/y/time.
- **Important symbols/config:** `PerlinContext`, `ff_perlin_init()`, `ff_perlin_get()`, options (`octaves`, `persistence`, `xscale`, `yscale`, `tscale`, random mode/seed).
- **Dependencies:** Internal `perlin.h` engine, FFmpeg source/filter APIs.
- **Integration role:** Produces `GRAY8` procedural noise frames (`ff_vsrc_perlin`).
- **Risks:** Pixel-by-pixel scalar evaluation can be expensive at high resolutions; `av_log(...DEBUG...)` in inner loop is very costly if enabled.
- **Study notes:** Temporal evolution comes from `t = tscale * pts * time_base`.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_sierpinski.c`
- **Purpose:** Animated Sierpinski fractal source (carpet or triangle), with random walk viewport offsets.
- **Important symbols/config:** `SierpinskiContext`, `fill_sierpinski()`, `draw_carpet_slice()`, `draw_triangle_slice()`, motion logic in `draw_sierpinski()`.
- **Dependencies:** FFmpeg threading/filter APIs, RNG (`AVLFG`), integer fractal checks.
- **Integration role:** Slice-threaded source filter emitting `AV_PIX_FMT_0BGR32`.
- **Risks:** High CPU cost for carpet mode due to per-pixel iterative divisibility test; random movement may create abrupt visual drift for large `jump`.
- **Study notes:** Triangle mode uses fast bitwise property; carpet mode uses base-3 digit test.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_testsrc.c`
- **Purpose:** Large umbrella implementation of many classic FFmpeg video test sources (`testsrc`, `testsrc2`, `color`, `rgbtestsrc`, `yuvtestsrc`, bars, `allrgb`, `allyuv`, `zoneplate`, `colorchart`, etc.).
- **Important symbols/config:** Shared `TestSourceContext` + generic `activate()`/`config_props()`, many compile-time gated blocks (`CONFIG_*_FILTER`), per-filter options/classes/fill functions, runtime command support for some filters.
- **Dependencies:** FFmpeg drawutils, formats, font data, color/range metadata, threading helpers, extensive pixel-format handling.
- **Integration role:** Core source-pattern module in `libavfilter`; provides both functional test patterns and calibration assets.
- **Risks:** High complexity and many format-specific write paths raise maintenance risk; subtle per-format packing/alpha/chroma logic is error-prone.
- **Study notes:** Read as “framework + many pluggable generators”; most filters reuse shared lifecycle and differ mainly in `fill_picture_fn` and format negotiation.

## `sources/multimedia/ffmpeg/libavfilter/vsrc_testsrc_vulkan.c`
- **Purpose:** Vulkan-backed test source (currently `color_vulkan`) producing hardware Vulkan frames via compute shader.
- **Important symbols/config:** `TestSrcVulkanContext`, `init_filter()`, `testsrc_vulkan_activate()`, `testsrc_vulkan_config_props()`, push constants `TestSrcVulkanPushData`, shader binary `ff_color_comp_spv_*`.
- **Dependencies:** FFmpeg Vulkan framework (`vulkan_filter.h`), color conversion helpers, Vulkan exec/shader helpers.
- **Integration role:** Hardware-native analogue of software `color` source; feeds downstream Vulkan filters without CPU roundtrip.
- **Risks:** Requires valid Vulkan device context; output-format/range mapping correctness depends on component permutation and descriptor metadata.
- **Study notes:** The filter precomputes packed per-plane color constants once, then dispatches compute for frame fill.

## `sources/multimedia/ffmpeg/libavfilter/vulkan.c`
- **Purpose:** Local compilation bridge to `libavutil` Vulkan implementation.
- **Important symbols/config:** `#include "libavutil/vulkan.c"`.
- **Dependencies:** `libavutil` Vulkan core implementation.
- **Integration role:** Makes Vulkan utility implementation available in `libavfilter` build unit context.
- **Risks:** Include-based `.c` reuse can complicate symbol ownership/build diagnostics.
- **Study notes:** No standalone logic here.

## `sources/multimedia/ffmpeg/libavfilter/vulkan_filter.c`
- **Purpose:** Shared Vulkan filter infrastructure for context setup and compute dispatch helpers.
- **Important symbols/config:** `ff_vk_filter_init_context`, `ff_vk_filter_config_input/output`, dispatch helpers `ff_vk_filter_process_simple`, `ff_vk_filter_process_2pass`, `ff_vk_filter_process_Nin`.
- **Dependencies:** FFmpeg HW frames/device Vulkan contexts, Vulkan loader/functions, shader/exec helper APIs.
- **Integration role:** Backbone for many Vulkan filters; handles frame-context reuse validation, image barriers/layouts, descriptor updates, command submission.
- **Risks:** Synchronization/layout/barrier correctness is critical; context-reuse checks are strict but complex, and missing usage bits can break downstream behavior.
- **Study notes:** Most Vulkan source/processing filters call these helpers instead of hand-rolling command-buffer logic.

## `sources/multimedia/ffmpeg/libavfilter/vulkan_filter.h`
- **Purpose:** Public internal header declaring Vulkan filter helper API.
- **Important symbols/config:** Declarations for init/config and process helper functions (`simple`, `2pass`, `Nin`).
- **Dependencies:** `avfilter.h`, `libavutil/vulkan.h`.
- **Integration role:** Interface contract between Vulkan filter implementations and shared runtime utilities.
- **Risks:** API changes require coordinated updates across all Vulkan filters.
- **Study notes:** Use this header first when tracing Vulkan filter call flow.

## `sources/multimedia/ffmpeg/libavfilter/vulkan_glslang.c`
- **Purpose:** Compile-unit bridge to GLSLang-related Vulkan shader support in `libavutil`.
- **Important symbols/config:** `#include "libavutil/vulkan_glslang.c"`.
- **Dependencies:** `libavutil` GLSLang Vulkan support.
- **Integration role:** Exposes shader compilation backend to filter-side builds.
- **Risks:** Same include-based C-unit caveats as other wrappers.
- **Study notes:** No independent logic.

## `sources/multimedia/ffmpeg/libavfilter/vulkan_shaderc.c`
- **Purpose:** Compile-unit bridge to Shaderc-related Vulkan shader support in `libavutil`.
- **Important symbols/config:** `#include "libavutil/vulkan_shaderc.c"`.
- **Dependencies:** `libavutil` Shaderc Vulkan support.
- **Integration role:** Alternative shader compilation backend integration for Vulkan paths.
- **Risks:** Build-time backend availability and symbol linkage consistency.
- **Study notes:** No independent logic.

## `sources/multimedia/ffmpeg/libavfilter/w3fdif.h`
- **Purpose:** DSP interface definition for W3FDIF deinterlacing operations.
- **Important symbols/config:** `W3FDIFDSPContext` function pointers (`filter_simple_low/high`, `filter_complex_low/high`, `filter_scale`), arch init hook `ff_w3fdif_init_x86`.
- **Dependencies:** Architecture-specific implementations (not in this header), integer pixel/workline buffers.
- **Integration role:** ABI boundary enabling optimized per-arch deinterlace kernels to plug into filter logic.
- **Risks:** Function pointer contracts are strict; wrong depth/linesize assumptions can corrupt output.
- **Study notes:** This is interface-only; inspect corresponding `.c`/x86 files for algorithm details.

