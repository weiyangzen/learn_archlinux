# Research: sources/graphics/mesa/src/gallium/frontends/rusticl/core/context.rs

Source group: `group-021199-5fd2f21c63c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/context.rs`
- **Purpose:** Owns OpenCL context state across one or more Rusticl devices, including memory object creation, SVM/BDA tracking, GL interop flushing, and context-dtor callbacks.
- **Important symbols/config:** `Context`, `SVMAlloc` (`Drop` handles `mmap/munmap` or host dealloc), `TrackedBDAAlloc`, `create_buffer`, `create_texture`, `alloc_svm_ptr`, `copy_svm*`, `migrate_svm`, `add_bda_ptr/find_bda_alloc/remove_bda`, `import_gl_buffer`, `worker_queue`.
- **Dependencies:** `Device`/`PipeScreen` resource APIs, `Allocation` migration helpers, `QueueContext`, `Platform::vm` virtual-address manager, GL context manager (`GLCtxManager`), Gallium `RWFlags` and resource flags.
- **Integration role:** Sits between API-layer memory calls and per-device Gallium resources; kernel/queue paths rely on its SVM and BDA lookup/migration behavior.
- **Risks:** Unsafe VM operations (`mmap`, `munmap`, raw pointer copies), lock contention (`svm`, `bda_ptrs`, dtors), partial cross-device behavior differences (`system_svm_supported` vs VM-backed), and subtle correctness around map/copy flags (e.g., `CL_MAP_WRITE_INVALIDATE_REGION` short-circuit).
- **Study notes:** Verify `Platform::vm` initialization/lifetime rules and check all callers of `remove_svm_ptr`/`remove_bda` for leak-free cleanup symmetry.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/device.rs`
- **Purpose:** Builds and exposes per-device OpenCL capability model, extension/version advertisement, resource/limit queries, and helper-context utilities.
- **Important symbols/config:** `DeviceBase`, `Device`, `DeviceCaps`, `fill_format_tables`, `fill_extensions`, `check_version`, `set_device_type`, `svm_supported/api_svm_supported`, subgroup feature probes, `create_context/recycle_context`.
- **Configuration knobs:** `RUSTICL_CL_VERSION`, `RUSTICL_DEVICE_TYPE`, plus debug/platform feature gates (`Platform::dbg()`, `Platform::features()`), LLVM-version gate for kernel clock.
- **Dependencies:** Gallium screen/context caps, CLC/SPIR-V capability plumbing, global `Platform` device registry, format table from `format.rs`.
- **Integration role:** Canonical source for CL device identity and feature contracts consumed by context creation, kernel compilation/execution decisions, and extension reporting.
- **Risks:** Capability under/over-advertisement due many CTS/workaround conditionals, helper context mutex serialization pressure, hardcoded limits (`max_grid_dimensions = 3`, capped constants) potentially diverging from hardware reality.
- **Study notes:** Cross-check extension/version logic against spec minimums and inspect `linkonce_supported` version parsing for edge cases across future tool version formats.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/event.rs`
- **Purpose:** Implements OpenCL event lifecycle, callback dispatch, dependency traversal, profiling timestamps, and safe teardown of deep dependency chains.
- **Important symbols/config:** `Event`, `EventMutState`, `EventSig`, `set_status`, `add_cb`, `call`, `wait`, `deep_unflushed_deps`, `deep_unflushed_queues`, custom `Drop`.
- **Dependencies:** `Context`, `Queue`, Gallium timestamp query objects (`PipeQueryGen`), callback types from API layer.
- **Integration role:** Scheduling and synchronization glue between enqueue-time command graphs and queue execution/flush behavior.
- **Risks:** State transitions depend on strict status ordering assumptions; callback invocation outside lock is correct but can expose reentrancy complexity; periodic timed wait loop (`1s`) may hide latency/debug issues.
- **Study notes:** Trace queue worker/flush code to confirm `CL_QUEUED -> SUBMITTED -> RUNNING -> COMPLETE/error` transitions are always monotonic and that profiling timestamps are valid for all command classes.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/format.rs`
- **Purpose:** Defines OpenCL image-format universe, CL<->pipe format mappings, profile-required format classification, and GL internal-format to CL format mapping.
- **Important symbols/config:** `RusticlImageFormat`, `FORMATS`, `cl_format_table!`, requirement predicates (`req_for_full_*`), `CLFormatInfo` trait (`channels`, `pixel_size`, `to_pipe_format`), `format_from_gl`.
- **Dependencies:** OpenCL generated enums/types and Gallium `pipe_format`.
- **Integration role:** Used by device capability table construction and by GL interop image property derivation.
- **Risks:** Table-driven support means omissions/comments (“broken on …”) directly affect API-visible format support; unsupported mapping returns `None`, and some paths assume known formats.
- **Study notes:** Compare this table against current CTS-required format matrix and confirm disabled formats align with known driver bugs.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/gl.rs`
- **Purpose:** Implements OpenCL-OpenGL sharing via Mesa GL interop extensions (EGL/GLX), including object export, flushing/fencing, and cube-map shadow-copy helpers.
- **Important symbols/config:** `XPlatManager` (`dlsym` proc loading), `GLCtxManager::new/do_flush/export_object/flush`, `GLExportManager::get_gl_mem_props`, `GLObject`, `copy_cube_to_slice`, `copy_slice_to_cube`, `interop_to_cl_error`.
- **Dependencies:** Mesa GL interop extension entrypoints, `Context`/`Device`/`QueueContext`, memory/image abstractions, pipe fence/resource APIs.
- **Integration role:** Bridge layer enabling CL memory objects backed by GL resources and synchronization across APIs.
- **Risks:** Unsafe function-pointer transmute/dynamic loading, platform-conditional GLX path behavior, correctness sensitivity in cube-face indexing/format assumptions, fd lifecycle correctness on error paths.
- **Study notes:** Validate behavior when required interop symbols are missing and audit fence import/wait path for multi-device contexts.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/kernel.rs`
- **Purpose:** End-to-end kernel pipeline: SPIR-V/NIR lowering, variant compilation/caching, argument metadata modeling, and runtime dispatch construction.
- **Important symbols/config:** `KernelArgValue`, `KernelArgType`, `CompiledKernelArgType`, `KernelInfo`, `NirKernelBuild(s)`, `convert_spirv_to_nir`, `compile_nir_*` stages, `KernelExecBuilder`, `Kernel::launch`.
- **Dependencies:** Program/build artifacts, device capabilities (`shareable_shaders`, address bits, subgroup support), NIR pass stack, Gallium context/resource bindings, SVM/BDA/context memory services.
- **Integration role:** Central compute execution engine binding API kernel objects to device-specific executable state and dispatching grids with resource/sampler/image setup.
- **Risks:** Heavy unsafe/raw-byte packing and pointer handling, many `unwrap/panic` assumptions in internal paths, variant-dependent behavior (`Optimized` vs `Default`) may create hard-to-debug divergences, and subgroup query path expects CSO-backed build in some branches.
- **Study notes:** Follow `QueueContext` binding methods (`bind_kernel`, `update_cb0`, `launch_grid`) to verify ABI alignment assumptions and inspect shader-cache key stability with specialization constants.

