# Research: sources/graphics/mesa/src/virtio/virtgpu_kumquat_ffi/meson.build

Source group: `group-021812-67f86afd61fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/virtio/virtgpu_kumquat_ffi/lib.rs`

- **Purpose**: Rust-to-C FFI shim for `virtgpu_kumquat`, exposing a C ABI (`extern "C"`, `#[no_mangle]`) for virtio-gpu lifecycle, params/caps, context, resource create/map/import/export, command submit/wait, and snapshot save/restore.
- **Important symbols/config**:
  - `type virtgpu_kumquat_ffi = Mutex<VirtGpuKumquat>`: opaque exported handle is a mutex-wrapped backend object.
  - Type aliases (`drm_kumquat_*`) map FFI-visible structs to `virtgpu_kumquat::defines::*`; comment explicitly requires ABI match with `virtgpu_kumquat_ffi.h`.
  - Error policy helpers: `return_result`, `return_on_error!`, `NO_ERROR = 0`; operation errors map to `-EINVAL`, panic/unwind maps to `-ESRCH`.
  - `virtgpu_kumquat_init` default socket path: `"/tmp/kumquat-gpu-0"`.
- **Dependencies**:
  - `virtgpu_kumquat::VirtGpuKumquat` for core GPU operations.
  - `mesa3d_util` traits/types for FD/handle ownership (`OwnedDescriptor`, `IntoRawDescriptor`, `FromRawDescriptor`, `MesaHandle`).
  - `libc` errno constants, `log::error`, std FFI/pointer/slice/panic primitives.
- **Integration role**:
  - Thin translation layer between C callers and Rust backend, including raw pointer/slice conversion and handle ownership transfer.
  - Converts backend outputs into C struct fields (e.g., map pointer/size, exported handle/fence/resource info).
  - Ensures panic containment at FFI boundary with `catch_unwind`.
- **Risks / caveats**:
  - Heavy `unsafe` preconditions: caller must guarantee pointer validity, sizes, and ownership semantics; violations are UB.
  - `Mutex::get_mut().unwrap()` can panic on poisoning; current behavior degrades to `-ESRCH` via `catch_unwind`, potentially obscuring root cause.
  - Error collapsing to mostly `-EINVAL` loses backend-specific errno fidelity.
  - `virtgpu_kumquat_execbuffer` has `in_fences` hardcoded empty (`TODO`), so fence dependency semantics are incomplete.
  - `virtgpu_kumquat_finish` assumes pointer came from `Box::into_raw` and is not double-freed.
- **Study notes**:
  - Verify ABI parity against header (`include/virtgpu_kumquat_ffi.h`) and struct packing/alignment.
  - Trace how `VirtGpuKumquat` methods define expected threading/locking behavior (currently no explicit lock API usage beyond `get_mut`).
  - Check how callers interpret `-ESRCH` vs `-EINVAL`, especially for retry/recovery paths.

### `sources/graphics/mesa/src/virtio/virtgpu_kumquat_ffi/meson.build`

- **Purpose**: Build definition for the Rust FFI static library and its Meson dependency export.
- **Important symbols/config**:
  - `static_library('virtgpu_kumquat_ffi', 'lib.rs', rust_abi: 'c')` builds C-ABI Rust archive.
  - `gnu_symbol_visibility: 'hidden'` reduces symbol visibility scope.
  - Rust lint flag `-Dunsafe_op_in_unsafe_fn` enforces explicit unsafe blocks inside unsafe fns.
  - `dep_virtgpu_kumquat_ffi` publishes include dir and link target for downstream consumers.
- **Dependencies**:
  - Rust crates via Meson deps: `rust-log >=0.4.22`, `rust-libc >=0.2.168`, `dep_mesa3d_util`.
  - Internal link deps: `libmesa_protocols`, `libmesa_rust_util`, `libvirtgpu_kumquat`.
- **Integration role**:
  - Bridges Mesa’s Meson graph with Rust FFI crate and provides reusable dependency object for other Mesa components.
- **Risks / caveats**:
  - Toolchain/version drift risk across Rust crate fallbacks and Meson wrap dependencies.
  - Hidden visibility plus static linking is usually fine, but symbol expectations should match consumer linkage model.
  - C ABI correctness depends on Rust structs/types and headers staying synchronized; build file cannot enforce that alone.
- **Study notes**:
  - Confirm where `rust_global_args` originates and whether it adds ABI/optimization/sanitizer constraints affecting this library.
  - Audit downstream users of `dep_virtgpu_kumquat_ffi` for include/link order assumptions.

