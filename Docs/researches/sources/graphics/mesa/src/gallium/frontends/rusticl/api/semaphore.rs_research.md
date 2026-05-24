# Research: sources/graphics/mesa/src/gallium/frontends/rusticl/api/semaphore.rs

Source group: `group-021197-3c5956b7669d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/api/program.rs`

- **Purpose:** OpenCL program API surface for Rusticl: creation (`Source`/`Binary`/`IL`), build/compile/link, info queries, refcount ops, and specialization constants.
- **Important symbols/configuration:** `CLInfo<cl_program_info>` and `CLInfoObj<cl_program_build_info, cl_device_id>` implementations; `validate_devices`; `create_program_with_*`; `build_program`/`compile_program`; `link_program`; `set_program_specialization_constant`; explicit OpenCL error mapping throughout.
- **Dependencies:** `core::{program,context,device}`, API helpers (`CLInfoValue`, `cl_slice`, C-string conversion), callback wrapper `ProgramCB`, proc-macro entrypoints (`#[cl_entrypoint]`, `#[cl_info_entrypoint]`).
- **Integration role:** Thin-but-strict boundary from C ABI to `Program` core logic, enforcing spec preconditions before dispatching to `Program::{new,from_bins,from_spirv,build,compile,link,...}`.
- **Risks:** Heavy unsafe pointer/slice handling; behavior depends on caller honoring OpenCL ABI contracts. Some spec paths are noted but not fully implemented (e.g., TODOs, unsupported release callback, some commented error cases). Source assembly uses `CString::from_vec_unchecked` based on prior NUL filtering correctness.
- **Study notes:** Follow `core/program.rs` state transitions (`build_info`, per-device status, in-progress checks). Verify how binary-status vectors and callback invocation timing align with CTS expectations.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/api/queue.rs`

- **Purpose:** Command-queue API handling: queue info queries, queue creation (legacy + properties), marker/barrier enqueue APIs, flush/finish, retain/release.
- **Important symbols/configuration:** `CLInfo<cl_command_queue_info>`; property gates `valid_command_queue_properties` and `supported_command_queue_properties`; `create_command_queue_impl`; enqueue helpers via `create_and_queue`.
- **Dependencies:** `core::{queue,event,context,device}`, API event-list parsing, `mesa_rust_util::properties::Properties`.
- **Integration role:** Validates queue/device/context compatibility and maps API requests to `Queue`/`Event` scheduling primitives.
- **Risks:** Marker/barrier semantics are explicitly TODO (current closures are no-op coordination placeholders). Property support is partial (notably on-device queue features); error behavior may be conservative.
- **Study notes:** Inspect `core/queue` execution model (ordering, flush behavior) plus `create_and_queue` to understand actual synchronization guarantees.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/api/semaphore.rs`

- **Purpose:** KHR semaphore extension entrypoints (create/info/retain/release/import-export/reimport and queue signal/wait).
- **Important symbols/configuration:** `CLInfo<cl_semaphore_info_khr>`; `create_semaphore` parsing `MultiValProperties`; handle types constrained to `CL_SEMAPHORE_HANDLE_SYNC_FD_KHR`; only binary semaphore type accepted.
- **Dependencies:** `core::{semaphore,queue,context,device}`, event queuing (`create_and_queue`), property parsing and conversions (`TryIntoWithErr`, `CheckedPtr`).
- **Integration role:** Bridges external semaphore handles (sync FD) and queue-executed GPU synchronization into Rusticl’s event/queue pipeline.
- **Risks:** Payload lists are currently ignored in enqueue APIs; functionality is intentionally narrow (single device association, binary semaphores, sync-fd path). Correctness depends on strict context/device matching checks.
- **Study notes:** Review `core/semaphore.rs` for FD ownership/duplication, imported/exportable state handling, and `gpu_signal`/`gpu_wait` behavior under concurrent queue execution.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/api/types.rs`

- **Purpose:** Shared API types/utilities: callback wrappers with safety invariants and `CLVec` 3D vector helpers for OpenCL-style coordinate arrays.
- **Important symbols/configuration:** `cl_callback!` macro generates callback struct/types and `new`/`try_new`; concrete callback types (`ProgramCB`, `EventCB`, etc.); `CLVec<T>` arithmetic and size/offset helpers; `IdpAccelProps::new`.
- **Dependencies:** Core objects (`Context`, `Event`, `MemBase`, `Program`, `Queue`), conversion helpers, generated OpenCL types.
- **Integration role:** Central ABI glue used across many entrypoints for safe-ish callback storage/invocation and coordinate math.
- **Risks:** `unsafe impl Send/Sync` and callback invocation are sound only if caller upholds documented thread-safety/data invariants. `CLVec::from_raw` is intentionally unsafe and narrowly valid for OpenCL 3-element vectors.
- **Study notes:** Trace all `try_new` call sites to confirm `func/data` validation patterns and async callback execution contexts.

## `sources/graphics/mesa/src/gallium/frontends/rusticl/api/util.rs`

- **Purpose:** Core API utility layer for query-style OpenCL functions (`clGet*Info` family), generic property serialization, pointer/slice validation, and common argument checks.
- **Important symbols/configuration:** `CLInfoValue` (`input`, `write`, `write_iter`, `write_len_only`); unsafe traits `CLInfo`/`CLInfoObj`; `CLProp` + many impls (primitives, strings, slices, pointers, property arrays, `Option`); `cl_slice::{from_raw_parts,...}` checked wrappers.
- **Dependencies:** `core::{event,queue}`, API types (`CLVec`, callbacks), `mesa_rust_util::properties`.
- **Integration role:** Foundational adapter used by most API files to turn opaque C buffers into typed Rust reads/writes while enforcing OpenCL size/error conventions.
- **Risks:** Unsafe boundaries still rely on caller guarantees beyond “obvious” pointer validity checks. Arithmetic in helpers like `check_copy_overlap` is unchecked `usize` math, so upstream bounds validation is important.
- **Study notes:** Good focal point for auditing API memory-safety posture; verify all `CLInfoValue::input` and `cl_slice` uses for alignment/length assumptions.

