# Research: sources/graphics/mesa/src/gallium/frontends/rusticl/core/semaphore.rs

Source group: `group-021200-fd3f75f91a0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/memory.rs`

- **Purpose**: Core OpenCL memory implementation for Rusticl (`cl_mem`, buffers, images, samplers), including allocation ownership, host/device migration, map/unmap semantics, SVM/sub-buffer layering, and GL-imported memory handling.
- **Important symbols/config**:
  - `Allocation` (`Resource`, `SubAlloc`, `Svm`) and `ResourceAllocation` with `valid_on` tracking.
  - `ResourceValidityEntity::{Host, Device}` + migration helpers `get_res_for_access`, `migrate_to_hostptr`.
  - `MemBase`, `Buffer`, `Image`, `Sampler`.
  - Mapping tracker: `Mapping<T>` + `TrackedPointers` with refcounted API-visible maps.
  - `CLImageDescInfo` trait normalizes image-type math (`dims`, pitches, `pipe_box`).
  - `sw_copy` software fallback for row/slice-pitched copies.
- **Dependencies**:
  - Gallium pipe wrappers (`PipeResourceOwned`, `PipeTransfer`, sampler/image view APIs).
  - Context/queue/device/platform utilities (`QueueContext`, `Platform::dbg`, `perf_warning!`).
  - OpenCL generated types/constants and GL interop helpers.
- **Integration role**:
  - Central bridge between OpenCL memory API behavior and Gallium resources.
  - Supplies objects and operations used by enqueue paths (read/write/copy/map/fill) and kernel binding (sampler/image views).
- **Risks**:
  - Heavy `unsafe` pointer arithmetic/copy paths; correctness depends on validated sizes/pitches and non-overlap assumptions.
  - Migration correctness relies on `valid_on` bookkeeping and explicit flush/wait points; subtle stale-data risk if state transitions regress.
  - Some paths intentionally unsupported (`unimplemented!()` for image migration from host_ptr entity).
  - Performance cliffs on software/map fallbacks (explicitly warned via `perf_warning!`).
- **Study notes**:
  - Trace `RWFlags` transitions to understand when validity is cleared vs extended.
  - Focus on parent-backed images (`Mem::Buffer`) since many operations lower to buffer rect logic.
  - Check how API layer guarantees map lifetime/refcount expectations for non-blocking maps.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/platform.rs`

- **Purpose**: Global Rusticl platform singleton setup, debug/feature env parsing, device list initialization, platform extension aggregation, and optional shared VM reservation for SVM.
- **Important symbols/config**:
  - `Platform`, `PlatformDebug`, `PlatformFeatures`, `PlatformVM`.
  - Env vars: `RUSTICL_DEBUG`, `RUSTICL_FEATURES`, `RUSTICL_MAX_WORK_GROUPS`.
  - One-time init guards: `PLATFORM_ENV_ONCE`, `PLATFORM_ONCE`.
  - Macros: `perf_warning!`, `rusticl_warn_once!`.
- **Dependencies**:
  - Device discovery/capability APIs, Mesa VM reservation (`ScreenVMAllocation`, `VM`), OpenCL ICD dispatch tables.
- **Integration role**:
  - Supplies global platform/device state used by virtually all core modules.
  - Debug flags directly influence behavior/logging in build/memory/queue code.
- **Risks**:
  - `static mut` usage is carefully serialized via `Once`; misuse outside intended access patterns would be unsafe.
  - VM allocation strategy (`1/8`, power-of-two) is heuristic; failure degrades SVM support.
- **Study notes**:
  - Follow `init_once()` call sites to confirm platform/debug initialization ordering.
  - Inspect how `extension_string` intersection logic affects exposed platform-level capabilities.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/program.rs`

- **Purpose**: OpenCL program lifecycle (source/IL/binary), per-device compile/build/link state, kernel metadata extraction, and NIR conversion pipeline.
- **Important symbols/config**:
  - `ProgramSourceType`, `Program`, `ProgramBuild`, `DeviceProgramBuild`.
  - Async job closures: `create_build_closure`, `create_compile_closure`, `create_link_closure`.
  - Binary format constants/header parsing (`BIN_RUSTICL_MAGIC_STRING`, versioned header sizes).
  - Disk cache bootstrap (`get_disk_cache`) tied to compiler-related function pointers.
  - `prepare_options` canonicalizes/filters CL compile options.
- **Dependencies**:
  - CLC/SPIR-V/NIR stack (`mesa_rust::compiler::*`), LLVM/clang translator bindings, context worker queue, device compiler caps.
- **Integration role**:
  - Produces device executable/library state and kernel info consumed by kernel enqueue/binding paths.
  - Connects OpenCL API build/compile/link semantics to async backend compilation.
