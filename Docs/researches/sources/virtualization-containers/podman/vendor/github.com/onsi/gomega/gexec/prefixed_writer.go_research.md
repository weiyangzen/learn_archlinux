# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/gexec/prefixed_writer.go

Source group: `group-035401-f26cf1c2c17c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `build.go`

**Purpose**
Provides helper APIs to compile Go binaries and test binaries during tests, placing artifacts in temporary directories and returning executable paths.

**Important symbols / configuration**
- `Build`, `BuildWithEnvironment`, `BuildIn`: wrappers around `doBuild`.
- `CompileTest*`, `GetAndCompileTest*`: wrappers around `doCompileTest` plus optional `go get -t`.
- `doBuild`: runs `go build ... -o <tmp-exe> <package>`.
- `doCompileTest`: runs `go test -c ... -o <tmp-test-exe> <package>`.
- `replaceGoPath`: rewrites env to force a chosen `GOPATH`.
- `newExecutablePath`: allocates per-build temp path under shared `tmpDir`; errors if `gopath` is empty.
- `CleanupBuildArtifacts`: removes shared artifact root.
- Global state: `mu`, `tmpDir` (process-wide temp artifact root).

**Dependencies**
- Stdlib: `os/exec`, `go/build`, `filepath`, `runtime`, `sync`, etc.
- Internal: `github.com/onsi/gomega/internal/gutil` (`MkdirTemp`).

**Integration role**
Used by gexec-based tests to compile helper binaries on the fly, then run them via `gexec.Start`/`Session`.

**Risks / edge cases**
- GOPATH-centric logic; deprecated test compile/get paths explicitly conflict with Go modules workflows.
- `newExecutablePath` accepts `suffixes ...string` but ignores them; `.test` suffix requested by callers is effectively dropped.
- `doGet` sets `goGet.Dir = gopath`; invalid if GOPATH is empty or not a real dir.
- Shared `tmpDir` lifecycle is global; forgetting `CleanupBuildArtifacts` leaks temp files.
- Windows handling only appends `.exe`; other platform-specific path/toolchain nuances are not handled.

**Study notes**
- The API surface preserves backward compatibility but carries legacy assumptions.
- Error messages include both command error and combined stdout/stderr, useful for diagnosing CI build failures.

---

## `exit_matcher.go`

**Purpose**
Implements the `Exit(...)` matcher for gomega assertions on process sessions.

**Important symbols / configuration**
- `Exit(optionalExitCode ...int) *exitMatcher`: default expected code `-1` means “any exit code, but must have exited”.
- `Exiter` interface: `ExitCode() int`.
- `Match`: checks `actual` implements `Exiter`, treats `-1` as “not exited yet”.
- `FailureMessage` / `NegatedFailureMessage`: tailored messages for not-yet-exited vs wrong code.
- `MatchMayChangeInTheFuture`: returns true while `*Session` is still running.

**Dependencies**
- `github.com/onsi/gomega/format` for object/message formatting.
- Runtime coupling to `gexec.Session` in `MatchMayChangeInTheFuture`.

**Integration role**
Core matcher used with `Eventually(session).Should(Exit(...))` and `session.Wait(...)`.

**Risks / edge cases**
- Accepts any `Exiter`, but future-change hint is specialized for `*Session`; non-Session `Exiter`s always return `true` (conservative polling behavior).
- `didExit` field exists but is unused.

**Study notes**
- Sentinel exit code `-1` is central contract between matcher and `Session.ExitCode()`.

---

## `prefixed_writer.go`

**Purpose**
Wraps an `io.Writer` to prefix each emitted line, useful for multiplexed logs from concurrent sessions.

**Important symbols / configuration**
- `PrefixedWriter` fields: `prefix`, underlying `writer`, mutex `lock`, `atStartOfLine`.
- `NewPrefixedWriter(prefix, writer)`.
- `Write(b []byte)`: prepends prefix before first byte of each line, tracks newline boundaries.

**Dependencies**
- Stdlib only: `io`, `sync`.

**Integration role**
Passed into `gexec.Start(cmd, outWriter, errWriter)` so session output is both buffered and human-identifiable in shared logs.

**Risks / edge cases**
- Builds `toWrite` in memory per call; large writes can amplify allocations.
- Prefix logic is byte-oriented (fine for UTF-8 generally, but no rune semantics needed here).
- Returns `len(b)` on success even though more bytes were written downstream (expected for `io.Writer` wrappers).

**Study notes**
- Mutex ensures line-prefix state remains consistent across concurrent writes.

---

## `session.go`

**Purpose**
Defines `Session`, a process lifecycle/testing wrapper around `exec.Cmd` with buffered stdout/stderr, exit tracking, signal helpers, and global session management utilities.

**Important symbols / configuration**
- `Session` fields: `Command`, `Out`, `Err`, `Exited`, internal `exitCode` (`-1` while running).
- `Start`: wires stdout/stderr to `gbytes.Buffer`s (plus optional tee writers), starts process, spawns `monitorForExit`, tracks session globally.
- `ExitCode`, `Wait`, `Kill`/`Terminate`/`Interrupt`/`Signal`.
- `monitorForExit`: waits process, closes buffers, computes exit code from `syscall.WaitStatus`.
- Global tracking: `trackedSessions`, `trackedSessionsMutex`.
- Bulk ops: `KillAndWait`, `TerminateAndWait`, `Kill`, `Terminate`, `Signal`, `Interrupt`.
- Constant: `INVALID_EXIT_CODE = 254` (intended fallback path).

**Dependencies**
- Stdlib: `os/exec`, `syscall`, `sync`, `io`, `os`.
- Gomega/gbytes: matcher integration via dot import `. "github.com/onsi/gomega"` and `github.com/onsi/gomega/gbytes`.

**Integration role**
Primary runtime object for gexec tests; `Exit` matcher and `gbytes.Say` assertions rely on this behavior.

**Risks / edge cases**
- In `monitorForExit`, `exitCode` fallback logic is overwritten unconditionally by `s.exitCode = exitStatus`; `INVALID_EXIT_CODE` path is effectively dead.
- Type assertion `s.Command.ProcessState.Sys().(syscall.WaitStatus)` assumes platform compatibility.
- Global `trackedSessions` may retain already-exited sessions until explicit bulk cleanup; lifecycle is caller-managed.
- `Signal` ignores returned error from `Process.Signal`.
- Comments mention “started by Run” while API is `Start` (doc drift).

**Study notes**
- `Wait` delegates to `EventuallyWithOffset(...).Should(Exit())`, tightly coupling runtime control flow to matcher semantics.
- Closing `Out`/`Err` on exit intentionally short-circuits pending `Eventually(...Say(...))` waits.

