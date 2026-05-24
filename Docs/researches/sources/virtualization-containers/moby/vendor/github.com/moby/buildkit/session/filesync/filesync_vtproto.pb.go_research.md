# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/filesync/filesync_vtproto.pb.go

Source group: `group-033603-fc8dc8000ca0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/filesync/diffcopy.go`
- **Purpose:** Core stream transfer helpers for `diffcopy`: wraps gRPC streams as `io.WriteCloser`, receives fsutil packet streams into a destination, and handles reverse file-send writes.
- **Important symbols/config:**
  - `Stream` interface abstracts `grpc.ClientStream`-like behavior.
  - `newStreamWriter` + `streamWriterCloser.Write`: sends `BytesMessage` chunks, hard-splits at `3 MiB` to stay below gRPC default `4 MiB` message limit.
  - `streamWriterCloser.Close`: `CloseSend` then blocks on `RecvMsg` until EOF for completion sync.
  - `recvDiffCopy`: calls `fsutil.Receive` with `ReceiveOpt` (`NotifyHashed`, `ContentHasher`, `ProgressCb`, `Filter`, `Differ`, `MetadataOnly`).
  - `syncTargetDiffCopy`: mkdir + `fsutil.Receive` merge mode; rewrites uid/gid to current process user/group.
  - `writeTargetFile`: drains `BytesMessage` stream and writes payload bytes to provided writer.
- **Dependencies:** `grpc`, `fsutil`, `fstypes`, `bklog`, `pkg/errors`, stdlib `bufio/io/os/time/context`.
- **Integration role:** Runtime transfer engine used by higher-level API in `filesync.go` for both client->server sync and server->client file output.
- **Risks:**
  - Recursive chunk-splitting in `Write` is safe but could be stack-inefficient for extremely large slices.
  - `syncTargetDiffCopy` force-overwrites uid/gid metadata; may surprise callers expecting preserved ownership.
  - Close/EOF handshake assumes peer behavior is correct; mismatched stream lifecycle can stall.
- **Study notes:** `mapFunc` parameter in `recvDiffCopy` is currently unused here; check callers for intended filtering semantics drift.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/filesync/diffcopy_unix.go`
- **Purpose:** Unix build variant for sending diffcopy content.
- **Important symbols/config:** `sendDiffCopy(stream, fs, progress)` directly calls `fsutil.Send`.
- **Dependencies:** `fsutil`, `pkg/errors`.
- **Integration role:** Selected via `//go:build !windows`; pairs with shared receive/write logic.
- **Risks:** Minimal wrapper; behavior entirely delegated to `fsutil.Send`.
- **Study notes:** Good baseline for comparing Windows privilege adjustments.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/filesync/diffcopy_windows.go`
- **Purpose:** Windows-specific send path with privilege elevation needed for metadata file copying.
- **Important symbols/config:**
  - Enables `winio.SeBackupPrivilege` before `fsutil.Send`, disables afterward.
  - Contains TODO questioning exploitability/safety.
- **Dependencies:** `github.com/Microsoft/go-winio`, `fsutil`, `pkg/errors`.
- **Integration role:** Windows build target for same `sendDiffCopy` API.
- **Risks:**
  - Process-wide privilege toggle can affect concurrent operations in same process scope.
  - Explicit TODO indicates unresolved security review concern.
- **Study notes:** Audit whether privilege window can be narrowed to thread-local or shorter critical section.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/filesync/filesync.go`
- **Purpose:** Main protocol orchestration for session-based filesystem sync in both directions (`FileSync` and `FileSend` services).
- **Important symbols/config:**
  - Metadata keys: `include-patterns`, `exclude-patterns`, `followpaths`, `dir-name`, `buildkit-attachable-exporter-id`, `exporter-md-*`.
  - `fsSyncProvider`: server-side local-dir exporter; `handle` negotiates protocol, decodes metadata, filters FS (`fsutil.NewFilterFS`), sends via protocol `sendFn`.
  - `supportedProtocols`: currently only `"diffcopy"` despite code paths referencing `"tarstream"`.
  - `FSSendRequestOpt`: caller controls filters, destination, cache updater, differ, metadata-only behavior.
  - `FSSync`: client-side entry; negotiates supported protocol via session capability checks; sets outgoing metadata; invokes protocol `recvFn`.
  - `SyncTarget`: reverse direction sink keyed by exporter id; supports directory targets (`syncTargetDiffCopy`) or custom writer factories (`FileOutputFunc`).
  - `CopyToCaller`/`CopyFileWriter`: server->client transfer helpers through `FileSend.DiffCopy`.
  - `encodeOpts`/`decodeOpts` + `encodeStringForHeader`: escapes non-ASCII header values and marks via `-encoded` side key.
