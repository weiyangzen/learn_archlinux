# Research: sources/graphics/mesa/src/util/rust/atomic_memory_sentinel.rs

Source group: `group-021784-485cfd070bc8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/util/rust/atomic_memory_sentinel.rs`
- **Purpose:** Wraps a mapped `u32` as a cross-platform wait/wake synchronization sentinel using platform backends (`futex`/`WaitOnAddress`-style APIs).
- **Important symbols/config:**
  - `AtomicMemorySentinel { _memory_mapping, atomic_ptr }`
  - `new()` validates mapping size `>= size_of::<u32>()`
  - `signal()`, `wake_all()`, `wait(val)`, `load()`, `store(val)` all use `AtomicU32::from_ptr`
  - Uses `Ordering::SeqCst` for loads/stores
- **Dependencies:** `MemoryMapping`, `MappedRegion`, `MesaResult/MesaError`, `crate::sys::platform::atomic_memory_sentinel`.
- **Integration role:** Provides a minimal, shareable primitive for inter-thread/process synchronization over mapped memory.
- **Risks:**
  - Correctness depends on platform mapping alignment/lifetime guarantees.
  - `unsafe impl Send/Sync` and repeated `from_ptr` rely on strict aliasing/lifetime assumptions.
  - `signal()` wakes with bitset `1` while limiting count to `i32::MAX`; semantics must match backend behavior.
- **Study notes:** Verify platform `wait_bitset/wake_bitset/wake_all` contracts and whether `SeqCst` is required vs acquire/release.

### `sources/graphics/mesa/src/util/rust/defines.rs`
- **Purpose:** Central constants/types for mapping flags, handle types, descriptor metadata, wait abstractions, and `MappedRegion` contract.
- **Important symbols/config:**
  - Mapping flags: `MESA_MAP_CACHE_*`, `MESA_MAP_ACCESS_*`
  - Handle type namespace: `MESA_HANDLE_TYPE_MEM_*`, `MESA_HANDLE_TYPE_SIGNAL_*`
  - `MesaHandle { os_handle, handle_type }` with `try_clone()`
  - `MesaMapping { ptr, size }` (`#[repr(C)]`)
  - `MappedRegion` unsafe trait (`as_ptr`, `size`, `as_mesa_mapping`)
  - `WAIT_CONTEXT_MAX = 16`
- **Dependencies:** `OwnedDescriptor`, `MesaError/MesaResult`, std `Duration`/`fmt`.
- **Integration role:** Shared ABI-ish and policy layer used by mapping/descriptor/sync modules.
- **Risks:**
  - `u32` handle-type constants are unchecked at type level (invalid combinations possible).
  - `MappedRegion` is unsafe and easy to misuse if lifetime guarantees are wrong.
  - Debug impl for `MesaHandle` intentionally omits descriptor details; useful for secrecy but weaker diagnostics.
- **Study notes:** Cross-check constants with virtio-gpu and platform handle import/export paths; confirm `DescriptorType::Memory(u32,u32)` field semantics.

### `sources/graphics/mesa/src/util/rust/descriptor.rs`
- **Purpose:** Defines descriptor ownership/borrowing conversion traits used across platform-specific descriptor wrappers.
- **Important symbols/config:**
  - Traits: `IntoRawDescriptor`, `AsRawDescriptor`, `FromRawDescriptor`, `AsBorrowedDescriptor`
  - `unsafe fn from_raw_descriptor(...)`
  - `impl IntoRawDescriptor for i64` convenience cast
- **Dependencies:** `OwnedDescriptor`, `RawDescriptor`.
- **Integration role:** Normalizes raw descriptor handling for Unix/Windows abstractions in `sys::platform`.
- **Risks:**
  - `FromRawDescriptor` safety is caller-enforced; double-close/use-after-close hazards if violated.
  - `i64 -> RawDescriptor` cast may hide platform-width/sign assumptions.
- **Study notes:** Trace all `from_raw_descriptor` call sites to ensure unique ownership transfer discipline.

### `sources/graphics/mesa/src/util/rust/error.rs`
- **Purpose:** Defines crate-wide error enum and conversion glue into unified `MesaResult<T>`.
- **Important symbols/config:**
  - `MesaError` variants: `InvalidMesaHandle`, `IoError`, `NulError`, `RustixError`, `TryFromIntError`, `Unsupported`, `Utf8Error`, `WithContext`
  - `#[sorted]` (from `remain`) enforces sorted enum variants
  - `type MesaResult<T> = Result<T, MesaError>`
