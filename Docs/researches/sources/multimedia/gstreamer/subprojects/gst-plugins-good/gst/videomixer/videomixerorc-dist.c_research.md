# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videomixer/videomixerorc-dist.c

Source group: `group-025029-8341a2aaddf9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [README](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videomixer/README)
- Purpose: High-level behavior of `videomixer` (blend multiple streams into one output, default checkerboard background, per-pad `xpos/ypos/alpha`, ordering via `zorder`).
- Important config: Output timing is duration-driven; mixed inputs may differ in resolution/framerate.
- Integration role: Functional spec for the C implementation in `videomixer2.c` + pixel ops in `blend.c`.
- Risks: README is stale (`generice`, `ayuv` typos; TODO says zorder not implemented, but code now sorts pads by `zorder`).
- Study notes: Treat TODO list as historical intent, not authoritative current behavior.

## [blend.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videomixer/blend.c)
- Purpose: Core pixel compositing/fill engine for many raw formats (ARGB/BGRA/AYUV, planar YUV, NV12/NV21, RGB variants, packed 4:2:2).
- Important symbols: `BlendFunction`, `FillCheckerFunction`, `FillColorFunction` globals initialized in `gst_video_mixer_init_blend`; macro families (`BLEND_A32`, `PLANAR_YUV_BLEND`, `NV_YUV_BLEND`, `RGB_BLEND`, `PACKED_422_BLEND`) generate per-format implementations.
- Dependencies: `gst/video/video.h` frame access APIs + ORC kernels from `videomixerorc.h` (`video_mixer_orc_*`) for hot loops.
- Integration role: `videomixer2.c` selects these function pointers after caps negotiation; transparent background path uses `overlay_*` (alpha-preserving) instead of plain `blend_*`.
- Risks: Heavy macro metaprogramming is hard to audit; clipping/rounding paths differ by format; endianness remapping for A32 formats can hide platform-specific bugs.
- Study notes: Verify negative `xpos/ypos`, odd widths on subsampled formats, and alpha edge values (`0`, `1.0`) first.

## [blend.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videomixer/blend.h)
- Purpose: Public internal interface for mixer blending/fill function pointers.
- Important symbols: typedefs for blend/fill callbacks; extern function-pointer declarations; alias macros mapping equivalent formats (`ayuv->argb`, `yv12->i420`, `xrgb/xbgr/bgrx->rgbx`, etc.).
- Dependencies: GStreamer core/video types.
- Integration role: Shared contract between blend implementation and mixer runtime (`videomixer2.c`).
- Risks: Some alias macros include trailing semicolons, which is unusual and can be error-prone in certain macro-expression contexts.
- Study notes: Format aliasing here defines semantic equivalence assumptions used throughout negotiation/dispatch.

## [meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videomixer/meson.build)
- Purpose: Build wiring for `gstvideomixer` plugin library.
- Important config: `vmixer_sources` (`blend.c`, `videomixer2.c`); ORC generation path (`videomixerorc.orc` -> generated `.c/.h`) when `have_orcc`, else fallback to `*-dist.c/h`.
- Dependencies: `orc_dep`, `gstvideo_dep`, `gstbase_dep`, `libm`.
- Integration role: Ensures SIMD/JIT ORC path when available, deterministic fallback otherwise.
- Risks: Behavior/perf may diverge between generated ORC and distributed fallback code.
- Study notes: For reproducibility/debugging, confirm whether build used `have_orcc` path.

## [videomixer2.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videomixer/videomixer2.c)
- Purpose: Main deprecated `videomixer` element implementation (pad management, negotiation, scheduling, QoS, blending, event/query handling).
- Important symbols/config:
  - Pad properties: `zorder`, `xpos`, `ypos`, `alpha`.
  - Element property: `background` (`checker/black/white/transparent`).
  - Caps formats via `FORMATS`; source/sink pad templates.
  - Core routines: `gst_videomixer2_update_converters`, `gst_videomixer2_update_src_caps`, `gst_videomixer2_fill_queues`, `gst_videomixer2_blend_buffers`, `gst_videomixer2_collected`.
- Dependencies: `GstCollectPads` scheduling, `GstVideoConverter` colorspace conversion, blend callbacks from `blend.c`, GStreamer event/query/segment/QoS APIs.
- Integration role: Orchestrates per-pad collected buffers into timed output frames, choosing blend/fill functions based on negotiated output format.
- Risks:
  - Complex lock choreography (`lock` + `setcaps_lock` + collectpads stream lock) increases deadlock/regression risk.
  - Negotiation path appears to read `"fraction"` instead of `"framerate"` when fixating fps (likely bug-prone).
  - Deprecated element; future maintenance focus is likely `compositor`.
- Study notes: Trace lifecycle transitions + `collectpads` callbacks first; then test EOS/segment seek/QoS drop paths under mixed framerates.

## [videomixer2.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videomixer/videomixer2.h)
- Purpose: Element struct/type declarations and background enum API.
- Important symbols: `GstVideoMixer2` fields for pad list, caps, segment timing (`ts_offset`, `nframes`), QoS counters, blend/fill function pointers, pending tags.
- Dependencies: GStreamer core/video/base (`gstcollectpads`) and `blend.h`.
- Integration role: State container shared across object lifecycle, negotiation, and mixing runtime.
- Risks: Many mutable fields touched across threads/locks; correctness depends on strict lock discipline.
- Study notes: This header is the best map of runtime state ownership.

## [videomixer2pad.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videomixer/videomixer2pad.h)
- Purpose: Per-sink-pad subclass/type and per-pad mixing state.
- Important symbols: `GstVideoMixer2Pad` fields (`info`, `xpos/ypos/zorder/alpha`, `mixcol`, `conversion_info`, `convert`, `need_conversion_update`).
- Dependencies: GStreamer pad/video/base collectpads.
- Integration role: Bridges pad-level properties + converter state into mixer collection and blend phases.
- Risks: `GST_VIDEO_MIXER2_PAD_CLASS` macro uses `GST_TYPE_VIDEO_MIXER_PAD` (missing `2`), which looks inconsistent and potentially a latent type-macro bug.
- Study notes: Check how/if the class-cast macro is used in compilation units to assess real impact.

## [videomixerorc-dist.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videomixer/videomixerorc-dist.c)
- Purpose: Autogenerated ORC C implementation backup/runtime wrappers for mixer kernels.
- Important symbols: exported kernels `video_mixer_orc_splat_u32`, `*_memcpy_u32`, `*_blend_u8`, `*_blend_argb/bgra`, `*_overlay_argb/bgra`; `#ifdef DISABLE_ORC` pure-C fallback vs Orc JIT executor path.
- Dependencies: GLib types, optional `orc/orc.h`.
- Integration role: Performance-critical inner loops called by `blend.c`; used directly when ORC compiler unavailable (via meson fallback copy).
- Risks: Large generated file is difficult to review manually; accidental edits are brittle and can be overwritten.
- Study notes: Treat as generated artifact; debug algorithm from `.orc` source, not this file, unless diagnosing generator/runtime mismatch.

