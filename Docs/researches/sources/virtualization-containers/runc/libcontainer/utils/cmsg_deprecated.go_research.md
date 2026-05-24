# Research: sources/virtualization-containers/runc/libcontainer/utils/cmsg_deprecated.go

Source group: `group-037050-8ccf00dc48a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/libcontainer/utils/cmsg_deprecated.go`

**Purpose**
- Backward-compatibility shims for Unix FD-passing helpers that were moved out of public `utils` into internal `cmsg`.

**Important symbols / configuration**
- `RecvFile(socket *os.File) (*os.File, error)` -> delegates to `cmsg.RecvFile`.
- `SendFile(socket, file *os.File) error` -> delegates to `cmsg.SendFile`.
- `SendRawFd(socket *os.File, msg string, fd uintptr) error` -> delegates to `cmsg.SendRawFd`.
- All three are explicitly marked deprecated and slated for removal in runc `1.6`.

**Dependencies**
- `github.com/opencontainers/runc/internal/cmsg`
- `os`

**Integration role**
- Keeps old call sites building while migration to internal APIs proceeds.
- Exposes FD transfer behavior expected by init/container plumbing over AF_UNIX sockets.

**Risks**
- Removal timeline risk: external/internal callers still using `utils.*` wrappers will break at runc 1.6.
- Since wrappers are thin, behavior/risk is inherited from `internal/cmsg` implementation.

**Study notes**
- Audit tree for `utils.RecvFile/SendFile/SendRawFd` references and migrate to `internal/cmsg` where allowed before 1.6.


### `sources/virtualization-containers/runc/libcontainer/utils/utils.go`

**Purpose**
- Core small helpers shared by libcontainer: process exit code normalization, JSON writing, OCI-style label parsing/annotation extraction.

**Important symbols / configuration**
- `const exitSignalOffset = 128`: POSIX-style signal exit mapping.
- `ExitStatus(status unix.WaitStatus) int`: returns `128+signal` when signaled, else normal exit status.
- `WriteJSON(w io.Writer, v any) error`: uses `json.Marshal` + raw write (no trailing newline; avoids `json.Encoder` path noted in docker issue comment).
- `SearchLabels(labels []string, key string) (string, bool)`: first matching `key=value` wins.
- `Annotations(labels []string) (bundle string, userAnnotations map[string]string)`: strips `bundle` label and returns remaining kv pairs.

**Dependencies**
- Stdlib: `encoding/json`, `io`, `strings`
- `golang.org/x/sys/unix` for `WaitStatus`

**Integration role**
- Shared utility layer used by runtime state/reporting paths and metadata plumbing.
- `Annotations` reflects container-state label conventions (bundle treated as internal label).

**Risks**
- `SearchLabels`/`Annotations` are simple split-on-first-`=` parsing; malformed labels are skipped or may produce surprising values with repeated keys.
- `WriteJSON` buffers full payload in memory (`Marshal`) vs streaming encoder.

**Study notes**
- First-match semantics (`SearchLabels`) vs overwrite semantics (`Annotations` map) differ; call-site assumptions should be checked.
- Bundle stripping in `Annotations` is implicit policy and should stay aligned with label producers.


### `sources/virtualization-containers/runc/libcontainer/utils/utils_test.go`

**Purpose**
- Unit coverage for helper semantics in `utils.go`.

**Important symbols / configuration**
- `labelTest` table covers:
  - present/missing key,
  - duplicate keys (expects first match),
  - empty labels,
  - empty value handling.
- `TestExitStatus` expects `0` for clean exit (`WaitStatus(0)`).
- `TestExitStatusSignaled` expects `130` for `WaitStatus(2)` (SIGINT + 128 convention).
- `TestWriteJSON` asserts exact compact JSON string without newline.

**Dependencies**
- `testing`, `bytes`
- `golang.org/x/sys/unix`

**Integration role**
- Locks in public helper behavior relied on elsewhere (especially label lookup order and JSON formatting).

**Risks**
- Exit-status test uses literal `WaitStatus(2)` encoding assumption; platform/encoding nuances could make this brittle if internals change.
- No direct test for `Annotations`; behavior is currently unverified here.

**Study notes**
- Missing test coverage opportunity: `Annotations` with malformed labels, duplicate non-bundle keys, and explicit `bundle=` edge case.


### `sources/virtualization-containers/runc/libcontainer/utils/utils_unix.go`

**Purpose**
- Unix-specific low-level FD/process-path helpers for runc init/runtime-critical paths: CLOEXEC sweeping, dangerous FD close sweep, socketpair creation, and `/proc/thread-self`-safe path helpers.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- `haveCloseRangeCloexec` (`sync.OnceValue`): runtime capability probe for `close_range(..., CLOSE_RANGE_CLOEXEC)`.
- `fdRangeFrom(minFd, fn)`: enumerates open FDs via `/proc/thread-self/fd`.
- `CloseExecFrom(minFd)`: preferred fast path `unix.CloseRange(..., CLOSE_RANGE_CLOEXEC)`, fallback per-FD `unix.CloseOnExec`.
- `runtime_IsPollDescriptor` via `go:linkname` to `internal/poll.IsPollDescriptor`: protects Go runtime netpoll FDs.
- `UnsafeCloseFrom(minFd)`: closes FDs except runtime poll descriptors; documented as init-stage-only and dangerous.
- `NewSockPair(name)`: CLOEXEC Unix `SOCK_STREAM` pair returned as named `*os.File`.
- `WithProcfdFile(file, fn)`: convenience wrapper using procfd path.
- `ProcThreadSelf(subpath)`: returns thread-stable proc path and a required closer (`runtime.UnlockOSThread`) with fallback chain:
  - `/proc/thread-self/`
  - `/proc/self/task/<tid>/`
  - `/proc/self/` as last resort in constrained namespace cases.
- `ProcThreadSelfFd(fd)`: proc-thread-self path for an FD.
- `Openat(dir, path, flags, mode)`: wrapper around `internal/linux.Openat`, forces `O_CLOEXEC`.

**Dependencies**
- Stdlib: `fmt`, `math`, `os`, `runtime`, `strconv`, `sync`
- External: `golang.org/x/sys/unix`, `github.com/sirupsen/logrus`
- Internal runc: `internal/linux`, `internal/pathrs`

**Integration role**
- Core safety/compatibility layer for descriptor hygiene and procfs access under namespace/threading constraints.
- Supports container init and mount/rootfs operations where FD leakage or wrong `/proc` target can be security/correctness issues.

**Risks**
- `UnsafeCloseFrom` can corrupt process behavior if used outside tightly controlled late-init stage (`*os.File` aliasing/reuse hazard).
- `go:linkname` to runtime internals is fragile across Go runtime changes.
- `ProcThreadSelf` requires caller discipline: returned unlock closer must be called exactly once; misuse can deadlock/thread pin.
- Fallback to `/proc/self/` is acknowledged “buggy” in some namespace/kernel combinations.
- `fdRangeFrom` depends on procfs availability and consistent `/proc` view.

**Study notes**
- High-value audit targets:
  - all callers of `UnsafeCloseFrom` and `ProcThreadSelf` for lifecycle correctness,
  - error/fallback telemetry in logs for old-kernel/container namespace edge cases,
  - whether any call sites assume atomicity that fallback paths cannot guarantee.

