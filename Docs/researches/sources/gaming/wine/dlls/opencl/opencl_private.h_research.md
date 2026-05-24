# Research: sources/gaming/wine/dlls/opencl/opencl_private.h

Source group: `group-019319-eb54ee3fb39f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/opencl/Makefile.in`
- **Purpose:** Build definition for Wine’s OpenCL bridge DLL.
- **Important symbols/config:** `MODULE=opencl.dll` (Windows-facing), `UNIXLIB=opencl.so` (Unix side), `UNIX_LIBS=$(OPENCL_LIBS)`, and four source units (`pe_*`, `unix_*`).
- **Dependencies:** Build-time `OPENCL_LIBS`; source split assumes Wine unixlib call mechanism.
- **Integration role:** Connects generated thunk code plus hand-written wrappers into one PE/Unix dual-module.
- **Risks:** If generated files and wrappers get out of sync, build/runtime ABI mismatches are likely.
- **Study notes:** This file reveals the architecture split immediately: PE thunk/wrapper + Unix thunk/wrapper.

### `sources/gaming/wine/dlls/opencl/make_opencl`
- **Purpose:** Code generator that parses Khronos `cl.xml` and emits `opencl.spec`, `pe_thunks.c`, `unix_thunks.c`, `unixlib.h`, and `opencl_types.h`.
- **Important symbols/config:**  
  `core_categories` gated by OpenCL version arg (`1.0/1.1/1.2`), fixed registry commit hash, `arg_types` marshaling map, `unsupported_extensions`, `needs_pe_wrapper()`, `needs_unix_wrapper()`, `needs_unix_function()`.
- **Dependencies:** Perl modules `XML::LibXML`, `File::Basename`; network fetch (`wget`) to Khronos OpenCL-Docs commit; Wine unixlib ABI assumptions.
- **Integration role:** Canonical source of generated ABI glue; hand-written files implement exceptions declared in `needs_*_wrapper`.
- **Risks:**  
  Generator pins one registry commit (good reproducibility, but possible API drift).  
  Unknown type/arg conversions hard-fail generation.  
  Extension handling is intentionally selective and partly hardcoded.
- **Study notes:** Most maintenance should start here, not in generated files; wrapper exception lists define current feature gaps (callbacks, GL sharing, extension function resolution).

### `sources/gaming/wine/dlls/opencl/opencl.spec`
- **Purpose:** Export table/signatures for `opencl.dll` entrypoints.
- **Important symbols/config:** `@ stdcall <func>(...)` lines encode Wine spec ABI types (`ptr`, `long`, `int64`).
- **Dependencies:** Must match generated PE thunk prototypes and unixlib param structs.
- **Integration role:** Declares the Windows API surface exposed to apps.
- **Risks:** Signature drift breaks call ABI; includes deprecated/stubbed APIs, so exported presence does not imply full behavior.
- **Study notes:** This file is generated; treat it as ABI contract snapshot for OpenCL 1.2-era set plus selected extras.

### `sources/gaming/wine/dlls/opencl/opencl_private.h`
- **Purpose:** Shared PE-side internal header.
- **Important symbols/config:** `OPENCL_CALL(func, params)` macro -> `WINE_UNIX_CALL(unix_##func, params)`; `extension_is_supported()` declaration.
- **Dependencies:** Wine headers (`wine/unixlib.h`, debug, NT types).
- **Integration role:** Central PE-to-Unix call gateway used by `pe_thunks.c` and wrappers.
- **Risks:** Macro hides transport details; enum/order mismatch in unix function table would break calls.
- **Study notes:** Minimal but critical: all PE forwarding passes through this macro.

### `sources/gaming/wine/dlls/opencl/opencl_types.h`
- **Purpose:** Generated OpenCL type and constant definitions used by Wine’s OpenCL DLL implementation.
- **Important symbols/config:** Core typedefs (`cl_*` handles/scalars/structs) and large constant macro set from registry.
- **Dependencies:** Requires integer/base types from included C environment; generated from `cl.xml`.
- **Integration role:** Normalizes Win-side type universe independently of host headers.
- **Risks:** Potential divergence from host OpenCL headers/version; very large macro surface can mask subtle version mismatches.
- **Study notes:** Generated file; if a constant/type is wrong, fix generator inputs/logic, not this header directly.

### `sources/gaming/wine/dlls/opencl/pe_thunks.c`
- **Purpose:** Generated PE-side forwarding thunks from Win32 OpenCL API to unixlib calls.
- **Important symbols/config:** Per-function `struct <func>_params`, `TRACE(...)`, `OPENCL_CALL(...)`; special `extension_is_supported()` table.
- **Dependencies:** `opencl_private.h`, `opencl_types.h`, `unixlib.h`.
- **Integration role:** Main fast path for most APIs; marshals args/returns across Wine PE↔Unix boundary.
- **Risks:**  
  Heavy auto-generated surface: one ABI mismatch propagates widely.  
  `extension_is_supported()` hardcoded denylist can cause app compatibility tradeoffs.
