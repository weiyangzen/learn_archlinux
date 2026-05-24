# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/session/sshforward/ssh_vtproto.pb.go

Source group: `group-033606-84f6c8781545`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `copy.go`
- **Purpose:** Implements bidirectional byte pumping between a local `io.ReadWriteCloser` (Unix socket/client connection) and a gRPC bidi stream used for SSH agent forwarding.
- **Important symbols/config:**
  - `type Stream { SendMsg; RecvMsg }`: minimal stream abstraction compatible with gRPC stream objects.
  - `Copy(ctx, conn, stream, closeStream)`: runs two goroutines via `errgroup.WithContext`.
  - Read side (`stream.RecvMsg` -> `conn.Write`) handles `io.EOF` as half-close and calls `CloseWrite` when supported.
  - Write side (`conn.Read` -> `stream.SendMsg`) uses fixed `32*1024` buffer chunks and optionally calls `closeStream` on EOF.
- **Dependencies:** `context`, `io`, `golang.org/x/sync/errgroup`, `github.com/pkg/errors`, and `BytesMessage` from protobuf.
- **Integration role:** Core transport bridge used by SSH forwarding server logic (`ssh.go`) for each accepted Unix socket connection.
- **Risks/edge cases:**
  - In `server.run`, `Copy` is started with `go` and its returned error is dropped; per-connection failures are silent.
  - `closeStream()` return value is ignored on EOF.
  - Reallocates 32KB buffer every read loop iteration (simple but may add alloc pressure).
- **Study notes:** Half-close semantics are intentional to support “client done sending but still reading” behavior in SSH agent streams.

### `ssh.go`
- **Purpose:** Creates and serves a local Unix SSH auth socket that forwards requests over BuildKit session gRPC to a remote SSH agent provider.
- **Important symbols/config:**
  - `DefaultID = "default"` and `KeySSHID = "buildkit.ssh.id"` metadata key.
  - `server.run`: accepts local socket connections, creates `SSHClient`, injects SSH ID into outgoing gRPC metadata, starts `Copy(...)`.
  - `SocketOpt { ID, UID, GID, Mode }`: controls socket identity and permissions.
  - `MountSSHSocket(...)`: creates temp dir, socket, ownership/mode, starts background server, returns socket path + closer.
  - `CheckSSHID(...)`: unary probe for agent availability by ID.
- **Dependencies:** `net`, `os`, `filepath`, BuildKit `session.Caller`, gRPC metadata, `errgroup`, and local protobuf/gRPC client stubs.
- **Integration role:** Entry point consumed by BuildKit session/mount flow to expose SSH forwarding into build containers via `SSH_AUTH_SOCK`.
- **Risks/edge cases:**
  - Accept loop returns listener errors directly; run goroutine exits on fatal accept error.
  - `context.TODO()` is used for `Listen`; cancellation does not gate socket creation.
  - Closer removes `sockPath` (file) while startup cleanup removes temp dir; lifecycle correctness depends on external cleanup conventions.
- **Study notes:** Metadata-based SSH ID routing is the key control plane piece; actual data plane is the `Copy` bridge.

### `ssh.pb.go`
- **Purpose:** Generated protobuf message/types and descriptor metadata for `ssh.proto`.
- **Important symbols/config:**
  - Messages: `BytesMessage{Data []byte}`, `CheckAgentRequest{ID string}`, `CheckAgentResponse{}`.
  - File descriptor includes service schema for `SSH` with unary `CheckAgent` and bidi `ForwardAgent`.
  - Version guards (`protoimpl.EnforceVersion`) lock generator/runtime compatibility.
- **Dependencies:** `google.golang.org/protobuf` runtime/reflection packages; `unsafe` and `sync` for descriptor handling.
- **Integration role:** Canonical wire-model definitions used by both runtime code (`copy.go`, `ssh.go`) and gRPC stubs.
- **Risks/edge cases:** Generated file; manual edits are unsafe and will be overwritten.
- **Study notes:** The raw descriptor confirms service namespace `moby.sshforward.v1` and method signatures.

### `ssh.proto`
- **Purpose:** Source-of-truth interface contract for SSH forwarding RPC API.
- **Important symbols/config:**
  - Service `SSH`:
    - `CheckAgent(CheckAgentRequest) returns (CheckAgentResponse)`
    - `ForwardAgent(stream BytesMessage) returns (stream BytesMessage)`
  - `option go_package = "github.com/moby/buildkit/session/sshforward"`.
- **Dependencies:** Protocol Buffers v3 syntax; consumed by `protoc` + Go/grpc generators.
- **Integration role:** Defines control-plane probe (`CheckAgent`) and data-plane streaming tunnel (`ForwardAgent`).
- **Risks/edge cases:** Field naming uses `ID` (capitalized) in proto; generated Go matches but style differs from typical lower_snake proto fields.
- **Study notes:** Any protocol change here requires regenerating all `*.pb.go`/`*_grpc.pb.go`/`*_vtproto.pb.go` artifacts.

### `ssh_grpc.pb.go`
- **Purpose:** Generated gRPC client/server bindings for `SSH` service, including method constants and service descriptor.
- **Important symbols/config:**
  - Client interface: `CheckAgent`, `ForwardAgent`.
  - Server interface: `SSHServer` with `UnimplementedSSHServer` for forward compatibility.
  - Method constants: `SSH_CheckAgent_FullMethodName`, `SSH_ForwardAgent_FullMethodName`.
  - Uses gRPC generics stream types (`grpc.BidiStreamingClient/Server[BytesMessage, BytesMessage]`).
- **Dependencies:** `google.golang.org/grpc` plus `codes/status` packages.
- **Integration role:** `ssh.go` uses `NewSSHClient(c.Conn())` and `ForwardAgent`/`CheckAgent` from this file.
- **Risks/edge cases:**
  - Comment typo (`pancis`) is harmless but indicates generated-text quirks.
  - Compatibility tied to gRPC-Go v1.64.0+ (`SupportPackageIsVersion9`).
- **Study notes:** Includes type aliases for backward compatibility with pre-generics stream names.

### `ssh_vtproto.pb.go`
- **Purpose:** Generated high-performance protobuf helpers (vtprotobuf) for clone/equality/marshal/unmarshal/size operations.
- **Important symbols/config:**
  - Per-message fast paths: `CloneVT`, `EqualVT`, `MarshalVT`, `MarshalToSizedBufferVT`, `SizeVT`, `UnmarshalVT`.
  - Uses `github.com/planetscale/vtprotobuf/protohelpers` for varint and skip logic.
- **Dependencies:** vtprotobuf helper package plus standard protobuf runtime interfaces.
- **Integration role:** Performance-oriented serialization path potentially used by BuildKit internals when vtproto methods are called.
- **Risks/edge cases:**
  - Generated code uses `string(this.Data)` for byte-slice equality, which is correct but converts allocations/semantics to string comparison behavior.
  - As generated code, hand edits are not durable.
- **Study notes:** `UnmarshalVT` for `BytesMessage` reuses slice capacity (`append(m.Data[:0], ...)`), reducing allocations across repeated decode cycles.

