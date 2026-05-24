# Research: sources/graphics/mesa/include/CL/cl_function_types.h

Source group: `group-020637-64a666cd439b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/include/CL/cl_ext.h`
- **Purpose:** Master OpenCL extension header (generated from Khronos XML registry) defining extension macros, enums, types, function-pointer typedefs, and optional prototypes.
- **Important symbols/configuration:**
  - Prototype gating chain: `CL_NO_PROTOTYPES` → `CL_NO_EXTENSION_PROTOTYPES` → `CL_NO_ICD_DISPATCH_EXTENSION_PROTOTYPES` / `CL_NO_NON_ICD_DISPATCH_EXTENSION_PROTOTYPES`.
  - Beta extension gating: `#if defined(CL_ENABLE_BETA_EXTENSIONS)` for unstable APIs (for example command buffers, unified SVM beta pieces, external semaphore win32/dx fence).
  - Extension identity/version pattern: `cl_<vendor/ext>` macro + `*_EXTENSION_NAME` + `*_EXTENSION_VERSION`.
  - Large families covered: command buffers, ICD, IL/SPIR-V, semaphores/external memory, vendor feature blocks (Intel/ARM/QCOM/IMG/AMD/NV/APPLE/PoCL), newer OpenCL 3.x additions.
- **Dependencies:** Includes `<CL/cl.h>` and relies on core types/macros (`CL_API_ENTRY`, `CL_API_CALL`, `CL_API_SUFFIX__VERSION_*`, `cl_properties`, version macros).
- **Integration role:** Canonical extension surface for host applications, ICD loaders, and vendors; used both for direct linking (prototypes enabled) and runtime symbol loading (`*_fn` typedefs).
- **Risks:**
  - API availability mismatch across platforms/vendors; macros exist even when runtime support is absent.
  - Beta APIs may change; compile-time opt-in can create portability/version drift.
  - Wrong prototype-gating defines can produce duplicate/missing declarations.
  - Very large enum space increases collision/confusion risk in downstream wrappers.
- **Study notes:** Treat this as a registry map, not a guarantee of implementation. First inspect compile-time guards and required core version suffixes, then verify runtime support via extension strings and function address queries.

### `sources/graphics/mesa/include/CL/cl_ext_intel.h`
- **Purpose:** Compatibility shim for legacy include path.
- **Important symbols/configuration:** `#include <CL/cl_ext.h>` plus `#pragma message` warning that Intel extensions moved.
- **Dependencies:** Depends entirely on `cl_ext.h`.
- **Integration role:** Prevents breakage for old code including `cl_ext_intel.h`.
- **Risks:** `#pragma message` may add build noise; teams may miss migration and keep stale include patterns.
- **Study notes:** Prefer including `cl_ext.h` directly in new code.

### `sources/graphics/mesa/include/CL/cl_function_types.h`
- **Purpose:** Central typedef catalog of OpenCL core API function signatures (`*_t`) and pointer aliases (`*_fn`) across versions 1.0–3.1.
- **Important symbols/configuration:**
  - Version-gated blocks: `#ifdef CL_VERSION_1_1`, `1_2`, `2_0`, `2_1`, `2_2`, `3_0`, `3_1`.
  - Deprecation annotations in pointer aliases (for example `CL_API_SUFFIX__VERSION_1_2_DEPRECATED`).
- **Dependencies:** Includes `<CL/cl.h>` for all core types and suffix macros.
- **Integration role:** Shared type source for dispatch tables, loaders, trampolines, and dynamic symbol resolution code.
- **Risks:** Build configuration with older `CL_VERSION_*` macros can silently omit typedefs expected by downstream code.
- **Study notes:** Useful as the authoritative ABI signature list when implementing wrappers or validating dispatch table layout.

### `sources/graphics/mesa/include/CL/cl_gl.h`
- **Purpose:** OpenCL/OpenGL interop header (generated) for shared objects, synchronization, and GL-related extensions.
- **Important symbols/configuration:**
  - Same prototype-gating chain as other generated headers.
  - Core interop extension blocks: `cl_khr_gl_sharing`, `cl_khr_gl_event`, plus GL depth/MSAA sharing additions.
  - Key handles/types: `cl_GLuint`, `cl_GLenum`, `cl_GLsync`.
  - Key APIs: create CL memory from GL objects, query GL object info, acquire/release interop objects, create CL event from GL sync.
