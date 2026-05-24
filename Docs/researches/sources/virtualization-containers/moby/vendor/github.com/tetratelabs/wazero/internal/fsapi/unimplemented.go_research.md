# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/fsapi/unimplemented.go

Source group: `group-034009-c823ef04fb3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/fsapi/file.go`

**Purpose**
Defines an internal `fsapi.File` interface that extends `experimental/sys.File` with non-blocking and polling capabilities not exposed as stable end-user API.

**Important symbols / configuration**
- `type File interface { experimentalsys.File; IsNonblock(); SetNonblock(); Poll(...) }`
- `IsNonblock() bool`: reports tracked non-blocking mode.
- `SetNonblock(enable bool) Errno`: toggles `O_NONBLOCK`-like behavior.
- `Poll(flag Pflag, timeoutMillis int32) (ready bool, errno Errno)`: single-file readiness wait with POSIX-like timeout semantics.
- Error contract is explicit: mainly `ENOSYS`, `EBADF`, `ENOTSUP`, `EINTR`.

**Dependencies**
- `github.com/tetratelabs/wazero/experimental/sys` for `File` and `Errno`.
- `Pflag` from sibling `poll.go`.

**Integration role**
Acts as the capability contract consumed by higher layers (not shown here) that need WASI-style readiness (`poll_oneoff`) and non-blocking behavior while preserving platform abstraction.

**Risks**
- `IsNonblock` may diverge from actual FD state if file wasn’t opened through the expected path.
- `Poll` semantics are sensitive to implementation strategy (sleep vs native poll), affecting thread/blocking behavior.
- Negative timeout meaning “block indefinitely” can cause starvation/hangs if callers mis-handle cancellation.

**Study notes**
- Read referenced rationale/PR discussion for scheduler/thread impact.
- Verify all implementers honor timeout edge cases (`0`, negative) and no-op file immediate readiness rule.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/fsapi/poll.go`

**Purpose**
Defines polling flag type and supported flag constants for `File.Poll`.

**Important symbols / configuration**
- `type Pflag uint32`
- Supported bits:
- `POLLIN` (read readiness)
- `POLLOUT` (write readiness)

**Dependencies**
- Used by `File.Poll` in `file.go`.
- Conceptually mapped to POSIX `pollfd.events`; intentionally minimal for WASI snapshot-01 needs.

**Integration role**
Provides a constrained, portable event mask surface so callers and implementations share a stable internal contract.

**Risks**
- Only two flags are supported; unsupported combinations must be rejected (`ENOTSUP` per interface contract), so feature expectations must stay narrow.
- Comment warns not to interpret numeric values directly; misuse could cause brittle logic.

**Study notes**
- Trace how WASI `poll_oneoff` event flags are translated into these two bits in upstream call paths.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/fsapi/unimplemented.go`

**Purpose**
Provides adapter/fallback for `experimental/sys.File` values that do not implement `fsapi.File`.

**Important symbols / configuration**
- `Adapt(f experimentalsys.File) File`
- `unimplementedFile` wrapper embedding `experimentalsys.File`
- Fallback behavior:
- `IsNonblock() -> false`
- `SetNonblock(...) -> ENOSYS`
- `Poll(...) -> (false, ENOSYS)`

**Dependencies**
- `experimental/sys` for base `File` and errno constants.
- `File` and `Pflag` from this package.

**Integration role**
Guarantees callers can always obtain an `fsapi.File` without panics/type assertions; unsupported advanced ops degrade explicitly via `ENOSYS`.

**Risks**
- Capability loss is runtime-only; callers must check errno or they may silently assume non-blocking/poll support exists.
- `IsNonblock=false` default can be misleading if underlying file is actually non-blocking but not `fsapi.File`-aware.

**Study notes**
- Audit upstream callsites for strict errno handling after `Adapt`.
- Confirm metrics/logging exists where `ENOSYS` fallback materially affects behavior.

