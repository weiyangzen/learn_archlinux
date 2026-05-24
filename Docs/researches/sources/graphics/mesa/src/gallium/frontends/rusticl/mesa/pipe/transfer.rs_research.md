# Research: sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/pipe/transfer.rs

Source group: `group-021204-f0c4849dd6e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/pipe/context.rs`
- **Purpose:** Safe-ish Rust wrapper over Gallium `pipe_context` focused on Rusticl compute operations (resource I/O, mapping, compute dispatch, bindings, queries, sync).
- **Important symbols/config:** `PipeContext`, `PipeContextPrio`, `RWFlags`, `has_required_cbs()`, `Drop` flush/destroy logic; context creation uses screen `context_create` with compute-only semantics set in screen layer.
- **Dependencies:** `NirShader`, `PipeScreen`, `PipeResourceOwned`, `PipeTransfer`, `PipeFence`, many `mesa_rust_gen` FFI callbacks.
- **Integration role:** Central execution object used by higher layers to upload data, create/bind compute state, set constants/images/samplers/globals, launch grids, and synchronize with fences/barriers.
- **Risks:** Heavy `unwrap()` on callback pointers; safety relies on `has_required_cbs()` plus optional-feature guards. Raw-pointer APIs (`bind_compute_state`, query methods) require strict lifetime/concurrency discipline.
- **Study notes:** Ownership handoff with `PipeScreenOwned::into_raw()/from_raw()` is critical to avoid leaks; `clear_image_buffer` performs CPU-side looped clears; `flush()` assumes fence creation succeeds (`unwrap()`).

## `sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/pipe/device.rs`
- **Purpose:** Probe Gallium loader devices and select enabled ones for Rusticl screen creation.
- **Important symbols/config:** `PipeLoaderDevice`, `load_devs()`, `get_enabled_devs()`, `load_screens()`, env var `RUSTICL_ENABLE`.
- **Dependencies:** `pipe_loader_probe/create_screen/release`, `PipeScreenWithLdev`, `ThreadSafeCPtr`, C-string helpers.
- **Integration role:** Entry path from system GPUs/drivers into Rust wrappers; enforces driver/device filtering policy before screen init.
- **Risks:** `RUSTICL_ENABLE` parsing is permissive and stateful (`last_driver` + bit shifting); malformed token sequences can silently alter enabled-device masks.
- **Study notes:** Driver aliases are normalized (`llvmpipe/lp -> swrast`, `freedreno -> msm`) and `panfrost` mask is mirrored to `panthor`.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/pipe/fence.rs`
- **Purpose:** RAII wrappers for fence FDs and Gallium fence handles.
- **Important symbols/config:** `FenceFd` (closes fd on drop), `PipeFence` (`export_fd`, `gpu_signal`, `gpu_wait`, `wait`).
- **Dependencies:** `PipeScreen` fence functions, `PipeContext` fence-server callbacks, libc `close`.
- **Integration role:** Synchronization bridge between CPU waits, GPU server-side waits/signals, and external fd-based sync interop.
- **Risks:** `gpu_signal/gpu_wait` only `debug_assert!` capability checks; misuse in release builds can panic via callback `unwrap()`.
- **Study notes:** `PipeFence` owns a screen ref to keep fence ops valid through lifetime.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/pipe/query.rs`
- **Purpose:** Typed query abstraction over `pipe_query` using const generics + traits.
- **Important symbols/config:** `PipeQueryGen<Q>`, `QueryResultTrait`, `PipeQuery<'a, R>`, `QueryReadTrait`; currently maps timestamp query to `u64`.
- **Dependencies:** `PipeContext` query callbacks (`create/end/get_result/destroy`), `pipe_query_result` union.
- **Integration role:** Lets Rusticl request/query GPU timing-like data with compile-time result typing.
- **Risks:** Limited query-type coverage; raw union field access is unsafe and correctness depends on trait mapping staying accurate.
- **Study notes:** `new()` calls `end_query` immediately after creation; behavior correctness depends on Gallium query semantics.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/pipe/resource.rs`
- **Purpose:** Ownership/refcount wrappers for `pipe_resource`, plus image/sampler view helper construction.
- **Important symbols/config:** `PipeResourceOwned`, `PipeResource`, `PipeImageView`, `PipeSamplerView`, `AppImgInfo`, frontend-private flag `PIPE_RESOURCE_FLAG_RUSTICL_IS_USER`.
- **Dependencies:** `pipe_resource_reference`, sampler/image view structs/unions, `PipeContext` for sampler view creation.
- **Integration role:** Core memory object layer used across context/screen for buffers/textures, image bindings, sampler views, and user-memory tagging.
- **Risks:** Multiple unsafe transmutes/casts; buffer-derived 2D view fields cast to `u16` (possible truncation if oversized inputs); many invariants enforced only by `debug_assert!`.
- **Study notes:** `PipeImageView` and `PipeSamplerView` explicitly hold/refcount underlying resources to avoid premature frees across FFI boundaries.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/pipe/screen.rs`
- **Purpose:** High-level wrapper over `pipe_screen` and loader device, including refcount management and resource/context factory APIs.
- **Important symbols/config:** `PipeScreenWithLdev`, `PipeScreenOwned`, `PipeScreen`, `ResourceType`, `ScreenVMAllocation`, `has_required_cbs()`.
- **Dependencies:** Device loader wrapper, context/resource/fence wrappers, NIR/compiler options, disk cache wrapper, broad Gallium screen callbacks.
- **Integration role:** Main capability and allocation hub: creates contexts/resources, imports dmabufs, reports caps/UUIDs/vendor/timestamps, manages VM/fences/semaphores.
- **Risks:** Manual atomic refcounting over C field must stay consistent with external expectations; many methods depend on optional callbacks and may fail/return `None`; unsafe `from_raw/into_raw` contracts are strict.
- **Study notes:** Constructor resets `refcnt` to 1 after callback validation; resource creation paths encode Rusticl policy (`PIPE_BIND_OPENCL`, staging flags, image support toggles).

## `sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/pipe/transfer.rs`
- **Purpose:** RAII wrapper for mapped transfers (`pipe_transfer` + returned mapped pointer).
- **Important symbols/config:** `PipeTransfer<'a>` with `is_buffer` branch, `Drop` unmaps then unreferences resource.
- **Dependencies:** `PipeContext` unmap methods, `pipe_resource_reference`, transfer metadata fields (`stride`, `layer_stride`, `box_`).
- **Integration role:** Returned by context map calls to ensure mapped regions are correctly unmapped and resource lifetime is extended while mapped.
- **Risks:** Raw pointer exposure (`ptr()`) and `unsafe impl Send` rely on driver/thread-safety assumptions outside Rust type system.
- **Study notes:** Constructor takes an extra resource reference immediately, preventing driver-freed transfer teardown from invalidating resource ownership.