- **Dependencies:** Includes `<CL/cl.h>`; relies on OpenCL version macros for optional APIs (`clCreateFromGLTexture` in CL 1.2+).
- **Integration role:** Bridge for compute/graphics pipelines sharing buffers/textures without host copies.
- **Risks:** Context/display property mismatches (`CL_GL_CONTEXT_KHR`, EGL/GLX/WGL/CGL properties) and sync misuse can cause hard-to-debug runtime failures.
- **Study notes:** Interop correctness is mostly about ownership/synchronization ordering (`Acquire`/`Release`) and compatible context binding.

### `sources/graphics/mesa/include/CL/cl_gl_ext.h`
- **Purpose:** Legacy compatibility shim for GL extension header split.
- **Important symbols/configuration:** Includes `cl_gl.h` and emits `#pragma message` telling users to include `cl_gl.h` directly.
- **Dependencies:** `cl_gl.h`.
- **Integration role:** Backward compatibility for older codebases.
- **Risks:** Build-message noise; stale include hygiene.
- **Study notes:** Replace with direct `cl_gl.h` include.

### `sources/graphics/mesa/include/CL/cl_half.h`
- **Purpose:** Header-only host utility for converting between `cl_half` and `cl_float`/`cl_double`.
- **Important symbols/configuration:**
  - Rounding enum: `cl_half_rounding_mode` (`RTE`, `RTZ`, `RTP`, `RTN`).
  - Inline helpers: `cl_half_handle_overflow`, `cl_half_handle_underflow`.
  - Conversion APIs: `cl_half_from_float`, `cl_half_from_double`, `cl_half_to_float`.
  - Uses OpenCL numeric macros from `cl_platform.h` (mantissa/exponent constants).
- **Dependencies:** `<CL/cl_platform.h>`, `<stdint.h>`.
- **Integration role:** Deterministic host-side half conversion utility, avoiding ad-hoc per-project implementations.
- **Risks:**
  - Bit-level behavior depends on assumptions about IEEE-like layouts and host compiler handling of unions/type-punning.
  - Edge-case rounding/denormal handling is subtle; regressions likely if modified without exhaustive tests.
- **Study notes:** Focus review/testing on NaN payload handling, signed zero, denormals, and overflow mode behavior by sign and rounding mode.

### `sources/graphics/mesa/include/CL/cl_icd.h`
- **Purpose:** Defines `cl_icd_dispatch`, the vendor dispatch table ABI used by OpenCL ICD loader/layers.
- **Important symbols/configuration:**
  - Includes core signature typedefs from `cl_function_types.h`.
  - Dispatch entries cover OpenCL 1.0–3.1 plus selected extension interop APIs.
  - Conditional platform/version fields (`_WIN32`, `CL_VERSION_*`) with `void*` placeholders when unavailable.
  - ICD 2.0 tagging via anonymous-union slots (`clGetPlatformIDs_icd2_tag`, `clUnloadCompiler_icd2_tag`) when supported.
- **Dependencies:** `cl.h`, `cl_function_types.h`, `cl_egl.h`, `cl_ext.h`, `cl_gl.h`, `cl_platform.h`, and Windows interop headers on `_WIN32`.
- **Integration role:** Contract between loader, drivers, and layers for function dispatch.
- **Risks:**
  - ABI/layout sensitivity: wrong compile flags, packing, or version macros can corrupt table interpretation.
  - Conditional entries require strict agreement between producer/consumer on table size and ordering.
- **Study notes:** This file is ABI-critical; treat struct order and conditional compilation as fixed protocol, not normal refactor territory.

### `sources/graphics/mesa/include/CL/cl_layer.h`
- **Purpose:** Defines the OpenCL loader layers extension API for layer discovery/init/deinit.
- **Important symbols/configuration:**
  - Extension: `cl_loader_layers`.
  - Types: `cl_layer_info`, `cl_layer_api_version`, `cl_layer_properties`.
  - APIs: `clGetLayerInfo`, `clInitLayer`, `clInitLayerWithProperties`, `clDeinitLayer`.
  - Compatibility typedef aliases: `pfn_cl*` retained for older headers.
  - Same prototype-gating chain used elsewhere.
- **Dependencies:** Includes `cl_icd.h` (dispatch table types) and `cl.h`.
- **Integration role:** Standardized handshake for layer insertion over target ICD dispatch tables.
- **Risks:** Incorrect `num_entries`/dispatch negotiation can break call forwarding; property-list termination (`CL_LAYER_PROPERTIES_LIST_END`) must be respected.
- **Study notes:** Read together with `cl_icd.h`; layer correctness hinges on safe dispatch wrapping and lifecycle symmetry (`Init`/`Deinit`).

