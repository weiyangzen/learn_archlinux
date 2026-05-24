# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/command_other.go

Source group: `group-033220-2a338ba91ce2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/.golangci.yml`
- **Purpose:** Lint policy for `go-runc` vendored code quality checks.
- **Important configuration:** Enables `gofmt`, `goimports`, `ineffassign`, `misspell`, `revive`, `staticcheck`, `unconvert`, `unused`, `vet`; explicitly disables `errcheck`; includes `EXC0002`; timeout `2m`.
- **Dependencies:** `golangci-lint` runner + listed linters.
- **Integration role:** Sets contributor CI/static-analysis expectations upstream; affects maintainability of vendored library.
- **Risks:** `errcheck` disabled can allow silent ignored errors; lint timeout may hide slow checks in larger trees.
- **Study notes:** `EXC0002` is a revive-related exception pattern; worth checking upstream lint rationale if modifying style rules.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/LICENSE`
- **Purpose:** Apache License 2.0 terms for the package.
- **Important symbols/configuration:** Redistribution conditions, patent grant/termination, NOTICE handling, warranty disclaimer, liability limitation.
- **Dependencies:** Legal dependency for compliant reuse/distribution.
- **Integration role:** Governs how Moby can vendor, modify, and redistribute this code.
- **Risks:** Compliance gaps if NOTICE/copyright attribution requirements are missed.
- **Study notes:** Apache-2.0 is permissive but patent-termination clause matters for litigating entities.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/README.md`
- **Purpose:** High-level package intent and upstream project metadata.
- **Important symbols/configuration:** Requires `runc` commit `a9610f2c0` or newer; points to governance/maintainers/contributing.
- **Dependencies:** External runtime binary `runc`; containerd project governance docs.
- **Integration role:** Clarifies this is a Go wrapper around runc CLI, not a runtime itself.
- **Risks:** Runtime version drift between vendored library assumptions and actual installed `runc`.
- **Study notes:** Treat README compatibility statement as baseline when debugging CLI flag mismatches.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/command_linux.go`
- **Purpose:** Linux-specific `exec.Cmd` construction for invoking `runc`.
- **Important symbols/configuration:** `Runc.command`, `DefaultCommand`, `SysProcAttr.Setpgid`, `SysProcAttr.Pdeathsig`, `filterEnv(..., "NOTIFY_SOCKET")`.
- **Dependencies:** `os/exec`, Linux `syscall` process attributes.
- **Integration role:** Central command path used by all lifecycle operations in `runc.go`.
- **Risks:** Environment filtering may drop needed vars if expanded incorrectly; `Pdeathsig` behavior is thread-sensitive (handled elsewhere via locked start).
- **Study notes:** `NOTIFY_SOCKET` stripping avoids unintended systemd-notify behavior in child runtime.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/command_other.go`
- **Purpose:** Non-Linux fallback command builder.
- **Important symbols/configuration:** Same `DefaultCommand` resolution, no Linux `SysProcAttr`, no env filtering.
- **Dependencies:** `os/exec`, `os.Environ`.
- **Integration role:** Keeps package buildable on non-Linux platforms.
- **Risks:** Behavior divergence from Linux (no `Pdeathsig`/`setpgid`/env filtering).
- **Study notes:** Runtime semantics primarily matter on Linux; other builds are mostly compatibility shims.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/console.go`
- **Purpose:** Unix-console socket plumbing to receive PTY master FD from `runc`.
- **Important symbols/configuration:** `NewConsoleSocket`, `NewTempConsoleSocket`, `Socket.ReceiveMaster`, `recvFd`, sticky-bit chmod in runtime dir, `Close` cleanup.
- **Dependencies:** `net.UnixListener/UnixConn`, `golang.org/x/sys/unix` SCM rights parsing, `github.com/containerd/console`.
- **Integration role:** Enables interactive terminal/TTY attach flows.
- **Risks:** FD-passing assumptions are strict (`oobn` and SCM count checks); temp socket cleanup depends on `Close`; permission model differs when `XDG_RUNTIME_DIR` unset.
- **Study notes:** `recvFd` expects exactly one FD and one SCM message; useful anchor for debugging failed tty attach.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/container.go`
- **Purpose:** Container state model for JSON from `runc state/list`.
- **Important symbols/configuration:** `Container` fields (`ID`, `Pid`, `Status`, `Bundle`, `Rootfs`, `Created`, `Annotations`).
- **Dependencies:** Go `time.Time`, JSON tags.
- **Integration role:** Common data structure consumed by `List`/`State`.
- **Risks:** Schema drift if `runc` JSON output changes.
- **Study notes:** Minimal DTO; behavior is defined by external CLI JSON contract.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/events.go`
- **Purpose:** Event/stats schema for `runc events` decoding.
- **Important symbols/configuration:** `Event` (`Type`, `ID`, `Stats`, `Err`), deep stats structs (`Cpu`, `Memory`, `Blkio`, `Pids`, `Hugetlb`).
- **Dependencies:** JSON field names aligned to runc/cgroup stat payloads.
- **Integration role:** Used by `Stats()` and streaming `Events()`.
- **Risks:** Tight coupling to runtime JSON keys/casing (`ioServiceBytesRecursive` etc.); silent zero-values if fields disappear.
- **Study notes:** `Err` is non-JSON field used locally when decode fails mid-stream.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/io.go`
- **Purpose:** IO abstraction and concrete implementations for command stdin/stdout/stderr wiring.
- **Important symbols/configuration:** `IO`, `StartCloser`, `IOOption`, `NewPipeIO`, `pipeIO`, `NewSTDIO`, `NewNullIO`.
- **Dependencies:** `os.Pipe`, `exec.Cmd` stream assignment.
- **Integration role:** Shared by `Create`, `Exec`, `Run`, `Restore` for attach/detach behaviors.
- **Risks:** Resource leaks if callers forget `Close`; `nullIO.Close` ignores close error; close ordering may mask secondary errors.
- **Study notes:** `CloseAfterStart` is key to prevent parent-side pipe FDs from holding streams open.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/io_unix.go`
- **Purpose:** Unix implementation of `newPipeIO` with ownership adjustment.
- **Important symbols/configuration:** `unix.Fchown` on relevant pipe ends; Darwin-specific `EINVAL` suppression with debug log.
- **Dependencies:** `golang.org/x/sys/unix`, `runtime.GOOS`, `logrus`.
- **Integration role:** Ensures container-side process can access IO endpoints under target uid/gid.
- **Risks:** Platform-specific behavior (Darwin ignored errors) can hide permission issues in development.
- **Study notes:** Error cleanup is robust via deferred close of all allocated pipes.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/io_windows.go`
- **Purpose:** Windows stub for pipe IO creation.
- **Important symbols/configuration:** `newPipeIO` returns `"not implemented on Windows"`.
- **Dependencies:** stdlib `errors`.
- **Integration role:** Compile-time completeness for cross-platform builds.
- **Risks:** Any code path assuming `NewPipeIO` works on Windows will fail at runtime.
- **Study notes:** Explicitly non-functional; callers must use alternative IO strategy on Windows.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/monitor.go`
- **Purpose:** Process lifecycle monitor abstraction and default implementation.
- **Important symbols/configuration:** `ProcessMonitor` interface (`Start`, `StartLocked`, `Wait`), global `Monitor`, `Exit` struct.
- **Dependencies:** `exec.Cmd`, goroutines, `runtime.LockOSThread`, `syscall.WaitStatus`.
- **Integration role:** Centralizes command start/wait, especially for `Pdeathsig` thread-affinity correctness.
- **Risks:** Global mutable `Monitor` can be replaced and affect all behavior; status mapping defaults to `255` on non-`ExitError`.
- **Study notes:** `StartLocked` is crucial workaround for Go thread-exit semantics when parent-death signal is configured.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/runc.go`
- **Purpose:** Core client wrapper exposing `runc` CLI lifecycle, exec, stats/events, checkpoint/restore, version/features, and utility commands.
- **Important symbols/configuration:** `Runc` struct options (`Root`, `Debug`, `Log`, `PdeathSignal`, `SystemdCgroup`, `Rootless`, `ExtraArgs`), option structs (`CreateOpts`, `ExecOpts`, `DeleteOpts`, `KillOpts`, `CheckpointOpts`, `RestoreOpts`), helper methods (`runOrError`, `cmdOutput`, `args`), error type `ExitError`.
- **Dependencies:** `os/exec`, JSON encoding/decoding, OCI specs (`specs-go`), runtime features schema, global `Monitor`.
- **Integration role:** Main integration surface Moby/containerd-like callers use to control OCI runtime via subprocesses.
- **Risks:**  
  - Flag correctness sensitivity (notably `RestoreOpts` uses `-no-subreaper`, which appears suspicious vs common `--no-subreaper`).  
  - Temp file creation in `Exec` relies on `XDG_RUNTIME_DIR` environment quality.  
  - Stream/event goroutine paths depend on proper consumer handling to avoid blocked channels.  
  - Version parsing is permissive and may return empty `Version` without error if format differs.
- **Study notes:** `cmdOutput` uses pooled buffers (`utils.go`) and returns them to caller responsibility via `putBuf`; this is a key internal contract.

## `sources/virtualization-containers/moby/vendor/github.com/containerd/go-runc/utils.go`
- **Purpose:** Small utilities: PID file parsing, buffer pooling, ASCII field splitting, ps table parsing.
- **Important symbols/configuration:** `ReadPidFile`, `bytesBufferPool` (`getBuf`/`putBuf`), `fieldsASCII`, `ParsePSOutput`.
- **Dependencies:** stdlib `sync.Pool`, `bytes`, string parsing.
- **Integration role:** Performance/path helpers used by core command execution and `Top()`.
- **Risks:**  
  - `ReadPidFile` does not trim whitespace/newline before `Atoi`.  
  - `ParsePSOutput` assumes `PID` header exists; if missing, `pidIndex=-1` can panic on index access.  
  - `ParsePSOutput` assumes COMMAND is last column and reconstructs it via join; format deviations can misparse.
- **Study notes:** `fieldsASCII` avoids Unicode whitespace semantics, likely to keep parsing deterministic across locales.