- **Risks**:
  - Multiple lock scopes and async callbacks: ordering is deliberate; regressions can deadlock or expose inconsistent status.
  - Binary parsing is manual/unsafe blob reading; robust overrun checks exist but format changes are sensitive.
  - Kernel signature unification currently assumed (`has_unique_kernel_signatures` always true).
- **Study notes**:
  - Track state transitions of `status/bin_type/log/options` across compile vs build vs link.
  - Compare `validate_spirv` and `allow_invalid_spirv` debug flags’ effects on accepted binaries.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/queue.rs`

- **Purpose**: Command queue execution engine with worker/signal threads, dependency handling, in-order progression, flush/fence signaling, and transient GPU state caching for dispatch.
- **Important symbols/config**:
  - `QueueContext`, `QueueContextWithState` (kernel/sampler/image/CB0 state tracking).
  - `Queue` with `pending`, `last`, cross-thread channels.
  - Panic-resilient wrappers `QueueEvent`, `QueueEvents`.
  - `flush_events` batching to fence + signaling thread.
  - Debug behavior: `Platform::dbg().sync_every_event`.
- **Dependencies**:
  - Event model, kernel build variants/CSO, memory sampler-state wrapper, Gallium `PipeContext`/`PipeFence`.
- **Integration role**:
  - Executes all queued operations and enforces dependency semantics across queues/user events.
  - Acts as runtime locus for actual GPU command submission and completion signaling.
- **Risks**:
  - Concurrency-heavy design (2 threads + channels + shared queue state) has deadlock/error-propagation sensitivity.
  - Device reset handling collapses events to error; post-error behavior is implementation-defined.
  - Event ordering correctness depends on careful flush-before-cross-queue-wait logic.
- **Study notes**:
  - Read alongside `event.rs` to fully understand dependency and signaling guarantees.
  - Verify how profiling timestamps (`Queued`) map to later status transitions.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/semaphore.rs`

- **Purpose**: OpenCL semaphore object backed by Gallium fences, including import/export (`sync_fd`) and GPU signal/wait sequencing.
- **Important symbols/config**:
  - `Semaphore`, `SemaphoreState`, `Fence::{AlwaysSignalled,Fence}`.
  - `SemaphoreWaitAction` state machine and `SemaphoreState::do_action`.
  - `SemaphoreHandle::SyncFD`, `fd()` export logic, `reimport()`.
- **Dependencies**:
  - Queue/event integration (`EventSig`, queue weak refs for flush-before-export), helper context fence import/export.
- **Integration role**:
  - Synchronization primitive bridging OpenCL semaphore APIs with GPU queue operations and external fence handles.
- **Risks**:
  - Condition-variable coordination is strict; wrong signal-state transitions could block indefinitely.
  - Imported semaphore semantics (`WaitImported` path) intentionally bypass local state assumptions.
- **Study notes**:
  - Confirm single-consumer signaled/reset contract against OpenCL KHR semaphore semantics in API layer.
  - Audit `fd()` behavior where last queue flush is required before waiting/export.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/util.rs`

- **Purpose**: Small core helpers for memory-type-to-pipe-target mapping and safe `pipe_box` construction from OpenCL origins/regions.
- **Important symbols/config**:
  - `cl_mem_type_to_texture_target`, `_gl` variant for cube-map-face override.
  - `create_pipe_box` normalizes 1D/2D/array semantics and swaps axes for `IMAGE1D_ARRAY`.
- **Dependencies**:
  - OpenCL memory constants, Gallium `pipe_texture_target`/`pipe_box`, GL helper `is_cube_map_face`.
- **Integration role**:
  - Used by memory/image copy/read/write paths to translate API coordinates into Gallium-compatible boxes.
- **Risks**:
  - Shape normalization mistakes here propagate broadly to image transfer correctness.
- **Study notes**:
  - Cross-check `IMAGE1D_ARRAY` axis swap assumptions with all call sites in `memory.rs`.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/core/version.rs`

- **Purpose**: OpenCL version constants/utilities and conversions between packed `cl_version` and Rust enum `CLVersion`.
- **Important symbols/config**:
  - `CLVersion` enum + constants (`CL1_0_VER` … `CL3_1_VER`).
  - `mk_cl_version`, `mk_cl_version_ext`, `api_str`, `clc_str`.
  - `TryFrom<cl_version>` validation mapping.
- **Dependencies**:
  - OpenCL generated masks/macros/types (`rusticl_opencl_gen`).
- **Integration role**:
  - Shared version encoding/decoding for platform/device/program option handling.
- **Risks**:
  - `TryFrom` currently rejects `CL3_1_VER` (returns `CL_INVALID_VALUE`), while enum/const include 3.1; this asymmetry is easy to miss.
- **Study notes**:
  - Check whether `CL3_1` rejection is intentional compatibility gating or a drift bug relative to advertised support.

