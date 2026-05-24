# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/runhcs/container.go

Source group: `group-032923-7f989c0e2129`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/runhcs/container.go`

**Purpose**
- Defines core runtime-facing container state shape (`ContainerState`) and shared helpers for shim IPC result handling and VM shim pipe naming on Windows.

**Important symbols / configuration**
- `ContainerState`: OCI-adjacent state payload (version, id, pid, status, bundle/rootfs, created time, annotations, owner).
- `GetErrorFromPipe(pipe io.Reader, p *os.Process) error`:
  - Reads full pipe payload.
  - Treats exact `ShimSuccess` byte sequence as success.
  - On failure and non-nil process: kills and waits process, appends exit code context for empty error payload.
- `VMPipePath(hostUniqueID guid.GUID) string`:
  - Builds pipe name `runhcs-vm-<guid>` then routes through `SafePipePath(...)`.

**Dependencies**
- Stdlib: `bytes`, `errors`, `fmt`, `io`, `os`, `syscall`, `time`.
- External: `github.com/Microsoft/go-winio/pkg/guid`.
- Internal coupling: depends on `ShimSuccess` and `SafePipePath` from `util.go`.

**Integration role**
- Acts as shared glue between request/response shim transport and higher-level container/VM lifecycle operations.
- `GetErrorFromPipe` is the canonical success/failure decoder for pipe-based shim RPC style interactions.

**Risks / edge cases**
- `panic` on `p.Wait()` error in `GetErrorFromPipe`; this can crash callers instead of returning an error.
- Success check requires exact byte equality; protocol drift breaks compatibility.
- For non-empty shim error payload, process exit code context is not included.
- Windows-only behavior (`//go:build windows`) must be matched by callers/platform gates.

**Study notes**
- Verify where `ContainerState` is serialized/deserialized to ensure field expectations match OCI consumers.
- Trace all `GetErrorFromPipe` callers to evaluate whether panic behavior is acceptable or should be hardened.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/runhcs/util.go`

**Purpose**
- Provides common constants/utilities for safe Windows named pipe path construction and shim success sentinel bytes.

**Important symbols / configuration**
- `SafePipePrefix = \\.\pipe\ProtectedPrefix\Administrators\`
  - Uses Windows protected prefix namespace to reduce malicious pipe squatting.
- `ShimSuccess = []byte{0, 'O', 'K', 0}`
  - Protocol-level success token expected from shim responses.
- `SafePipePath(name string) string`
  - Returns prefixed path and escapes `name` with `url.PathEscape`.

**Dependencies**
- Stdlib: `net/url`.

**Integration role**
- Foundational utility for secure pipe naming across VM/container shim operations.
- Defines shared wire-level success contract consumed by `GetErrorFromPipe`.

**Risks / edge cases**
- `url.PathEscape` behavior must remain compatible with Windows pipe naming expectations.
- If peer shim does not emit the exact `ShimSuccess` byte pattern, all responses become errors.

**Study notes**
- Confirm all pipe producers/consumers in `runhcs` use identical success framing and escape conventions.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/runhcs/vm.go`

**Purpose**
- Defines VM shim request types and a helper to issue JSON-encoded VM operations over a named pipe.

**Important symbols / configuration**
- `type VMRequestOp string` with ops:
  - `OpCreateContainer = "create"`
  - `OpSyncNamespace = "sync"`
  - `OpUnmountContainer = "unmount"`
  - `OpUnmountContainerDiskOnly = "unmount-disk"`
- `type VMRequest struct { ID string; Op VMRequestOp }`
- `IssueVMRequest(pipepath string, req *VMRequest) error`:
  - `winio.DialPipe(...)`
  - JSON encode request
  - Read/interpret response via `GetErrorFromPipe(pipe, nil)`.

**Dependencies**
- Stdlib: `encoding/json`.
- External: `github.com/Microsoft/go-winio`.
- Internal: `GetErrorFromPipe` from `container.go`.

**Integration role**
- Thin transport client for command-and-response control plane traffic to VM shim.
- Converts typed runtime intent (`VMRequestOp`) into wire-format JSON command.

**Risks / edge cases**
- No timeout/cancellation in `DialPipe` call path shown; potential hang under shim unavailability.
- JSON schema is minimal (`ID`, `Op` only); compatibility depends on shim-side decoder expectations.
- Passing `nil` process to `GetErrorFromPipe` means no forced cleanup or exit-code diagnostics on failures.

**Study notes**
- Follow callsites of `IssueVMRequest` to map operation sequencing and retry/error handling policy.
- Check whether higher layers supply connection timeouts or watchdog behavior around this helper.

