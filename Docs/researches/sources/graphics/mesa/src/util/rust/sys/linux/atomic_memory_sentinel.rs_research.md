# Research: sources/graphics/mesa/src/util/rust/sys/linux/atomic_memory_sentinel.rs

Source group: `group-021787-df15b952b79e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/util/rust/sys/linux/atomic_memory_sentinel.rs`

- **Purpose:** Thin Linux futex wrappers for blocking/waking across domains using `AtomicU32` values.
- **Important symbols/config:**
  - `wait_bitset(atomic_val, val, bitset)`: waits with `futex::wait_bitset`.
  - `wake_bitset(atomic_val, val, bitset)`: wakes selected waiters; negative `val` maps to `i32::MAX as u32`.
  - `wake_all(atomic_val)`: uses `futex::wake(..., u32::MAX)` to wake all.
  - All calls use `futex::Flags::PRIVATE`.
  - `bitset` is forced non-zero via `NonZeroU32`, defaulting to `1`.
- **Dependencies:** `rustix::thread::futex`, `std::sync::atomic::AtomicU32`, `NonZeroU32`.
- **Integration role:** Provides a low-level wait/notify primitive likely used by shared-memory or lock-free coordination code in this Linux backend.
- **Risks:** Errors from futex ops are intentionally ignored, so interruption/value-race paths are silent; acceptable for expected wake races but can hide real failure modes.
- **Study notes:** Confirm call sites enforce correct atomic memory ordering around these waits/wakes; this file only handles syscall surface, not ordering semantics.

## `sources/graphics/mesa/src/util/rust/sys/linux/descriptor.rs`

- **Purpose:** Linux descriptor ownership/interop layer that normalizes raw FD handling and infers descriptor capabilities/types.
- **Important symbols/config:**
  - `OwnedDescriptor { owned: OwnedFd }` with `try_clone`.
  - `determine_type()`:
    - Detects eventfd via `/proc/self/fd/<n>` symlink prefix `anon_inode:[eventfd]`.
    - If seekable, returns `DescriptorType::Memory(size, handle_type)`.
    - If non-seekable and `WRONLY`, returns `DescriptorType::WritePipe`.
  - `determine_map_access_mode()`:
    - Maps `OFlags::ACCMODE` to `MESA_MAP_ACCESS_*`.
    - Removes write access if `SealFlags::WRITE` or `FUTURE_WRITE`.
    - Treats `EINVAL` from `fcntl_get_seals` as “no sealing support”.
  - `get_memory_handle_type()` infers DMABUF vs SHM from symlink prefixes (`/dmabuf:`, `/memfd:`), defaults to SHM.
  - Trait impls bridge `OwnedDescriptor` and `File` with crate descriptor traits.
- **Dependencies:** `rustix::fs` (`fcntl_getfl`, `fcntl_get_seals`, `seek`, flags), `/proc/self/fd`, crate descriptor traits/constants/types.
- **Integration role:** Central adapter between platform FDs and Mesa’s portable handle/type/access model.
- **Risks:** Heuristic `/proc/self/fd` string matching is kernel/path-format dependent; defaulting unknown memory to SHM may misclassify; converting seek size to `u32` rejects larger objects.
- **Study notes:** Inspect `DescriptorType` consumers to verify assumptions around size truncation and SHM default fallback.

## `sources/graphics/mesa/src/util/rust/sys/linux/event.rs`

- **Purpose:** Event signaling primitive built on Linux `eventfd`.
- **Important symbols/config:**
  - `Event::new()` creates `eventfd(0, EventfdFlags::empty())`.
  - `signal()` writes `1u64` to increment counter.
  - `wait()` reads `u64` to consume signal/counter.
  - `try_clone()` duplicates underlying descriptor.
  - `TryFrom<MesaHandle>` validates `MESA_HANDLE_TYPE_SIGNAL_EVENT_FD`.
  - `From<Event> for MesaHandle` exports handle type.
- **Dependencies:** `rustix::event::eventfd`, `rustix::io::{read, write}`, crate `MesaHandle`/error/types.
- **Integration role:** Handle-serializable synchronization object for cross-component signaling.
- **Risks:** `wait()` reads into a temporary byte array literal pattern; functionally fine but unusual style may reduce readability; no nonblocking/timeout behavior here.
- **Study notes:** Check whether higher layers rely on eventfd counter semantics (coalesced signals) vs single-shot signaling.

## `sources/graphics/mesa/src/util/rust/sys/linux/memory_mapping.rs`

- **Purpose:** RAII wrapper for shared `mmap` regions tied to an `OwnedDescriptor`.
- **Important symbols/config:**
  - `MemoryMapping { addr: *mut c_void, size }`.
  - `Drop` always calls `munmap(addr, size).unwrap()`.
  - `do_mmap(descriptor, offset, size, map_info)` maps `MESA_MAP_ACCESS_*` to `ProtFlags`.
  - `from_safe_descriptor(descriptor, size, map_info)` maps from offset 0.
  - `from_offset(descriptor, offset, size)` always RW maps.
  - Uses `MapFlags::SHARED`.
- **Dependencies:** `rustix::mm::{mmap, munmap}`, crate mapping flags/error/result types.
- **Integration role:** Core memory-map mechanism for shared memory / FD-backed buffers in Linux backend.
- **Risks:** `munmap(...).unwrap()` can panic during drop; `offset.try_into().unwrap()` can panic on conversion failure; `unsafe impl Send/Sync` delegates thread-safety entirely to callers.
- **Study notes:** Worth auditing whether panic-on-drop is acceptable in this crate’s reliability model.

## `sources/graphics/mesa/src/util/rust/sys/linux/mod.rs`

