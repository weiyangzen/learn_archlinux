# Research: sources/multimedia/ffmpeg/libavfilter/vf_unsharp_opencl.c

Source group: `group-023527-56c180cb403b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/vf_unsharp.c`
- **Purpose:** CPU unsharp/blur video filter for planar YUV/YUVA formats, using a finite-state-machine approximation of Gaussian blur and then mixing original-vs-blurred by `amount`.
- **Important symbols/config:** `UnsharpContext`, `UnsharpFilterParam`, `DEF_UNSHARP_SLICE_FUNC` (`8/16`-bit paths), `set_filter_param()`, `apply_unsharp()`. User options expose per-plane matrix sizes (`*_msize_x/y`) and strengths (`*_amount`).
- **Dependencies:** FFmpeg filter core (`avfilter.h`, `filters.h`, `video.h`), pixel-format metadata (`pixdesc`), memory/image helpers, slice threading via `ff_filter_execute`.
- **Integration role:** Software fallback/general implementation of `unsharp` in the filter graph; supports timeline + slice threads and many YUV/YUVA bit depths.
- **Risks:**  
  - Alpha path appears incomplete: `alpha` params are parsed, but `config_input()` only allocates luma/chroma buffers; `uninit()` only frees luma/chroma. Nonzero `alpha_amount` on alpha formats is high-risk.  
  - Thread count can become `0` for small heights (`h / (4*steps_y)`), depending on caller assumptions.  
  - Very parameter-sensitive integer scaling (`scalebits` cap) can reject large kernels.
- **Study notes:** Compare behavior vs `vf_unsharp_opencl.c` for feature parity; validate alpha-plane handling and tiny-frame threading edge cases.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_unsharp_opencl.c`
- **Purpose:** OpenCL-accelerated unsharp mask filter operating on `AV_PIX_FMT_OPENCL` hardware frames.
- **Important symbols/config:** `UnsharpOpenCLContext`, `unsharp_opencl_init()`, `unsharp_opencl_make_filter_params()`, `unsharp_opencl_filter_frame()`. Chooses `"unsharp_local"` vs `"unsharp_global"` kernel based on mask sizes.
- **Dependencies:** OpenCL runtime (`cl_*` APIs), FFmpeg OpenCL helper layer (`opencl.h`, `opencl_source.h`, `ff_opencl_filter_*`), hardware-frame pipeline.
- **Integration role:** GPU path parallel to CPU `unsharp`; same conceptual controls (`luma/chroma size + amount`), but no alpha controls.
- **Risks:**  
  - Fail path always calls `clFinish(ctx->command_queue)`; if queue creation/init failed early, this depends on null-safety assumptions.  
  - Resource lifetime is manual (multiple `cl_mem` objects per plane); error paths need careful audit for partial init.  
  - Works only with hardware OpenCL frames; no software-frame fallback inside this filter.
- **Study notes:** Check kernel source (`ff_source_unsharp_cl`) to confirm argument layout/local-memory expectations and whether `plane[].threshold` is intentionally unused.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_untile.c`
- **Purpose:** Splits one tiled frame into a sequence of subframes (`layout=WxH`), effectively inverse of tile composition.
- **Important symbols/config:** `UntileContext` (`w,h,current,nb_frames,dpts`), `config_output()` (dimension/rate/timebase math), `activate()` (emits one tile per activation).
- **Dependencies:** Generic video filter scheduling (`activate`-style pull model), pixel-format descriptors for chroma alignment and plane stepping.
- **Integration role:** Temporal-expansion utility filter in software pipeline; converts spatial grid into higher frame-rate stream.
- **Risks:**  
  - Strong constraints: input dimensions must be multiples of layout adjusted for chroma subsampling.  
  - PTS/rate derivation uses rational math and rescaling; downstream sync should be validated for unusual timebases.  
  - Uses frame clones with pointer offsets (zero-copy style), so downstream assumptions about writable/full-frame data can matter.
- **Study notes:** Good candidate for tracing FFmpeg `activate()` flow and status propagation macros (`FF_FILTER_FORWARD_*`).

---

