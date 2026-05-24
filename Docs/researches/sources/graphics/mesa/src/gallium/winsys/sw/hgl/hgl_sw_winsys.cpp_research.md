# Research: sources/graphics/mesa/src/gallium/winsys/sw/hgl/hgl_sw_winsys.cpp

Source group: `group-021369-1951662d88b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/winsys/sw/hgl/.editorconfig`
- **Purpose**: Enforces tab indentation for C/C headers in this Haiku Gallium winsys subtree.
- **Important config**: `[{*.{c,h}}] indent_style = tab`.
- **Dependencies**: EditorConfig-aware tooling/editors only; no runtime/build impact.
- **Integration role**: Keeps style consistent with legacy Mesa/Gallium C formatting norms in nearby code.
- **Risks**: `hgl_sw_winsys.cpp` is C++, not matched by this rule; C++ indentation can drift unless governed elsewhere.
- **Study notes**: Small but useful signal that C-facing headers are expected to follow tab-based style.

### `sources/graphics/mesa/src/gallium/winsys/sw/hgl/hgl_sw_winsys.cpp`
- **Purpose**: Implements a Haiku-specific Gallium `sw_winsys` backend that allocates/maps software display targets and presents them via a `BitmapHook`.
- **Important symbols/configuration**:
  - `struct haiku_displaytarget`: wraps Gallium displaytarget state (`pipe_format`, dimensions, stride/size) plus Haiku objects (`BBitmap*`, `color_space`, raw `data`).
  - `hgl_create_sw_winsys()`: factory wiring all winsys function pointers.
  - `hgl_winsys_displaytarget_create()/destroy()/map()/unmap()/display()`: core lifecycle and presentation hooks.
  - `hgl_winsys_convert_cs()`: minimal `pipe_format -> color_space` mapping.
  - Debug macros gated by `MESA_DEBUG`.
- **Dependencies**:
  - Mesa/Gallium utility and frontend headers: `util_format_get_stride`, `util_format_get_nblocksy`, `align`, `align_malloc`, `sw_winsys` ABI.
  - Haiku APIs: `<Bitmap.h>`, `<OS.h>`, `BBitmap`, `BRect`.
  - Cross-file dependency on `BitmapHook` from `hgl_sw_winsys.h`.
- **Integration role**:
  - Acts as OS glue between Gallium software rendering and Haiku window/display plumbing.
  - For `PIPE_BIND_DISPLAY_TARGET`, allocates a Haiku `BBitmap`; otherwise uses aligned CPU memory.
  - Presentation path is callback-style: `displaytarget_display()` calls `BitmapHook::SetBitmap(...)`.
- **Risks / limitations**:
  - `is_displaytarget_format_supported()` is a stub returning `true`; may advertise unsupported formats.
  - `displaytarget_from_handle()` and `displaytarget_get_handle()` are unimplemented (`NULL`/`false`), so external-handle interop is missing.
  - Color-space mapping is coarse; `PIPE_FORMAT_B5G6R5_UNORM -> B_CMAP8` looks suspicious and may be semantically incorrect.
  - No explicit allocation failure handling for `new BBitmap` or `align_malloc` beyond implicit assumptions.
  - `displaytarget_display()` assumes `contextPrivate` non-null and bitmap-backed target; non-display-target cases could pass null bitmap into hook.
- **Study notes**:
  - This file is a classic Gallium winsys vtable implementation; understanding `sw_winsys` contract is key.
  - Trace/debug hooks are lightweight and compile-time gated.
  - Memory ownership is clear: winsys owns `haiku_displaytarget`, including `data`/`bitmap`, freed in destroy.

### `sources/graphics/mesa/src/gallium/winsys/sw/hgl/hgl_sw_winsys.h`
- **Purpose**: Public interface for creating the Haiku software winsys and defining the Haiku-side display callback contract.
- **Important symbols/configuration**:
  - Include guard: `_HGL_SOFTWAREWINSYS_H`.
  - `class BitmapHook` (C++ only): abstract interface with `GetSize()` and `SetBitmap()`.
  - `extern "C" struct sw_winsys* hgl_create_sw_winsys(void);` for C linkage interoperability.
- **Dependencies**:
  - Forward declarations of `BBitmap`, `BRect` under C++.
  - `sw_winsys` type expected from Gallium headers in consumers.
- **Integration role**:
  - Bridge boundary between C Gallium interfaces and C++ Haiku UI glue.
  - `BitmapHook` is the callback type consumed in `.cpp` during display.
- **Risks**:
  - `BRect` is forward-declared but unused in this header; minor clutter.
  - No nullability/ownership documentation for `SetBitmap` contract, so caller/callee expectations must be inferred.
- **Study notes**:
  - Mixed C/C++ boundary is intentional; this header is the handshake point for Haiku frontend code and Gallium backend creation.

### `sources/graphics/mesa/src/gallium/winsys/sw/hgl/meson.build`
- **Purpose**: Defines Meson target for Haiku software winsys static library.
- **Important symbols/configuration**:
  - `libswhgl = static_library('swhgl', files('hgl_sw_winsys.cpp'), ...)`.
  - `gnu_symbol_visibility : 'hidden'`.
  - Include dirs include Gallium core plus `../../../frontends/hgl`.
  - `dependencies: idep_mesautil`.
  - `build_by_default : false`.
- **Dependencies**:
  - Mesa internal include directory variables (`inc_gallium`, `inc_include`, etc.).
  - Mesautil internal dependency target.
- **Integration role**:
  - Builds winsys code as optional/static component, likely linked by Haiku frontend path rather than default global build.
- **Risks**:
  - `build_by_default : false` means this code may receive less CI coverage and drift unnoticed.
  - Static-only target can hide link/runtime integration issues until explicitly enabled by platform builds.
- **Study notes**:
  - Build metadata confirms this is platform-specialized, non-default plumbing rather than a universally built Gallium path.

