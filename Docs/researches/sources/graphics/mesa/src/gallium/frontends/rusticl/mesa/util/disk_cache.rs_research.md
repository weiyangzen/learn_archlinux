# Research: sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/util/disk_cache.rs

Source group: `group-021205-e5a99ce7b8ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/util/disk_cache.rs](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/util/disk_cache.rs)
- **Purpose**: Rust RAII/FFI wrapper around Mesa `disk_cache` for binary blob caching (`put/get`) and deterministic key generation.
- **Important symbols/config**
  - `DiskCacheBorrowed { cache: NonNull<disk_cache> }`: non-owning handle; `unsafe impl Sync` based on Mesa thread-safety assumption.
  - `DiskCache { inner: DiskCacheBorrowed }`: owning wrapper that destroys cache in `Drop`.
  - `DiskCache::new(name, func_ptrs, flags)`: builds cache ID by hashing function identifiers with BLAKE3, then calls `disk_cache_create`.
  - `DiskCacheEntry<'a>`: wraps returned bytes and frees with `libc free` on drop.
- **Dependencies**
  - `mesa_rust_gen::*` (FFI types/functions: `disk_cache_*`, BLAKE3 helpers, hex conversion).
  - `libc_rust_gen::free` for entry deallocation.
- **Integration role**: Bridges Rusticl frontend components to Mesa’s shared on-disk shader/object cache, including driver/function-pointer fingerprinting for cache invalidation.
- **Risks**
  - Correctness depends on allocator contract: `disk_cache_get` output must be compatible with `free`.
  - `get` exposes mutable bytes (`&mut [u8]`), so accidental mutation of retrieved data is possible.
  - Thread-safety relies on external C guarantees (`unsafe impl Sync`).
- **Study notes**
  - Verify C-side ownership contract for `disk_cache_get` and expected deallocator.
  - Check where `flags` and `func_ptrs` are sourced to understand cache namespace/versioning strategy.

### [sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/util/queue.rs](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/util/queue.rs)
- **Purpose**: Safe-ish Rust abstraction for Mesa `util_queue` to run Rust closures as async jobs, with optional fence-based synchronization.
- **Important symbols/config**
  - `Queue { inner: Pin<Box<UnsafeCell<util_queue>>> }`: pinned because C queue state is mutable and shared across FFI calls.
  - `Queue::new(name, max_jobs, num_threads)`: initializes worker queue (`name` documented as truncated to 14 bytes).
  - `add_job` / `add_job_sync`: enqueue closure; sync variant returns `Fence`.
  - `Fence { inner: Pin<Box<UnsafeCell<util_queue_fence>>> }`: waits in `Drop` before destroy to avoid UAF.
  - `exec_rust_job<F>`: C callback trampoline invoking boxed Rust closure.
- **Dependencies**
  - `mesa_rust_gen` queue/fence APIs: `util_queue_*`, `util_queue_fence_*`.
  - Rust `Pin`, `UnsafeCell`, C ABI callback interop.
- **Integration role**: Core concurrency bridge letting Rusticl schedule work onto Mesa’s native threaded queue infrastructure while preserving Mesa-side synchronization primitives.
- **Risks**
  - Closure allocation lifecycle is delicate: `Box::into_raw(Box::new(func))` is passed into C; ownership reclamation must be guaranteed (audit `util_queue_add_job` callback/cleanup behavior).
  - `Fence::drop` blocks unconditionally on `wait()`, so misuse can cause hard blocking/deadlock patterns.
  - Safety depends on strict queue/fence lifetime ordering across threads and FFI boundaries.
- **Study notes**
  - Confirm who frees per-job `data` pointer (trampoline vs C cleanup callback).
  - Inspect call sites for `add_job_sync` waits inside worker contexts (potential self-deadlock scenarios).

### [sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/util/vm.rs](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/frontends/rusticl/mesa/util/vm.rs)
- **Purpose**: Minimal Rust wrapper for Mesa virtual address heap allocator (`util_vma_heap`) with allocate/free lifecycle.
- **Important symbols/config**
  - `VM { vm: Pin<Box<util_vma_heap>> }`: pinned because `util_vma_heap` is self-referential (linked-list internals).
  - `VM::new(start, size)`: initializes heap region.
  - `alloc(size, alignment) -> Option<NonZeroU64>`: converts `0` failure sentinel to `None`.
  - `free(address, size)`: explicit deallocation API.
- **Dependencies**
  - `mesa_rust_gen::*` (`util_vma_heap_init/alloc/free/finish`).
  - Rust `NonZeroU64` for non-zero invariants.
- **Integration role**: Supplies Rusticl-side management of GPU/VM address ranges using Mesa’s common VMA allocator.
- **Risks**
  - Manual `free(address, size)` is error-prone (mismatched size, double free, forgotten free); TODO notes this and suggests RAII allocation objects.
  - `unsafe impl Send` assumes C heap structure remains thread-safe under actual usage patterns.
- **Study notes**
  - Follow TODO: evaluate RAII allocation token design to enforce safe free semantics.
  - Audit callers for allocator discipline (alignment rules, free pairing, concurrency model).

