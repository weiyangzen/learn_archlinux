# Research: sources/virtualization-containers/podman/pkg/systemd/notifyproxy/notifyproxy_test.go

Source group: `group-034782-6b0a93a36b73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/systemd/notifyproxy/notifyproxy.go`

**Purpose**
Implements a Unix-domain datagram (`unixgram`) proxy for systemd-style `NOTIFY_SOCKET` messages, mainly to wait for `READY=1` from a containerized process and optionally fail early if the container exits first.

**Important symbols / configuration**
- Constants mirror systemd protocol constraints:
  - `_notifyRcvbufSize` (8 MiB receive buffer)
  - `_notifyBufferMax` (4096 payload bytes)
  - `_notifyFdMax` (768 FDs in ancillary data)
  - `_notifyBarrierMsg` (`BARRIER=1`)
  - `_notifyRdyMsg` (`daemon.SdNotifyReady`, i.e. ready token)
- `SendMessage(socketPath, message)`:
  - Sends raw datagram to explicit socket path or `$NOTIFY_SOCKET`.
  - No-op if neither is provided.
- `NotifyProxy`:
  - Holds `UnixConn`, socket path, optional `Container`, and `errorChan` / `readyChan`.
- `New(tmpDir)`:
  - Creates temp filename, unlinks it, binds `ListenUnixgram`, sets read buffer, starts async listener immediately (race-avoidance before container start).
- `listen()` goroutine:
  - Reads payload + OOB control messages via `ReadMsgUnix`.
  - Parses lines for `READY=1` and `BARRIER=1`.
  - On barrier: parses SCM rights and closes passed FDs.
  - On ready: signals `readyChan`.
  - On read errors: pushes non-EOF to `errorChan`.
- `Container` interface:
  - `State() (define.ContainerStatus, error)`
  - `ID() string`
- `Wait()`:
  - Blocks until ready or error.
  - If container attached, polls `State()` every second; if no longer running, returns wrapped `ErrNoReadyMessage`.

**Dependencies**
- stdlib: `net`, `os`, `syscall`, `context`, `time`, `strings`, `io`, `errors`, `fmt`
- external:
  - `github.com/coreos/go-systemd/v22/daemon` (ready token constant)
  - `golang.org/x/sys/unix` (ancillary/control message handling)
  - `github.com/sirupsen/logrus` (error logging)
  - `go.podman.io/podman/v6/libpod/define` (container state enum)

**Integration role**
Bridges container startup signaling into a systemd-compatible readiness flow. It isolates protocol handling (including barrier FD cleanup) from higher-level libpod/container lifecycle code, while avoiding circular dependency through a small `Container` interface.

**Risks / edge cases**
- `errorChan` and `readyChan` are buffered size 1; repeated errors from multiple goroutines could block producers after first unconsumed send.
- `ReadMsgUnix` OOB parsing uses full `oob` buffer instead of `oob[:oobn]`; could parse stale bytes depending on parser behavior.
- `Wait()` can block indefinitely when no ready/error and no container attached; intended reliance on external systemd timeout.
- Polling container state every second is simple but coarse and can delay failure detection up to ~1s.
- `listen()` logs EOF path as error text even though EOF branch is treated specially.

**Study notes**
- Key protocol behavior to review: systemd `sd_notify` barrier semantics and FD passing.
- Concurrency model: one listener goroutine + optional container watcher goroutine racing to signal wait result.
- Lifecycle expectation: call `Close()` to close socket and remove path after use.

---

### `sources/virtualization-containers/podman/pkg/systemd/notifyproxy/notifyproxy_test.go`

**Purpose**
Covers basic proxy lifecycle and readiness waiting behavior for non-Windows builds.

**Important symbols / scenarios**
- `sendMessage()` helper wraps `SendMessage()` and asserts success.
- `TestNotifyProxy`:
  - Verifies `New("")` creates socket path.
  - Verifies `Close()` removes socket file.
- `TestWaitAndClose`:
  - Starts `Wait()` in goroutine.
  - Sends non-ready payload and checks wait is still pending.
  - Sends payload containing `READY=1` plus extra line; expects `Wait()` to complete successfully.

**Dependencies**
- `testing`, `time`
- `github.com/coreos/go-systemd/v22/daemon` (ready constant)
- `github.com/stretchr/testify/require` (assertions)

**Integration role**
Acts as behavioral guardrail for the core contract: readiness is line-based, non-ready messages are ignored, and socket lifecycle is correct.

**Risks / coverage gaps**
- No tests for:
  - barrier message + FD cleanup path
  - container watcher path in `Wait()` (`AddContainer`, `ErrNoReadyMessage`)
  - error propagation from socket read failures
  - large/truncated/OOB-flagged messages
- Uses sleep-based timing (`250ms`) which can be flaky under heavy CI load.
- Does not assert behavior when `SendMessage` uses `$NOTIFY_SOCKET` fallback.

**Study notes**
- For deeper confidence, add deterministic synchronization (channels/hooks) around listener processing rather than sleep loops.
- High-value next tests: mocked `Container` state transitions and barrier ancillary data handling.

