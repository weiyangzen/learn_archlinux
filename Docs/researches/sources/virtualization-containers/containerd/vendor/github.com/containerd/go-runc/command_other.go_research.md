# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/command_other.go

Source group: `group-028770-cc478dbb7516`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/.golangci.yml`
- Purpose: Lint policy for `go-runc` development quality gates.
- Important symbols/configuration: Enables `gofmt`, `goimports`, `ineffassign`, `misspell`, `revive`, `staticcheck`, `unconvert`, `unused`, `vet`; disables `errcheck`; includes issue exclusion `EXC0002`; timeout `2m`.
- Dependencies: `golangci-lint` and listed linter plugins.
- Integration role: Defines contributor CI/static-analysis expectations for vendored upstream.
- Risks: Disabling `errcheck` can let unchecked error paths slip in; upstream/downstream lint drift can hide regressions.
- Study notes: `EXC0002` is a specific `golangci-lint` exclusion code, worth checking in project lint docs for rationale.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/LICENSE`
- Purpose: Apache-2.0 license text for the vendored `go-runc` code.
- Important symbols/configuration: Patent grant, redistribution conditions, NOTICE handling, warranty/liability disclaimers.
- Dependencies: Legal compliance process, attribution/NOTICE packaging.
- Integration role: Governs how containerd can vendor, modify, and redistribute this code.
- Risks: Missing license/NOTICE propagation during redistribution can create compliance issues.
- Study notes: Key practical obligations are preserving notices and marking modified files.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/README.md`
- Purpose: High-level project intro and compatibility statement.
- Important symbols/configuration: Requires `runc` commit `a9610f2c0` or newer; points to CI, codecov, docs, and containerd governance.
- Dependencies: External `runc` binary availability/version.
- Integration role: Frames `go-runc` as a thin Go wrapper over CLI behavior.
- Risks: Version-floor note can become stale; vendored consumers may run older/newer runtimes with behavior mismatches.
- Study notes: Treat as intent/spec-of-use, not strict API contract.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/command_linux.go`
- Purpose: Linux-specific command construction for invoking `runc`.
- Important symbols/configuration: `Runc.command`, `DefaultCommand`, `SysProcAttr.Setpgid`, optional `Pdeathsig`, `filterEnv` removing `NOTIFY_SOCKET`.
- Dependencies: `os/exec`, `syscall`, Linux proc semantics.
- Integration role: Central process-spawn path used by most high-level operations.
- Risks: `NOTIFY_SOCKET` filtering avoids accidental systemd notification mode; incorrect `Pdeathsig`/threading interplay can cause unexpected child death.
- Study notes: This file pairs with monitor’s `StartLocked` behavior when `PdeathSignal` is set.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/command_other.go`
- Purpose: Non-Linux fallback for command creation.
- Important symbols/configuration: Build tag `!linux`; no `SysProcAttr` tuning; inherits full env.
- Dependencies: Generic `os/exec`.
- Integration role: Keeps package buildable on non-Linux platforms with reduced behavior.
- Risks: Behavior parity differs from Linux path, especially around environment filtering and death signal semantics.
- Study notes: Useful for tooling/tests on non-Linux, but runtime feature completeness is Linux-centric.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/console.go`
- Purpose: Unix socket plumbing for receiving container PTY master FD from `runc`.
- Important symbols/configuration: `NewConsoleSocket`, `NewTempConsoleSocket`, `Socket.ReceiveMaster`, low-level `recvFd` via SCM_RIGHTS, sticky-bit chmod in runtime dir.
- Dependencies: `net.Unix*`, `golang.org/x/sys/unix`, `github.com/containerd/console`.
- Integration role: Enables interactive TTY attach workflows for create/exec/restore with console sockets.
- Risks: Strict checks in `recvFd` can fail on unexpected payload shape; socket lifecycle cleanup relies on `Close`; temp dir permissions assumptions may vary by host.
- Study notes: `ReceiveMaster` blocks until sender connects; caller must handle sequencing with `runc` lifecycle.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/container.go`
- Purpose: Data model for `runc state/list` JSON.
- Important symbols/configuration: `Container` fields (`ID`, `Pid`, `Status`, `Bundle`, `Rootfs`, `Created`, `Annotations`).
- Dependencies: `time.Time` JSON decoding expectations.
- Integration role: Shared DTO returned by `List` and `State`.
- Risks: Field/tag changes in upstream `runc` JSON could break decode assumptions.
- Study notes: Simple schema carrier with no logic.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/events.go`
- Purpose: Event and stats schema for `runc events`.
- Important symbols/configuration: `Event` (`Type`, `ID`, `Stats`, non-JSON `Err`), nested `Stats` structs (`Cpu`, `Memory`, `Blkio`, `Pids`, `Hugetlb`).
- Dependencies: JSON shape emitted by runtime.
- Integration role: Decoding target for `Stats()` and streaming `Events()`.
- Risks: Schema drift across runtime versions may silently zero fields or decode partially.
- Study notes: `Err` is local transport/decode error channel, distinct from runtime event payloads.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/io.go`
- Purpose: Abstracts stdio/pipe/null I/O wiring for `runc` subprocesses.
- Important symbols/configuration: `IO` interface, `StartCloser`, `IOOpt`/`IOOption`, `pipeIO`, `stdio`, `nullIO`, `NewPipeIO`, `NewSTDIO`, `NewNullIO`.
- Dependencies: `os.Pipe`, `exec.Cmd` stream assignment.
- Integration role: Used by create/exec/restore/run option structs to attach user-selected IO model.
- Risks: Misuse of `CloseAfterStart` can leak FDs or deadlock streams; `nullIO` intentionally drops stdin.
- Study notes: `pipeIO.Set` uses opposite pipe ends for child vs caller; read/write direction matters.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/io_unix.go`
- Purpose: Unix implementation of `newPipeIO` with ownership adjustments.
- Important symbols/configuration: `unix.Fchown` on pipe ends, configurable open flags, darwin-specific EINVAL workaround with debug log.
- Dependencies: `golang.org/x/sys/unix`, `logrus`, runtime GOOS.
- Integration role: Ensures container-side stdio pipes are owned by requested uid/gid where supported.
- Risks: Ownership set failures hard-fail on non-darwin; darwin silently ignores chown failure (potential permission surprises).
- Study notes: Deferred cleanup closes already-created pipes on partial construction failure.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/io_windows.go`
- Purpose: Windows stub for pipe IO creation.
- Important symbols/configuration: Build tag `windows`; `newPipeIO` returns `not implemented`.
- Dependencies: None beyond stdlib `errors`.
- Integration role: Explicitly marks unsupported path while preserving cross-platform compile.
- Risks: Callers expecting pipe IO on Windows will fail at runtime.
- Study notes: Feature gating is runtime-error based, not compile-time API removal.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/monitor.go`
- Purpose: Process lifecycle monitor abstraction around `exec.Cmd` start/wait/exit reporting.
- Important symbols/configuration: `ProcessMonitor` interface, global `Monitor`, `Start`, `StartLocked`, `Wait`, `Exit{Timestamp,Pid,Status}`.
- Dependencies: `exec`, goroutines/channels, `runtime.LockOSThread`, `syscall.WaitStatus`.
- Integration role: Shared mechanism used by all command execution paths in `runc.go`.
- Risks: `StartLocked` can contribute to thread starvation when `GOMAXPROCS`/thread availability is constrained; default status fallback `255` may mask signal-specific details.
- Study notes: Designed to avoid races with external SIGCHLD handlers in daemon environments.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/runc.go`
- Purpose: Core client API mapping Go calls to `runc` CLI operations.
- Important symbols/configuration: `Runc` struct config (`Root`, `Debug`, `LogFormat`, `PdeathSignal`, `Rootless`, `ExtraArgs`), lifecycle methods (`Create/Start/Run/Delete/Kill/Exec/Restore/Checkpoint`), observability (`Stats/Events/Ps/Top/Version/Features`), option structs (`CreateOpts`, `ExecOpts`, `CheckpointOpts`, `RestoreOpts`, etc.), `cmdOutput/runOrError`, `ExitError`.
- Dependencies: External `runc` binary CLI contract, OCI specs (`specs-go`), runtime-spec features schema.
- Integration role: Main vendored integration point containerd uses to control OCI runtime processes.
- Risks: Heavy dependence on exact CLI flags/output formats; `RestoreOpts.args` uses `-no-subreaper` (single dash) which may be a flag typo depending on runtime expectations; `parseVersion` never returns `ErrParseRuncVersion` despite variable existing; command errors may collapse nuanced failure causes into exit status.
- Study notes: Pattern is thin-wrapper plus JSON decode; review methods that marshal temp files/stdin for update/exec for security and cleanup behavior.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/go-runc/utils.go`
- Purpose: Utility helpers for pid parsing, buffer pooling, ASCII field splitting, and `ps` table parsing.
- Important symbols/configuration: `ReadPidFile`, `bytesBufferPool` (`getBuf`/`putBuf`), `fieldsASCII`, `ParsePSOutput`.
- Dependencies: `sync.Pool`, formatting conventions of runtime `ps --format table`.
- Integration role: Supports performance (buffer reuse) and process-list parsing for `Top`.
- Risks: `ParsePSOutput` assumes valid header and `PID` column presence; malformed/empty output can panic via index usage; `ReadPidFile` does not trim whitespace before `Atoi`.
- Study notes: `fieldsASCII` intentionally avoids Unicode whitespace semantics for predictable CLI parsing.

