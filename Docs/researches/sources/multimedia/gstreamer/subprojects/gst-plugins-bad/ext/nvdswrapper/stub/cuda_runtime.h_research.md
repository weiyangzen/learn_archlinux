# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/nvdswrapper/stub/cuda_runtime.h

Source group: `group-024295-b34ea494e35e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/nvdswrapper/stub/cuda_runtime.h`

### Purpose
This is a **stub compatibility header** that provides minimal CUDA runtime type definitions so `nvdswrapper` code can compile without requiring full CUDA runtime headers. It is likely used in build environments where CUDA SDK is absent or optional.

### Important Symbols / Configuration
- `cudaStream_t`: aliased to `struct CUstream_st*` (opaque stream handle pattern).
- `cudaTextureObject_t`: `unsigned long long`.
- `cudaSurfaceObject_t`: `unsigned long long`.
- `dim3`: struct with `x`, `y`, `z` as `unsigned int` fields, matching CUDA-style launch dimension shape.
- `G_BEGIN_DECLS` / `G_END_DECLS`: GLib C++ linkage guards (`extern "C"` when compiled as C++).

No macros, functions, or runtime behavior are defined here; it is type-only scaffolding.

### Dependencies
- Direct include: `<glib.h>` for GLib declaration macros.
- Implicit dependency: consumers expecting CUDA-like ABI/type names, but not necessarily CUDA headers.

### Integration Role
Within `gst-plugins-bad/ext/nvdswrapper`, this file likely supports:
- conditional builds where real CUDA headers are unavailable,
- source compatibility for code paths referencing CUDA types,
- keeping wrapper code portable across GPU-enabled and non-GPU build setups.

### Risks
- **Type drift risk**: if real CUDA typedefs/layouts evolve, this stub may become incompatible.
- **False confidence risk**: successful compilation with stubs may hide missing runtime functionality until link/runtime.
- **Width assumptions**: using `unsigned long long` assumes expected 64-bit handle size.
- **Partial API surface**: only a few types are stubbed; adding code that needs more CUDA symbols will fail unless extended.

### Study Notes
- Verify where this header is selected versus real CUDA headers (build flags/`#ifdef` path).
- Check whether any code relies on `dim3` constructors/operators from real CUDA C++ headers (not present here).
- Confirm no binary interface crosses module boundaries using these stub types in a way that requires exact CUDA ABI parity.