- **Dependencies:** BuildKit `session`, `bklog`; `grpc` metadata/status/codes; `fsutil` + `fstypes`; stdlib context/url/strconv/strings/unicode/io/os.
- **Integration role:** API/control plane connecting session negotiation, grpc metadata options, fs filters, and low-level diffcopy transfer helpers.
- **Risks:**
  - `fsSyncProvider` stores one-shot `p` and `doneCh` on struct fields, then nils them; concurrent stream handling could race if reused without external serialization.
  - Protocol table mismatch risk: `TarStream` RPC handler exists, but no `supportedProtocols` entry; handler will return invalid protocol.
  - Header encoding only triggers on non-ASCII (not reserved ASCII); relies on decode contract and may miss edge cases with special characters.
  - Metadata overwrite only logs warnings; caller collisions can silently alter target selection or exporter metadata.
- **Study notes:** Confirm whether `TarStream` is intentionally disabled or stale; concurrency expectations around `SetNextProgressCallback` should be documented/tested.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/filesync/filesync.pb.go`
- **Purpose:** Generated protobuf message/file descriptor code for `filesync.proto`.
- **Important symbols/config:**
  - Message: `BytesMessage { bytes data = 1 }`.
  - File descriptor constants include both services (`FileSync`, `FileSend`) and method type bindings.
  - Generated with `protoc-gen-go v1.36.11`, `protoc v3.11.4`.
- **Dependencies:** protobuf runtime (`protoimpl`, `protoreflect`), `fsutil/types.Packet`.
- **Integration role:** Serialization/deserialization and descriptor metadata consumed by grpc layer and vtproto extensions.
- **Risks:** Generated artifact; manual edits will be lost/regenerated.
- **Study notes:** Descriptor confirms `FileSync` uses `fsutil.types.Packet` streams, while `FileSend` uses `BytesMessage`.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/filesync/filesync.proto`
- **Purpose:** Source protobuf contract for filesync services.
- **Important symbols/config:**
  - Package: `moby.filesync.v1`, `go_package` set to BuildKit filesync path.
  - `FileSync` service: bidi `DiffCopy` and `TarStream` on `fsutil.types.Packet`.
  - `FileSend` service: bidi `DiffCopy` on `BytesMessage`.
  - `BytesMessage` raw byte chunk message.
- **Dependencies:** imports `github.com/tonistiigi/fsutil/types/wire.proto`.
- **Integration role:** Canonical IDL driving both generated Go protobuf and grpc stubs.
- **Risks:** Contract drift if runtime protocol table (`supportedProtocols`) does not include all declared RPCs.
- **Study notes:** `TarStream` exists at contract level but appears inactive in runtime selection logic.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/filesync/filesync_grpc.pb.go`
- **Purpose:** Generated grpc client/server stubs for `FileSync` and `FileSend`.
- **Important symbols/config:**
  - Full method names constants (`/moby.filesync.v1.FileSync/...`, `/moby.filesync.v1.FileSend/DiffCopy`).
  - Generic typed streaming APIs (`grpc.BidiStreamingClient/Server[...]`).
  - Registration helpers (`RegisterFileSyncServer`, `RegisterFileSendServer`) include embedded-by-value safety checks.
  - Compatibility assertion requires gRPC-Go v1.64.0+.
- **Dependencies:** `google.golang.org/grpc`, `codes/status`, `fsutil/types.Packet`, local `BytesMessage`.
- **Integration role:** Transport glue used by `filesync.go` to open streams and register attachables.
- **Risks:** Generated code comments show typo (“pancis”); harmless but indicates template text quality, not logic issues.
- **Study notes:** Backward-compatibility type aliases preserve old non-generic stream names.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/filesync/filesync_vtproto.pb.go`
- **Purpose:** Generated vtprotobuf fast-path methods for `BytesMessage` (clone/equal/marshal/unmarshal/size).
- **Important symbols/config:**
  - Methods: `CloneVT`, `EqualVT`, `MarshalVT`, `MarshalToSizedBufferVT`, `SizeVT`, `UnmarshalVT`.
  - Uses `protohelpers` for varint encoding/skip/error helpers.
- **Dependencies:** `github.com/planetscale/vtprotobuf/protohelpers`, protobuf runtime.
- **Integration role:** Performance optimization path for protobuf operations on `BytesMessage` in high-throughput streaming.
- **Risks:**
  - Equality compares `string(this.Data)`/`string(that.Data)`; idiomatic in generated code but converts bytes to strings.
  - As generated code, hand edits are non-persistent.
- **Study notes:** `UnmarshalVT` reuses backing slice via `append(m.Data[:0], ...)`, reducing allocations during repeated reads.

