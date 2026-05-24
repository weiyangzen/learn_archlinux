# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/fsapi/unimplemented.go

Source group: `group-029004-0d9c2bcea08e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/fsapi/file.go`

**Purpose**
Defines an internal `fsapi.File` interface that extends `experimental/sys.File` with non-blocking and polling capabilities needed for lower-level runtime behavior, not yet stable for end-user API exposure.

**Important symbols / configuration**
- `type File interface { experimentalsys.File; IsNonblock(); SetNonblock(bool); Poll(Pflag, int32) }`
- `IsNonblock() bool`: logical non-block state (may differ from underlying FD state if not opened through wazero path).
- `SetNonblock(enable bool) Errno`: toggles `O_NONBLOCK` semantics; expected errors include `ENOSYS`, `EBADF`.
- `Poll(flag Pflag, timeoutMillis int32) (ready bool, errno Errno)`:
  - timeout semantics: `0` immediate, `<0` infinite wait.
  - expected errors: `ENOSYS`, `ENOTSUP`, `EINTR`.
  - supports readiness checks analogous to POSIX `poll` for a single file.

**Dependencies**
- `github.com/tetratelabs/wazero/experimental/sys` (`File`, `Errno`, errno constants).
- `Pflag` type from sibling package file (`poll.go`).

**Integration role**
- Serves as the contract bridging WASI/runtime I/O behavior (especially `poll_oneoff` style readiness) with host file abstractions.
- Central to how blocking vs non-blocking behavior is delegated to host implementations.

**Risks**
- Behavioral mismatch risk between `IsNonblock` and actual OS descriptor state.
- `Poll` semantics are intentionally debated; implementation choice (sleep vs native polling) can affect thread scheduling/blocking behavior.
- Incomplete flag/error support across platforms can produce subtle portability differences.

**Study notes**
- Treat this interface as capability-gated: callers must handle `ENOSYS` paths.
- Verify how callers interpret `ready=false` + `errno=0` vs error paths.
- Cross-check with runtime WASI poll handling to confirm expected `POLLIN/POLLOUT` combinations and interruption behavior.

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/fsapi/poll.go`

**Purpose**
Defines poll event flag type and currently supported constants for `File.Poll`.

**Important symbols / configuration**
- `type Pflag uint32`
- Supported flags:
  - `POLLIN` (read readiness)
  - `POLLOUT` (write readiness)
- Notes explicitly warn against numeric interpretation; use named constants/bitwise combinations only.

**Dependencies**
- Consumed by `File.Poll` in `file.go`.
- Semantically aligned with POSIX `pollfd.events` and WASI snapshot-01 `eventrwflags`.

**Integration role**
- Minimal, explicit event surface for wasm/WASI runtime polling needs.
- Restricts implementation complexity to currently required readiness classes.

**Risks**
- Only two flags are defined; consumers expecting broader POSIX poll flags may hit `ENOTSUP`.
- Bitflag extensibility means future additions may change compatibility assumptions if callers hardcode behavior.

**Study notes**
- Confirm all poll call sites only rely on `POLLIN`/`POLLOUT`.
- Check for validation logic around unsupported combinations in concrete implementations.

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/fsapi/unimplemented.go`

**Purpose**
Provides adapter/fallback behavior to wrap a plain `experimental/sys.File` as `fsapi.File`, returning `ENOSYS` for advanced methods when unsupported.

**Important symbols / configuration**
- `Adapt(f experimentalsys.File) File`:
  - If `f` already implements `fsapi.File`, returns it directly.
  - Else wraps in `unimplementedFile`.
- `type unimplementedFile struct{ experimentalsys.File }`
- Fallback method behavior:
  - `IsNonblock() -> false`
  - `SetNonblock(...) -> ENOSYS`
  - `Poll(...) -> (false, ENOSYS)`

**Dependencies**
- `github.com/tetratelabs/wazero/experimental/sys` for base `File` and errno values.
- `Pflag` type for `Poll` signature compatibility.

**Integration role**
- Maintains interface compatibility without requiring all file backends to implement non-block/poll immediately.
- Enables graceful feature detection through errno rather than type assertions at every callsite.

**Risks**
- Silent default `IsNonblock=false` can mask unknown state vs true falsehood.
- Callers that do not correctly branch on `ENOSYS` may mis-handle readiness/non-block behavior.
- Adapter hides capability differences unless explicitly checked.

**Study notes**
- Audit upstream callers for robust `ENOSYS` handling and fallback logic.
- Confirm no code treats `IsNonblock()==false` as proof that blocking mode is enforced at OS layer.