- **Study notes:** Non-wrapper functions here are mechanical pass-through; wrapper-handled functions are intentionally omitted.

### `sources/gaming/wine/dlls/opencl/pe_wrappers.c`
- **Purpose:** Hand-written PE-side special handling for APIs unsuitable for auto-thunking.
- **Important symbols/config:**  
  `filter_extensions()` removes unsupported extension names.  
  Custom `clGetPlatformInfo`/`clGetDeviceInfo` path for extension filtering and capability masking (`~CL_EXEC_NATIVE_KERNEL`).  
  Stubs/FIXMEs for extension-function resolution and GL interop APIs.  
  `DllMain` initializes unix call layer via `__wine_init_unix_call()`.
- **Dependencies:** `wine/wgl.h` for GL types; `unixlib` param structs for forwarded calls.
- **Integration role:** Compatibility policy layer and startup hook around generated thunks.
- **Risks:**  
  Many stubs return `NULL`/`CL_INVALID_*`; apps depending on these paths may fail.  
  Extension filtering logic depends on string parsing correctness and denylist quality.
- **Study notes:** This is the best place to inspect behavior deviations vs native OpenCL loader.

### `sources/gaming/wine/dlls/opencl/unix_private.h`
- **Purpose:** Unix-side internal header for wrappers/thunks.
- **Important symbols/config:**  
  Includes platform OpenCL headers (`CL/cl.h` or `OpenCL/opencl.h`), sets deprecation and target version macros (`CL_TARGET_OPENCL_VERSION 220`), declares hand-written wrapper entrypoints.
- **Dependencies:** Host OpenCL SDK headers and Wine unixlib infrastructure.
- **Integration role:** Bridges Wine-generated ABI structs with native host OpenCL APIs.
- **Risks:** Header selection/macros vary by platform; deprecated API enabling is intentional but can hide future removals.
- **Study notes:** Wrapper declarations here correspond to functions excluded from auto-generated Unix thunks.

### `sources/gaming/wine/dlls/opencl/unix_thunks.c`
- **Purpose:** Generated Unix-side wrappers that unpack param structs and call host OpenCL functions.
- **Important symbols/config:** `wrap_<func>(void *args)` pattern; returns either OpenCL error code (`cl_int` as `NTSTATUS`) or `STATUS_SUCCESS` with out-retval assignment; exports `__wine_unix_call_funcs[]`.
- **Dependencies:** `unix_private.h`, host OpenCL runtime symbols.
- **Integration role:** Counterpart to `pe_thunks.c`; actual host API invocation layer for most functions.
- **Risks:** Function-table order must exactly match `enum opencl_funcs`; callback-sensitive functions are excluded and delegated to `unix_wrappers.c`.
- **Study notes:** Nearly pure glue; correctness relies on generated `unixlib.h` struct layouts.

### `sources/gaming/wine/dlls/opencl/unix_wrappers.c`
- **Purpose:** Hand-written Unix-side implementations for callback/complex APIs that auto-thunks cannot safely translate.
- **Important symbols/config:**  
  `wrap_clBuildProgram`, `wrap_clCreateContext`, `wrap_clCreateContextFromType` drop callback pointers (FIXME).  
  Several APIs (`clEnqueueNativeKernel`, `clSetEventCallback`, `clSetMemObjectDestructorCallback`, `clCompileProgram`, `clLinkProgram`) are not implemented and return `CL_INVALID_OPERATION` or set error accordingly.
- **Dependencies:** Host OpenCL library behavior; unixlib param structs.
- **Integration role:** Fills generator-declared exception slots in Unix call table.
- **Risks:** Major functional gaps for callback-driven program build/link workflows and native kernel path.
- **Study notes:** High-priority area for feature completeness; current behavior favors safety over fidelity.

### `sources/gaming/wine/dlls/opencl/unixlib.h`
- **Purpose:** Generated shared ABI contract between PE and Unix modules.
- **Important symbols/config:**  
  `struct <func>_params` for every unix-callable OpenCL function with Win-sized scalar mappings (`uint32_t`, `ULONGLONG`, `SIZE_T`).  
  `enum opencl_funcs` defines call indices used by `WINE_UNIX_CALL`.
- **Dependencies:** Requires matching inclusion context where `cl_*` types are defined (`opencl_types.h` or host headers).
- **Integration role:** Core marshaling schema; both sides compile against this exact layout/order.
- **Risks:** Any manual drift in struct fields or enum order causes hard ABI corruption across boundary.
- **Study notes:** Treat as generated ABI source-of-truth; verify against generator when debugging cross-boundary issues.

