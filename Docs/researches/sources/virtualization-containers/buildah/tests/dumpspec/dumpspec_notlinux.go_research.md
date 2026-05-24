# Research: sources/virtualization-containers/buildah/tests/dumpspec/dumpspec_notlinux.go

Source group: `group-027590-3befb886703c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/tests/dumpspec/dumpspec.go`

- **Purpose**: Implements a fake OCI runtime CLI (`dumpspec`) for Buildah tests, emulating a narrow subset of runtime lifecycle commands (`create`, `start`, `state`, `kill`, `delete`) and a reexec child path (`dumpspec-subproc`).
- **Important symbols/configuration**:
  - `modeType` constants define supported commands.
  - `globalArgs`, `createArgs`, `stateArgs`, `killArgs`, `deleteArgs` mirror runtime-like flags.
  - `PersistentPreRunE` computes runtime root under `--root` or `$XDG_RUNTIME_DIR` or `/tmp/<uid>/dumpspec`, maps container name via `mapToContainerID`.
  - `create` stores `config.json`, initializes OCI `State`, starts child via `getStarter(...)`, and waits for `"OK"` on FD pipe.
  - `start`/`kill` use marker files (`start`, `kill`) via atomic writes; `state` streams saved state file; `delete` removes container dir.
  - `subproc()` re-loads config/state, updates lifecycle status (`created` -> `running` -> `stopped`), optionally sends console FD, waits for `start` marker, then outputs either whole config or queried JSON subpaths from `spec.Process.Args`.
  - `waitForFile()` polls for non-empty files every 100ms.
- **Dependencies**:
  - CLI/logging: `cobra`, `logrus`.
  - OCI types: `github.com/opencontainers/runtime-spec/specs-go`.
  - Podman/storage helpers: `reexec`, `ioutils.AtomicWriteFile`.
  - OS/syscall/time/json primitives.
- **Integration role**: Test harness runtime shim used to validate Buildah/runtime interactions without full runtime semantics.
- **Risks/edge cases**:
  - `waitForFile()` is unbounded polling; can hang indefinitely.
  - JSON path traversal in `subproc` indexes slices without bounds checks (`s[i]`), can panic on invalid index.
  - `kill` writes requested signal to file but does not deliver a real signal.
  - Many flags are accepted but effectively ignored (compatibility surface vs behavior mismatch).
  - `mapToContainerID` can create collisions for different non-alnum encodings.
- **Study notes**:
  - Behavior is file-synchronization-driven, not process-supervision-driven.
  - Reexec split is core: parent CLI orchestrates; child does lifecycle/status simulation and output.

---

### FILE: `sources/virtualization-containers/buildah/tests/dumpspec/dumpspec_linux.go`

- **Purpose**: Linux-specific child launcher that applies namespace/user mapping behavior from OCI spec.
- **Important symbols/configuration**:
  - `getStarter(...)` returns `interface{ Start() error }`, built with `unshare.Command(...)`.
  - Maps OCI namespace entries to clone flags (`CLONE_NEWUSER`, `NEWNET`, `NEWNS`, `NEWIPC`, `NEWUTS`, `NEWCGROUP`).
  - Clones `UIDMappings`/`GIDMappings` into command.
  - Prepends `extraFile` into `cmd.ExtraFiles` so FD 3 protocol works.
- **Dependencies**:
  - `go.podman.io/storage/pkg/unshare`, `syscall`, Go `slices`.
  - OCI spec types.
- **Integration role**: Provides Linux runtime-like isolation behavior for the reexec child during tests.
- **Risks/edge cases**:
  - Namespace handling only covers listed types; other spec fields are ignored.
  - Success depends on host kernel/userns permissions.
- **Study notes**:
  - This file is the main realism layer versus non-Linux fallback.

---

### FILE: `sources/virtualization-containers/buildah/tests/dumpspec/dumpspec_notlinux.go`

- **Purpose**: Non-Linux launcher fallback with no namespace/unshare semantics.
- **Important symbols/configuration**:
  - `getStarter(...)` uses `exec.Command(subprocName, ...)`.
  - Wires stdio and optional `ExtraFiles`.
- **Dependencies**:
  - Standard `os/exec`, OCI spec type for signature compatibility.
- **Integration role**: Keeps test utility buildable/runnable off Linux with reduced fidelity.
- **Risks/edge cases**:
  - Behavior diverges from Linux path; namespace-related test expectations won’t be represented.
- **Study notes**:
  - Signature parity with Linux version allows platform-specific build tags to swap behavior cleanly.

---

### FILE: `sources/virtualization-containers/buildah/tests/dumpspec/dumpspec_notunix.go`

- **Purpose**: Windows-specific stub for console FD passing.
- **Important symbols/configuration**:
  - `sendConsoleDescriptor(...)` always returns error.
- **Dependencies**:
  - Standard library only.
- **Integration role**: Explicitly documents unsupported PTY descriptor transport on Windows build target.
- **Risks/edge cases**:
  - Any test path requiring `--console-socket` will fail on this target.
- **Study notes**:
  - Build tags isolate this behavior to `windows`.

---

### FILE: `sources/virtualization-containers/buildah/tests/dumpspec/dumpspec_unix.go`

- **Purpose**: Unix implementation of console-socket PTY handoff.
- **Important symbols/configuration**:
  - `sendConsoleDescriptor(consoleSocket)` allocates PTY/control FDs via internal `pty.GetPtyDescriptors()`.
  - Sends control FD over Unix domain socket with `WriteMsgUnix` + `unix.UnixRights`.
  - Returns PTY side as `*os.File` for child output connection.
  - Uses `closePty` guard to avoid closing returned FD.
- **Dependencies**:
  - `net.UnixConn`, `golang.org/x/sys/unix`, internal Buildah `pty` package, `logrus`.
- **Integration role**: Implements runtime-like console setup when parent requests a console socket.
- **Risks/edge cases**:
  - Unix socket must be available/accepting rights at call time.
  - Error text for socket dial says “allocating pseudo-terminal” (slightly misleading context).
- **Study notes**:
  - Control FD is sent to parent; PTY FD remains with child for IO.

---

### FILE: `sources/virtualization-containers/buildah/tests/dumpspec/notes.md`

- **Purpose**: Behavior/CLI compatibility notes for aligning `dumpspec` with `runc`/`crun`/`runsc` command shapes.
- **Important symbols/configuration**:
  - Documents expected global flags and per-command options.
  - Lists command coverage and intentionally unsupported runtime commands (`checkpoint`, `exec`, `pause`, etc.).
  - Describes lifecycle expectations and state output contract (OCI `State` JSON on stdout for `state`).
- **Dependencies**:
  - Conceptual dependency on OCI runtime CLI conventions and `runtime-spec` state schema.
- **Integration role**: Serves as a reference spec for why `dumpspec` exposes many compatibility flags while implementing minimal behavior.
- **Risks/edge cases**:
  - Notes and implementation can drift (some flags accepted but not functionally implemented).
- **Study notes**:
  - Useful as the intent document when evaluating whether test behavior is “stubbed by design” vs regression.

