# Research: sources/graphics/mesa/src/virtio/protocols/ipc/kumquat_stream.rs

Source group: `group-021801-bc25499511ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/virtio/protocols/ipc/kumquat_stream.rs`

**Purpose**
- Implements `KumquatStream`, a bounded IPC transport adapter over `Tube` for Kumquat GPU protocol messages.
- Encodes outbound protocol writes and decodes inbound byte streams + passed descriptors into typed `KumquatGpuProtocol` variants.

**Important symbols / configuration**
- `MAX_COMMAND_SIZE: usize = 4096`: fixed stack buffers for both read/write (`write_buffer`, `read_buffer`), which bounds single receive/send payload handling.
- `KumquatStream::write<T>`:
  - Accepts `KumquatGpuProtocolWrite<T>` and serializes via `Writer`.
  - Supports three paths: `Cmd`, `CmdWithHandle`, `CmdWithData`.
  - Sends optional `OwnedDescriptor` array through `Tube::send`.
- `KumquatStream::read`:
  - Calls `Tube::receive`, then iteratively parses using `Reader` and `kumquat_gpu_protocol_ctrl_hdr`.
  - Switches on `hdr.type_` constants (`KUMQUAT_GPU_PROTOCOL_*`) to build enum variants.
  - Reconstructs `MesaHandle` for descriptor-carrying messages; uses `MESA_HANDLE_TYPE_SIGNAL_EVENT_FD` for transfer host 3D commands.
  - Special-cases `bytes_read == 0` as `OkNoData`.
- `as_borrowed_descriptor` exposes underlying stream descriptor for polling/integration.

**Dependencies**
- Internal: `crate::protocols::kumquat_gpu_protocol::*` (protocol constants/structs/enums).
- Utilities: `mesa3d_util::{Tube, Reader, Writer, OwnedDescriptor, MesaHandle, MesaError, MesaResult, AsBorrowedDescriptor, MESA_HANDLE_TYPE_SIGNAL_EVENT_FD}`.
- Serialization traits: `zerocopy::{FromBytes, IntoBytes, Immutable}`.
- Std: `VecDeque`, `size_of`.

**Integration role**
- Serves as IPC boundary between virtio GPU control logic and lower-level transport.
- Centralizes protocol framing/parsing and descriptor pairing, so higher layers can consume typed `KumquatGpuProtocol` values instead of raw bytes/FDs.

**Risks / edge cases**
- Fixed 4 KiB buffer can reject or fail large payload scenarios; `SUBMIT_3D` explicitly returns `MesaError::Unsupported` for oversize/invalid layouts.
- Descriptor/message coupling is positional (`pop_front`); malformed ordering or missing descriptors maps to `Unsupported`.
- Unknown protocol types are hard-failed as `Unsupported`, which is safe but strict.
- For `SUBMIT_3D`, parsing assumes fence IDs precede command bytes and relies on remaining byte accounting; malformed counts can trigger errors.

**Study notes**
- Trace how `kumquat_gpu_protocol_ctrl_hdr.payload` is reused across “header-only” opcodes vs struct reads.
- Review producer side for `SUBMIT_3D` layout contract (fence IDs + blob) to confirm interoperability.
- Verify how `OkNoData` is interpreted by callers (idle poll vs stream closure semantics).


## FILE: `sources/graphics/mesa/src/virtio/protocols/ipc/mod.rs`

**Purpose**
- Module wiring for IPC protocol support in this directory.

**Important symbols / configuration**
- Declares `pub mod kumquat_stream;`.
- Re-exports `KumquatStream` with `pub use kumquat_stream::KumquatStream;` for simpler imports by parent modules.

**Dependencies**
- Depends only on sibling module `kumquat_stream`.

**Integration role**
- Acts as public module entry point so callers can import IPC stream functionality through `protocols::ipc::KumquatStream`.

**Risks / edge cases**
- Minimal; main risk is API surface coupling to `KumquatStream` name/location if refactors occur.

**Study notes**
- Check upstream call sites importing `protocols::ipc::KumquatStream` to map end-to-end flow from transport event loop into protocol handling.

