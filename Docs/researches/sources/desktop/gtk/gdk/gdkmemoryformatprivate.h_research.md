# Research: sources/desktop/gtk/gdk/gdkmemoryformatprivate.h

Source group: `group-010458-f696a3ebf761`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gdk/gdkmemoryformat.c`

**Purpose**
- Central registry and execution engine for GDK pixel/memory formats.
- Defines per-format metadata (`memory_formats[]`) and conversion/mipmap behavior across CPU memory, GL, Vulkan, DXGI, dmabuf, Cairo, and optionally GStreamer.

**Important symbols/configuration**
- `GdkMemoryFormatDescription`: canonical descriptor (planes, block geometry, alpha mode, fallback chain, shader mappings, backend format mappings, conversion callbacks, mipmap callbacks).
- Macro-generated conversion kernels: `TYPED_FUNCS`, `TYPED_GRAY_FUNCS`, `TYPED_PACKED_FUNCS`, `NV12_FUNCS`, `YUV3_FUNCS`, `YUYV_FUNCS`.
- Mipmap kernels via `MIPMAP_FUNC` and format-specific overrides for packed/planar YUV.
- Fast-path conversion dispatch: `get_fast_conversion_func()` for common byte formats and premultiply/swizzle/add-alpha cases.
- Parallel execution paths: `gdk_memory_convert()`, `gdk_memory_convert_color_state()`, `gdk_memory_mipmap()` use `gdk_parallel_task_run()`.
- Compile-time switches: `GDK_RENDERING_VULKAN`, `HAVE_GSTREAMER`, endianness (`G_BYTE_ORDER`), Win32/DXGI fields.

**Dependencies**
- `gdkmemorylayoutprivate.h` (offset/stride math), `gdkcolorstateprivate.h` + `gtkcolorutilsprivate.h` (color-state transforms), `gdkparalleltaskprivate.h` (threading), `gdkdmabuffourccprivate.h`, `gdkprofilerprivate.h`, `fp16private.h`.

**Integration role**
- Acts as authoritative format capability DB + conversion backend used by texture upload/import, renderer selection, cross-backend interop, and fallback selection when exact formats are unavailable.

**Risks**
- Very large static table is high-maintenance; mismatch across GL/Vulkan/DXGI/dmabuf/GStreamer mappings is easy to introduce.
- Conversion correctness depends on nuanced alpha semantics (straight vs premultiplied vs opaque) and swizzle conventions.
- `gdk_memory_convert()` asserts on overlapping buffers (no in-place except color-state-only path).
- Potential code smell to verify: in `TYPED_PACKED_FUNCS` `*_from_float`, blue uses `G_BITS` in one scale expression before clamping to `B_BITS`; likely intentional only if bits match, otherwise suspicious.
- Heavily parallelized paths rely on chunk/block-height logic; edge block sizes and subsampled formats are regression-prone.

**Study notes**
- Read `memory_formats[]` as the source of truth first; then inspect callers of:
  - `gdk_memory_format_get_*` capability queries,
  - `gdk_memory_convert*`,
  - `gdk_memory_mipmap`.
- Validate format round-trips by category: RGBA8, 10-bit packed, FP16/FP32, NV12-family, 3-plane YUV, packed 4:2:2.
- Track premultiply/unpremultiply transitions around color-state conversion.

---

## `sources/desktop/gtk/gdk/gdkmemoryformatprivate.h`

**Purpose**
- Private API contract for memory-format metadata, capability lookup, conversion, and mipmap generation.

**Important symbols/configuration**
- Enums:
  - `GdkMemoryAlpha` (`PREMULTIPLIED`, `STRAIGHT`, `OPAQUE`)
  - `GdkMemoryDepth` (`NONE`, `U8`, `FLOAT16`, `FLOAT32`)
  - `GdkShaderOp` (single-plane, multi-plane, 10/12-bit LSB YUV shader modes)
- `gdk_shader_op_get_n_shaders()` maps shader op to plane shader count.
- Declares backend mapping APIs (GL/Vulkan/dmabuf/DXGI/Cairo/GStreamer).
- Declares conversion/mipmap entry points:
  - `gdk_memory_convert`
  - `gdk_memory_convert_color_state`
  - `gdk_memory_mipmap`

**Dependencies**
- Pulls in enums/types/layout/swizzle/DXGI headers plus optional Vulkan/GStreamer headers and epoxy GL.

**Integration role**
- Shared private interface between format/layout internals and renderer/import paths; this header defines what format services the rest of GDK can rely on.

**Risks**
- Private header breadth means ABI/API drift between declaration and `gdkmemoryformat.c` can silently break many subsystems.
- Conditional declarations (`#ifdef`) must stay aligned with build flags and implementation blocks.

**Study notes**
- Use this as a function index when navigating `gdkmemoryformat.c`.
- Cross-check each declared backend query function against call sites in GL, Vulkan, Wayland/dmabuf, and Win32 renderer code.

---

## `sources/desktop/gtk/gdk/gdkmemorylayout.c`

**Purpose**
- Implements layout math for image memory: plane offsets, strides, total size, sublayout derivation, validity/alignment checks, overlap heuristics, and same-format copy.

**Important symbols/configuration**
- Initialization:
  - `gdk_memory_layout_init()` (asserting wrapper)
  - `gdk_memory_layout_try_init()` (checked arithmetic with overflow guards)
- Subviews: `gdk_memory_layout_init_sublayout()` adjusts offsets/size window without reallocating.
- Validation: `gdk_memory_layout_is_valid()` ensures format bounds, block alignment, non-overlap of plane regions, stride sufficiency, and total size capacity.
- Addressing: `gdk_memory_layout_offset()` computes byte offsets per plane/block coordinate.
- Copy path: `gdk_memory_copy()` performs plane-wise memcpy with fast contiguous case and row-wise fallback.
- Overlap heuristic: `gdk_memory_layout_has_overlap()` is explicitly “good enough for assertions,” not a strict proof.

**Dependencies**
- Uses `gdkmemoryformatprivate.h` extensively for per-format plane geometry and alignment constraints.

**Integration role**
- Foundational utility used by conversion/copy/mipmap code and any subsystem that allocates or slices texture/image backing storage.

**Risks**
- `has_overlap` is intentionally approximate; unsuitable as a security/robustness boundary.
- Sublayout keeps original `size`; callers must understand that it is a view, not compacted storage.
- Block-boundary requirements are strict; misaligned dimensions fail initialization/validation.

**Study notes**
- For debugging corruption, verify `format -> block geometry -> stride/offset -> copy/convert` in this order.
- Add/inspect tests for multi-plane/subsampled formats where plane strides and offsets differ significantly.