- **Dependencies:** `thiserror`, `remain`, `rustix::io::Errno`, std error types.
- **Integration role:** Common error surface across memory mapping, SHM, descriptor, and platform wrappers.
- **Risks:**
  - `WithContext(&'static str)` only supports static strings (limited contextual richness).
  - Error conversion can lose some domain detail if upstream errors are broad.
- **Study notes:** Audit whether additional structured variants are needed for synchronization/mapping failures.

### `sources/graphics/mesa/src/util/rust/lib.rs`
- **Purpose:** Crate root that composes internal modules and re-exports public API.
- **Important symbols/config:**
  - Internal mods: `atomic_memory_sentinel`, `defines`, `descriptor`, `error`, `memory_mapping`, `shm`, `sys`, etc.
  - Public re-exports include core types (`MemoryMapping`, `SharedMemory`, `AtomicMemorySentinel`) and platform handles/pipes/tubes/events.
- **Dependencies:** Depends on all local modules; indirectly on platform-specific `sys::platform`.
- **Integration role:** Single import surface for downstream users; hides platform module layout.
- **Risks:** Broad re-export surface can leak low-level abstractions and increase API stability burden.
- **Study notes:** Map which re-exports are truly intended public API versus internal convenience.

### `sources/graphics/mesa/src/util/rust/memory_mapping.rs`
- **Purpose:** Safe wrapper over platform mapping object with constructors and `MappedRegion` implementation.
- **Important symbols/config:**
  - `MemoryMapping { mapping: PlatformMapping }`
  - Constructors: `from_safe_descriptor`, `from_offset`
  - `as_mesa_mapping()` returning pointer+size as `u64`
  - `unsafe impl MappedRegion for MemoryMapping`
- **Dependencies:** `crate::sys::platform::MemoryMapping`, `OwnedDescriptor`, `MesaResult`, `MesaMapping`, `MappedRegion`.
- **Integration role:** Bridge between OS mapping backend and crate-wide memory region interface used by sync/data-path code.
- **Risks:**
  - Raw address exposure (`addr as *mut u8`) depends on backend validity/lifetime.
  - Pointer-to-`u64` conversion assumes representability (fine on common targets, but ABI-sensitive).
- **Study notes:** Inspect platform mapping implementation for unmap/drop semantics and alignment guarantees.

### `sources/graphics/mesa/src/util/rust/meson.build`
- **Purpose:** Meson build definition for static Rust utility library and dependency wiring.
- **Important symbols/config:**
  - Core deps: `cfg-if`, `thiserror`, `remain`, `zerocopy`
  - Conditional `rustix` on supported hosts (`linux`, `windows`, `darwin`, `macos`)
  - Builds `static_library('mesa3d_util', 'lib.rs', rust_abi: 'rust', hidden visibility)`
- **Dependencies:** Meson fallback subprojects (`*-rs`) for crates.
- **Integration role:** Ensures crate compiles as Mesa static Rust utility component with platform-gated deps.
- **Risks:**
  - Host-system gating may diverge from actual code paths if new platforms are added.
  - `rust_abi: 'rust'` implies Rust-internal ABI, not C FFI boundary.
- **Study notes:** Verify fallback subproject versions align with code usage (e.g., `thiserror` v2 APIs).

### `sources/graphics/mesa/src/util/rust/shm.rs`
- **Purpose:** Shared memory wrapper and page-size rounding helper.
- **Important symbols/config:**
  - `SharedMemory(pub(crate) PlatformSharedMemory)`
  - `SharedMemory::new(debug_name, size)` uses `CString` + platform constructor
  - Descriptor trait impls: `AsRawDescriptor`, `IntoRawDescriptor`
  - `impl From<SharedMemory> for OwnedDescriptor` via unsafe `from_raw_descriptor`
  - `round_up_to_page_size(v)` using `checked_next_multiple_of(page_size()?)`
- **Dependencies:** `PlatformSharedMemory`, `page_size`, descriptor traits/types, `MesaError/MesaResult`.
- **Integration role:** Creates/export shared-memory handles for mapping and IPC workflows.
- **Risks:**
  - `CString::new` rejects embedded NUL in debug names.
  - Ownership transfer to `OwnedDescriptor` assumes single-consumer semantics.
  - Rounding can overflow; handled via explicit error path.
- **Study notes:** Confirm platform SHM naming/visibility semantics and descriptor inheritance behavior across process boundaries.