## [videomixerorc-dist.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videomixer/videomixerorc-dist.h)
- Purpose: Autogenerated declarations/type shims for ORC kernel functions.
- Important symbols: Prototypes for all `video_mixer_orc_*` routines and ORC integer/union typedef compatibility layer.
- Dependencies: GLib; C/C++ compatibility guards.
- Integration role: Included by blend implementation (directly or via generated header alias) to call SIMD/fallback kernels.
- Risks: As generated header, manual drift from `.orc` source is a maintenance hazard.
- Study notes: Validate signature parity with `blend.c` call sites when changing ORC programs.

## [videomixerorc.orc](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/videomixer/videomixerorc.orc)
- Purpose: Canonical ORC DSL source defining vectorized mixer kernels.
- Important symbols:
  - Basic ops: `video_mixer_orc_splat_u32`, `video_mixer_orc_memcpy_u32`, `video_mixer_orc_blend_u8`.
  - Alpha-aware blend/overlay kernels for ARGB/BGRA.
  - Overlay kernels implement associative “A over B” with alpha normalization (`divluw` by final alpha).
- Dependencies: ORC toolchain (`orcc`) to generate `videomixerorc.c/h`.
- Integration role: Single source of truth for high-performance pixel math used by `blend.c`.
- Risks: DSL changes can silently affect precision/rounding and alpha semantics across many formats.
- Study notes: For correctness, compare ORC math against scalar expectations on edge alpha cases and premultiplied/non-premultiplied assumptions.

