# Research: sources/graphics/mesa/src/gallium/frontends/rusticl/api/platform.rs

Source group: `group-021196-d3df89ec868e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/api/context.rs`
- **Purpose:** Implements OpenCL context APIs (`clCreateContext*`, retain/release, info queries) plus GL-context interop query (`clGetGLContextInfoKHR`).
- **Important symbols/config:** `CLInfo<cl_context_info>` for `cl_context`; `CLInfo<cl_gl_context_info>` for `GLCtxManager`; property parsing via `Properties<cl_context_properties>`; GL interop keys (`CL_EGL_DISPLAY_KHR`, `CL_GL_CONTEXT_KHR`, `CL_GLX_DISPLAY_KHR`).
- **Dependencies:** `core::context`, `core::device`, `core::gl`, `core::platform`; `UUID_SIZE`; callback wrappers (`CreateContextCB`, `DeleteContextCB`).
- **Integration role:** Converts raw CL handles to internal `Context`/`Device`, validates OpenCL-required error cases, and wires optional GL-sharing metadata into `Context::new`.
- **Risks:** callback for `clCreateContext` is currently parsed but unused (`TODO`); GL sharing currently constrained to one device and exact UUID match; heavy reliance on unsafe property array assumptions (null-terminated by spec).
- **Study notes:** Good reference for how spec error clauses are mapped directly into early returns; context/device dedup path (`sort`+`dedup`) is explicit and standards-aligned.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/api/device.rs`
- **Purpose:** Implements device discovery and most `clGetDeviceInfo` reporting, plus timer APIs and sub-device stubs.
- **Important symbols/config:** `SPIRV_SUPPORT_STRING`/`SPIRV_SUPPORT`; large `CLInfo<cl_device_info>` match; `get_device_ids`; `get_host_timer`/`get_device_and_host_timer`.
- **Dependencies:** `core::device`, `core::platform`, `core::version`; Mesa C bindings (`mesa_version_string`), pointer helpers.
- **Integration role:** Main capability exposure layer from internal `Device` traits/caps to OpenCL-visible properties and extension-gated queries.
- **Risks:** many features intentionally return zero/false/stub values (pipes/device enqueue/subdevices), so behavior gaps are policy-driven; correctness depends on internal caps being consistent with exposed extensions.
- **Study notes:** Strong example of extension-conditioned query handling (`... if dev.feature_supported()` guards) and strict spec-style argument validation in `clGetDeviceIDs`.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/api/event.rs`
- **Purpose:** Implements event object lifecycle, info/profiling queries, waiting, callbacks, and shared queueing helper.
- **Important symbols/config:** `CLInfo<cl_event_info>`, `CLInfo<cl_profiling_info>`; `wait_for_events`; `set_event_callback`; `set_user_event_status`; `create_and_queue`.
- **Dependencies:** `core::event`, `core::queue`, `core::context`; `Arc`/`Weak` usage for object identity without ref bumps in info queries.
- **Integration role:** `create_and_queue` is a central utility used by enqueue APIs in other modules to build event chains, queue work, optionally block, and normalize error propagation.
- **Risks:** profiling `CL_PROFILING_COMMAND_COMPLETE` currently aliases `End`; blocking path collapses negative dependency statuses into generic wait-list error unless command itself returns another negative code.
- **Study notes:** `wait_for_events` does pre-flush of deep unflushed queues, which is important for cross-queue dependency progress.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/api/icd.rs`
- **Purpose:** Defines Rusticl’s OpenCL ICD dispatch table, exported C symbols, handle/type validation, and refcount bridge traits/macros.
- **Important symbols/config:** `DISPATCH` via `cl_dispatch!`; `CL_ICD2_TAG_KHR`; `RusticlTypes`; `CLObjectBase`; traits `ReferenceCountedAPIPointer`, `BaseCLObject`, `ArcedCLObject`; macros `impl_cl_type_trait*`.
- **Dependencies:** imports almost all API modules plus `core::platform`; `rusticl_opencl_gen` ABI types.
- **Integration role:** Core glue between Khronos ICD loader function pointers and Rust internal objects; enforces “is this our object/type?” checks before dereference.
- **Risks:** `clGetExtensionFunctionAddress` uses `to_str().unwrap()` and can panic on non-UTF8 input; dispatch function list is manual and drift-prone; raw `Arc` strong-count manipulation is safe only if pointer provenance checks remain correct.
- **Study notes:** The offset-based pointer reconstruction (`offset_of!` + `byte_sub/byte_add`) is the key mechanism for embedding ICD base structs in internal objects.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/api/kernel.rs`
- **Purpose:** Implements kernel creation/query APIs, argument setting (regular/SVM/device-address), exec-info setup, enqueue of kernel execution, and suggested local size query.
- **Important symbols/config:** `CLInfo` impls for kernel info/arg/workgroup/subgroup; `set_kernel_arg*`; `set_kernel_exec_info`; `enqueue_ndrange_kernel`; `get_kernel_suggested_local_work_size`.
- **Dependencies:** `core::kernel`, `core::program`, `core::queue`, `core::memory`, `core::device`; event helper `create_and_queue`.
- **Integration role:** Translates API-level NDRange and argument semantics into validated `Kernel` state and queued device work closures.
- **Risks:** mutable-kernel entrypoints rely on OpenCL’s external thread-safety contract (unsafe mutable access); several spec error branches are marked TODO and not yet enforced.
- **Study notes:** NDRange validation is thorough (dimension, divisibility, required WG size, address-bit overflow checks) and is a good map for conformance behavior.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/api/memory.rs`
- **Purpose:** Largest API surface for buffers/images/samplers, map/unmap, rect ops, fills/copies, SVM APIs, and GL memory interop.
- **Important symbols/config:** flag validators (`validate_mem_flags*`, `validate_map_flags*`), image validators (`validate_image_format`, `validate_image_desc`, `validate_buffer`), object creation (`clCreateBuffer*`, `clCreateImage*`, samplers), enqueue operations, SVM helpers, GL acquire/release paths.
- **Dependencies:** `core::memory`, `core::format`, `core::gl`, `core::queue`, `core::context`, `core::device`, `core::event`; utility types (`Properties`, `CLVec`, checked pointer helpers).
- **Integration role:** Central command/data path between host pointers, CL memory objects, queue events, and backend context operations (`read/write/copy/fill/map/svm/gl fence`).
- **Risks:** many conformance gaps are explicitly TODO; some enqueue command tags look inconsistent with API (`clEnqueueWriteImage` uses `CL_COMMAND_WRITE_BUFFER_RECT`, `clEnqueueFillImage` uses `CL_COMMAND_FILL_BUFFER`) which may affect profiling/callback command typing; substantial unsafe pointer handling assumes client-side validity per spec.
- **Study notes:** good place to study spec-to-code translation for memory flags and image descriptor constraints; `create_and_queue` closures show where real backend operations happen.

### `sources/graphics/mesa/src/gallium/frontends/rusticl/api/platform.rs`
- **Purpose:** Implements platform discovery/info and minimal platform-level controls.
- **Important symbols/config:** `CLInfo<cl_platform_info>`; `clGetPlatformIDs`; `clUnloadPlatformCompiler`; `clIcdSetPlatformDispatchDataKHR`.
- **Dependencies:** `core::platform`, version utilities, checked pointer writes.
- **Integration role:** Entry for ICD loader platform enumeration and static platform metadata exposure (`rusticl`, `Mesa/X.org`, `OpenCL 3.1`).
- **Risks:** hardcoded single-platform model; `clUnloadPlatformCompiler` is a no-op TODO; capabilities exposed at platform level depend on aggregate device checks.
- **Study notes:** `Platform::init_once()` and dispatch-data init are key initialization hooks for the whole frontend.

