# Research: sources/virtualization-containers/containerd/vendor/k8s.io/cri-streaming/pkg/streaming/remotecommand/httpstream.go

Source group: `group-029398-d10f3b086fae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `attach.go`
- **Purpose:** Defines attach abstraction and HTTP entrypoint for container attach sessions (stdin/stdout/stderr/TTY resize bridging).
- **Important symbols/config:**
  - `type Attacher interface { AttachContainer(...) error }`: runtime-specific attach implementation hook.
  - `ServeAttach(...)`: creates protocol streams via `createStreams`, delegates to `Attacher`, writes stream status (`Success` or internal error).
- **Dependencies:** `createStreams`/`connectionContext` from same package; `k8s.io/streaming/pkg/runtime` for error handling; `net/http`, `context`, `io`, `time`.
- **Integration role:** Server-side glue between CRI streaming transport layer (SPDY/WebSocket channels) and container runtime attach logic.
- **Risks/edge cases:** Errors from `AttachContainer` are flattened to internal error status (no typed exit semantics unlike exec); status write depends on negotiated protocol writer.
- **Study notes:** Compare behavior with `ServeExec` for non-zero exit handling differences.

### `constants.go`
- **Purpose:** Central protocol/query/stream constants for remote exec/attach.
- **Important symbols/config:**
  - Query params: `ExecStdinParam`, `ExecStdoutParam`, `ExecStderrParam`, `ExecTTYParam`.
  - Stream header/type names: `StreamType*`.
  - Protocol versions: `StreamProtocolV1Name`..`V5Name`; default supported list currently `V4..V1`.
  - Exit signaling constants: `NonZeroExitCodeReason`, `ExitCodeCauseType`.
  - Channel IDs: `StreamStdIn=0`, `StdOut=1`, `StdErr=2`, `Err=3`, `Resize=4`, `Close=255`.
  - `DefaultStreamCreationTimeout = 30s`.
- **Dependencies:** `time`.
- **Integration role:** Shared contract between clients, protocol handlers, and status serialization.
- **Risks/edge cases:** `V5` constant exists but not in `SupportedStreamingProtocols` here; mismatches can cause capability confusion if callers assume V5 support.
- **Study notes:** Track where `SupportedStreamingProtocols` is consumed to confirm intentional exclusion of V5.

### `doc.go`
- **Purpose:** Package doc declaration for `remotecommand`.
- **Important symbols/config:** None beyond package-level description.
- **Dependencies:** None.
- **Integration role:** Signals scope: exec/attach helpers for pods.
- **Risks/edge cases:** None.
- **Study notes:** Minimal; real behavior lives in transport/protocol files.

### `exec.go`
- **Purpose:** Defines exec abstraction and HTTP entrypoint for command execution in containers.
- **Important symbols/config:**
  - `type Executor interface { ExecInContainer(...) error }`.
  - `ServeExec(...)`: stream setup + delegation + structured status reporting.
  - Non-zero exit handling via `utilexec.ExitError` -> `Failure` status with `NonZeroExitCodeReason` and exit code cause.
- **Dependencies:** same-package stream creation/status types; `k8s.io/utils/exec` for typed exit detection; `runtime` for internal errors.
- **Integration role:** Converts runtime process results into remotecommand protocol-compliant status stream semantics.
- **Risks/edge cases:** Passes timeout `0` to `ExecInContainer` in this path; behavior depends on downstream runtime interpretation. Non-`ExitError` failures become generic internal errors.
- **Study notes:** Exit-code propagation is key interoperability point for kubectl/clients parsing remote exec failures.

### `httpstream.go`
- **Purpose:** Core SPDY/httpstream negotiation, stream collection, protocol-version handling, resize-event decoding, and status writer selection.
- **Important symbols/config:**
  - `Options` + `NewOptions(req)`: parses `input/output/error/tty`; enforces at least one stream; disables `stderr` when `tty=true`.
  - `connectionContext`: per-session streams + connection + status writer + resize channel.
  - `createStreams`: transport switch (WebSocket vs SPDY), optional resize goroutine.
  - `createHTTPStreamStreams`: handshake, upgrade, idle timeout, protocol handler dispatch, expected-stream counting, stream-creation timeout.
  - `protocolHandler` + `v1/v2/v3/v4` implementations:
    - v3/v4 support resize stream.
    - v4 uses JSON status (`v4WriteStatusFunc`), older versions mostly text (`v1WriteStatusFunc`).
    - v1 retains legacy `defer stream.Reset()` behavior and closes stdin after setup.
  - `handleResizeEvents`: JSON decodes `TerminalSize` until EOF/error or request context done.
- **Dependencies:** `k8s.io/streaming/pkg/httpstream`, `spdy`, `wsstream`, `runtime`, `klog`; stdlib `encoding/json`, `time`, etc.
- **Integration role:** Central session bootstrap layer used by both `ServeExec` and `ServeAttach`.
- **Risks/edge cases:**
  - Timeout waiting for streams returns server-side error but TODO notes weak client-facing reporting.
  - Multiple goroutines per stream to wait for reply enqueue; correctness depends on reply ordering guarantees.
  - Legacy v1 quirks preserved for compatibility can surprise maintainers.
  - `tty && stderr` silently coerces stderr off (logged only at V(4)).
- **Study notes:** Most protocol compatibility complexity is concentrated here; version-specific behavior should be regression-tested carefully.

### `resize.go`
- **Purpose:** Defines terminal resize payload model.
- **Important symbols/config:** `TerminalSize { Width uint16; Height uint16 }`.
- **Dependencies:** None.
- **Integration role:** Shared data type for resize stream decoding and runtime exec/attach resize channel.
- **Risks/edge cases:** `uint16` bounds may truncate very large dimensions (usually acceptable for terminal semantics).
- **Study notes:** Wire format in resize channel is JSON-decoded into this struct.

### `status.go`
- **Purpose:** Defines status/error payload model sent over remotecommand error stream and internal-error constructor.
- **Important symbols/config:**
  - Status constants: `Success`, `Failure`, `InternalError`.
  - `streamStatusError` wraps `streamStatus` and implements `error`.
  - `newInternalError(err)` builds failure with HTTP 500 code.
  - `streamStatus`, `streamStatusDetails`, `streamStatusCause` JSON schema (cause `Type` serialized as `reason`).
- **Dependencies:** `fmt`, `net/http`.
- **Integration role:** Shared status schema consumed by v1/v4 status writer functions and exec/attach handlers.
- **Risks/edge cases:** Mixed text-vs-JSON status transport by protocol version means clients must decode conditionally.
- **Study notes:** Cause field naming intentionally mirrors `metav1.StatusCause` wire shape.

### `websocket.go`
- **Purpose:** WebSocket transport path for remotecommand sessions, including channel mapping and protocol-specific status encoding.
- **Important symbols/config:**
  - Channel indices (`stdinChannel`..`resizeChannel`) aligned with remotecommand stream IDs.
  - Protocol names: pre-v4 and `v4.*` binary/base64 WebSocket subprotocols.
  - `createChannels(opts)`: always provisions 5 channels; error channel always writable; resize channel read-enabled.
  - `createWebSocketStreams(...)`: builds `wsstream.Conn`, negotiates protocol, sends empty initial frame on first writable channel, builds `connectionContext`, chooses status writer (`v4` JSON vs legacy text).
- **Dependencies:** `k8s.io/streaming/pkg/httpstream/wsstream`, `k8s.io/cri-streaming/pkg/streaming/internal/httpresponse`, `runtime`.
- **Integration role:** Alternative to SPDY path used by `createStreams` when request is WebSocket.
- **Risks/edge cases:**
  - Initial empty-frame readiness signal is transport-specific behavior that clients may implicitly depend on.
  - Base64 protocol variants increase compatibility surface and parsing complexity.
  - Resize channel is created regardless; actual usage depends on TTY/protocol/client behavior.
- **Study notes:** Compare with SPDY handlers for semantic parity; status format depends on negotiated subprotocol, not only operation type.

