# Research: sources/virtualization-containers/moby/vendor/gotest.tools/v3/icmd/exitcode.go

Source group: `group-034535-5581a25c1df4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/icmd/command.go`

**Purpose**
- Core of `icmd`: builds/runs external commands for tests, captures output, and provides assertion/comparison helpers against expected outcomes.

**Important symbols / configuration**
- `Result`: runtime outcome (`Cmd`, `ExitCode`, `Error`, `Timeout`, captured stdout/stderr buffers).
- `Expected`: assertion target (`ExitCode`, `Timeout`, `Error`, `Out`, `Err`).
- `Success`: default expectation (`ExitCode == 0`, no other constraints).
- `None`: sentinel for asserting empty output.
- `Cmd`: execution spec (`Command`, `Timeout`, stdio handles, `Dir`, `Env`, `ExtraFiles`).
- Flow APIs: `Command()`, `RunCmd()`, `RunCommand()`, `StartCmd()`, `WaitOnCmd()`.
- Assertion APIs: `Assert()`, `Equal()`, `Compare()`, internal `match()`.

**Dependencies**
- Stdlib: `os/exec`, `io`, `time`, `sync`, `bytes`, `strings`, `fmt`, `os`.
- `gotest.tools/v3/assert` and `assert/cmp` for test integration.

**Integration role**
- Thin, test-oriented process runner used by higher-level test code to:
  - start processes with configurable options,
  - capture output safely via `lockedBuffer`,
  - check behavior via structured expectations and rich failure messages.

**Risks / edge cases**
- Timeout path sets `Timeout=true` after `Process.Kill()` but does not propagate kill/wait error into `Result.Error` or `ExitCode`; callers must check `Timeout`.
- `matchOutput()` uses substring semantics; not exact match.
- `None` is a magic token; cannot be used as a literal expected output value.
- `Combined()` is `stdout + stderr`, not real interleaved stream order.
- `WithEnv`/`Cmd.Env` semantics are full env replacement if set (not merge), which can surprise tests.
- `buildCmd` notes missing `exec.CommandContext` support (no context cancellation model).

**Study notes**
- Assertion failure formatting is strong: includes command line, exit code, timeout marker, error string, stdout/stderr, plus per-condition failure list.
- `lockedBuffer` exists specifically to avoid races between command writers and test readers.

---

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/icmd/exitcode.go`

**Purpose**
- Normalizes process execution errors into integer exit codes for `Result.ExitCode`.

**Important symbols / configuration**
- `processExitCode(err error) int`:
  - `nil` error => `0`.
  - `*exec.ExitError` with valid `ProcessState.ExitCode()` (not `-1`) => actual code.
  - fallback => `127`.

**Dependencies**
- Stdlib `errors` (`errors.As`) and `os/exec`.

**Integration role**
- Used by `Result.setExitError()` in `command.go` to map `Cmd.Start/Wait` errors into test-friendly exit status.

**Risks / edge cases**
- Fallback `127` conflates multiple failure modes (not only shell-style “command not found”).
- `ProcessState == nil` returns `0`, which may hide abnormal error cases.

**Study notes**
- Behavior intentionally prefers stable numeric output over preserving nuanced error classes.

---

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/icmd/ops.go`

**Purpose**
- Functional options layer (`CmdOp`) for declarative mutation of `Cmd` before execution.

**Important symbols / configuration**
- `type CmdOp func(*Cmd)`.
- Option constructors:
  - `WithTimeout(time.Duration)`
  - `WithEnv(...string)` (`KEY=VALUE` entries)
  - `Dir(path string)`
  - `WithStdin(io.Reader)`
  - `WithStdout(io.Writer)`
  - `WithStderr(io.Writer)`
  - `WithExtraFile(*os.File)` (appends to `ExtraFiles`)

**Dependencies**
- Stdlib `time`, `io`, `os`.

**Integration role**
- `StartCmd()` applies each `CmdOp` in order; this is the extension mechanism for configuring command runs without expanding function signatures.

**Risks / edge cases**
- Option order matters if multiple ops touch same field (last write wins, except `WithExtraFile` appends).
- `WithEnv` replaces env slice entirely on each call; multiple calls do not merge unless caller does it manually.

**Study notes**
- This is a standard Go functional-options pattern; easy to extend with new execution knobs while preserving API stability.