- **Purpose:** Linux sys module wiring and exports.
- **Important symbols/config:**
  - Declares submodules: `atomic_memory_sentinel`, `descriptor`, `event`, `memory_mapping`, `pipe`, `shm`, `tube`, `wait_context`.
  - Re-exports `MemoryMapping`, `SharedMemory`, and `page_size`.
- **Dependencies:** Internal module graph only.
- **Integration role:** Entry point for Linux-specific implementation surface consumed by higher-level portable code.
- **Risks:** Minimal; mostly organizational.
- **Study notes:** Re-export choices indicate primary public Linux primitives expected by callers.

## `sources/graphics/mesa/src/util/rust/sys/linux/pipe.rs`

- **Purpose:** Typed wrappers around Unix pipe endpoints for read/write and descriptor interop.
- **Important symbols/config:**
  - `create_pipe()` returns `(ReadPipe, WritePipe)` from `rustix::pipe::pipe()`.
  - `ReadPipe::read(&mut [u8]) -> MesaResult<usize>`.
  - `WritePipe::new(RawDescriptor)` takes ownership via unsafe `from_raw_descriptor`.
  - `WritePipe::write(&[u8]) -> MesaResult<usize>`.
  - Trait impls: `AsBorrowedDescriptor` for both ends, `AsRawDescriptor` for `WritePipe`.
- **Dependencies:** `rustix::io::{read, write}`, `rustix::pipe::pipe`, crate descriptor traits/types.
- **Integration role:** Simple IPC/dataflow primitive, likely used for wakeups, signaling, or byte-stream transport.
- **Risks:** `WritePipe::new` assumes valid ownership contract; misuse can cause double-close/invalid FD lifetime bugs.
- **Study notes:** Check where raw descriptors enter this API and whether ownership provenance is guaranteed.

## `sources/graphics/mesa/src/util/rust/sys/linux/shm.rs`

- **Purpose:** Shared memory creation via Linux `memfd`, with tracked logical size and descriptor conversion.
- **Important symbols/config:**
  - `SharedMemory { fd: OwnedFd, size: u64 }`.
  - `SharedMemory::new(debug_name, size)`:
    - `memfd_create(..., CLOEXEC | ALLOW_SEALING)`.
    - `ftruncate` to requested size.
  - `size()` returns cached size field.
  - Trait impls for raw descriptor extraction/ownership transfer.
  - `page_size()` returns `rustix::param::page_size()`.
- **Dependencies:** `rustix::fs::{memfd_create, ftruncate, MemfdFlags}`, crate descriptor traits/types.
- **Integration role:** Primary allocator/backend for FD-backed shared memory objects.
- **Risks:** Cached `size` may diverge from true FD size if mutated elsewhere (noted in comments); no sealing policy applied here despite allowing it.
- **Study notes:** Review where seals are applied and whether size synchronization matters for mappings.

## `sources/graphics/mesa/src/util/rust/sys/linux/tube.rs`

- **Purpose:** Unix-domain socket transport abstraction supporting opaque payloads plus FD passing (`SCM_RIGHTS`).
- **Important symbols/config:**
  - `Tube { socket: OwnedDescriptor }`, `Listener { socket: OwnedDescriptor }`.
  - `Tube::new(path, kind)`:
    - `TubeType::Packet` -> `SEQPACKET`.
    - `TubeType::Stream` -> `STREAM` with `CLOEXEC`.
    - Connects to Unix socket path.
  - `send(data, descriptors)` builds ancillary buffer and sends `ScmRights`.
  - `receive(buf)` reads payload + drains ancillary messages into `Vec<OwnedDescriptor>`.
  - `MAX_IDENTIFIERS = 28` caps FD-passing cmsg space.
  - `Listener::bind(path)` creates `SEQPACKET`, binds/listens backlog 128, sets `NONBLOCK`.
  - `accept()` wraps accepted fd as `Tube`.
- **Dependencies:** `rustix::net` socket/recvmsg/sendmsg APIs, ancillary message types, `rustix::fs::fcntl_setfl`.
- **Integration role:** High-value IPC channel for message + resource transfer between processes/components.
- **Risks:** `receive` rejects any ancillary message type other than `ScmRights` with `Unsupported`; truncation/overflow behavior for >28 FDs depends on kernel/msg handling; differing socket flags between Packet/Stream paths may be intentional but should be validated.
- **Study notes:** Examine protocol-level framing expectations and whether stream mode callers handle partial/message boundary behavior correctly.

## `sources/graphics/mesa/src/util/rust/sys/linux/wait_context.rs`

- **Purpose:** Epoll-based wait multiplexer returning normalized `WaitEvent` records.
- **Important symbols/config:**
  - `WaitContext { epoll_ctx: OwnedFd }`.
  - `new()` uses `epoll::create(CreateFlags::CLOEXEC)`.
  - `add(connection_id, descriptor)` registers `EventFlags::IN` with user data `u64`.
  - `wait(timeout)`:
    - Allocates fixed array `[Event; WAIT_CONTEXT_MAX]`.
    - Converts `WaitTimeout` to optional `Timespec`.
    - Retries on `Errno::INTR`.
    - Maps epoll events to `{ connection_id, readable, hung_up }`.
  - `delete(descriptor)` unregisters fd.
- **Dependencies:** `rustix::event::epoll`, crate `WaitEvent`, `WaitTimeout`, `WAIT_CONTEXT_MAX`.
- **Integration role:** Readiness polling backbone for descriptors managed by this Linux subsystem.
- **Risks:** Only `IN` and `HUP` are surfaced; other epoll flags (errors, priority, etc.) are ignored; fixed buffer size limits per-wait batch to `WAIT_CONTEXT_MAX`.
- **Study notes:** Validate whether omitted flags are handled elsewhere or intentionally excluded by higher-level event model.