### `sources/multimedia/ffmpeg/libavfilter/vf_uspp.c`
- **Purpose:** Ultra Slow/Simple Postprocessing filter: repeated jittered encode/decode passes, accumulation, then dithered reconstruction to smooth/block-reduce artifacts.
- **Important symbols/config:** `USPPContext`, massive `offset[511][2]` sampling table, `filter_1phase()`, `filter()`, `store_slice_c()`. Options: `quality` (`log2_count`), fixed `qp`, `use_bframe_qp`, `codec` (default `"snow"`).
- **Dependencies:** Heavy `libavcodec` usage (creates many encoder/decoder contexts), qp extraction (`qp_table.h`), slice execution across phases.
- **Integration role:** Legacy, compute-expensive postprocess filter that relies on codec round-trips rather than direct spatial kernels.
- **Risks:**  
  - Very high CPU/memory footprint (`count = 1<<quality`, up to 256 phases; many codec contexts).  
  - Shared `outbuf` assigned to all phase packets while phases are executed via `ff_filter_execute`; concurrency safety is non-obvious and risky.  
  - QP averaging uses `qpcount = (height>>4)*(height>>4)` while summing over width×height macroblocks, which looks error-prone for non-square frames.
- **Study notes:** Treat as legacy/fragile path; if behavior seems odd, inspect threading assumptions and codec API expectations first.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_v360.c`
- **Purpose:** Main CPU 360° projection conversion engine: maps output pixels to sphere vectors, applies rotation/mirror/offset transforms, remaps back to input projection with selectable interpolation.
- **Important symbols/config:**  
  - Huge AVOption surface: projections (`in/out`), interpolation (`nearest`..`mitchell`), stereo modes, cubemap face order/rotation, FOVs, flips, transpose, runtime rotation controls.  
  - Core flow: `config_output()` selects transforms + allocates remap tables; `v360_slice()` precomputes per-pixel `u/v/kernel` (+ optional alpha mask); `filter_frame()` applies precomputed remap by slice threads.  
  - Math utilities: projection pair functions (`*_to_xyz` / `xyz_to_*`), kernel generators (`nearest/bilinear/lagrange/bicubic/...`), quaternion rotation.
- **Dependencies:** `v360.h` enums/context, FFmpeg slice threading, pixel-format/chroma metadata, optional x86 optimized remap-line init (`ff_v360_init_x86`).
- **Integration role:** Feature-complete software reference implementation for 360 conversions; also a baseline for GPU variants.
- **Risks:**  
  - Extremely large state/config matrix; many edge conditions (padding, cubemap boundaries, visibility masks, transpose/stereo interactions).  
  - Heavy memory/time at (re)configuration due remap precompute for all output pixels.  
  - Numerical edge cases (division by near-zero / non-finite intermediates) are guarded in many paths, but projection-specific corner cases remain complexity hotspots.
- **Study notes:** Best read in layers: (1) options + `config_output`, (2) projection pair functions for target formats, (3) remap precompute vs remap apply threading.

---

### `sources/multimedia/ffmpeg/libavfilter/vf_v360_vulkan.c`
- **Purpose:** Vulkan compute implementation of a **subset** of `v360` projections for hardware frames (`AV_PIX_FMT_VULKAN`).
- **Important symbols/config:** `V360VulkanContext`, `init_filter()`, push constants (`PushData`: rotation matrix, per-plane input sizes, flat ranges), `v360_vulkan_filter_frame()`.
- **Dependencies:** FFmpeg Vulkan framework (`vulkan_filter.h`, `FFVulkanContext`, shader/exec helpers), compiled SPIR-V blob (`ff_v360_comp_spv_data`).
- **Integration role:** GPU fast path for selected projections (`equirect`, `flat`, `dfisheye`, `stereographic`, `fisheye`) with runtime-adjustable yaw/pitch/roll/FOV via per-frame push constants.
- **Risks:**  
  - Projection/feature coverage is narrower than CPU `vf_v360.c`.  
  - Requires compute queue and Vulkan hwframe pipeline; no internal software fallback.  
  - Rotation-order parsing fallback is warning-based; malformed `rorder` silently defaults.
- **Study notes:** Compare option parity and math range helpers (`calculate_iflat_range` / `calculate_flat_range`) against CPU v360 when debugging visual mismatches.

