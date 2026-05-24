# Research: sources/virtualization-containers/podman/pkg/machine/wsl/machine_unsupported.go

Source group: `group-034760-728df9751ceb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/machine/wsl/declares.go`
**Purpose**
- Central constant/template registry for WSL machine provisioning on Windows: shell scripts, systemd units, WSL config snippets, socket paths, and Windows error codes.

**Important symbols/config**
- Install/version constants: `ErrorSuccessRebootInitiated`, `ErrorSuccessRebootRequired`, `currentMachineVersion`.
- Provisioning templates: `configServices`, `sudoers`, `containersConf`, `bootstrap`, `profile`, `enterns`, `waitTerm`.
- WSL/user-mode network config: `wslConf`, `wslConfUserNet`, `resolvConfUserNet`.
- Bind-mount/service wiring: `bindMount*`, `configBindServices`, `overrideSocketGroup`, path constants (`userSystemdPath`, `sysSystemdPath`, etc.).
- Binary/socket identifiers: `gvProxy`, `winSSHProxy`, `pipePrefix`, `globalPipe`, `rootfulSock`, `rootlessSock`.

**Dependencies**
- Consumed by runtime logic in `machine.go`, `stubber.go`, `usermodenet.go` via `fmt.Sprintf`/`withUser` substitutions and `wslPipe`.

**Integration role**
- Acts as declarative substrate for cross-file behavior; operational code injects user/dist values and writes these into guest filesystem.

**Risks**
- String-template shell scripts are brittle (quoting, idempotency, path assumptions, permissions).
- Placeholder replacement (`[USER]`, `%[1]s`) can misbehave if input is unexpected.
- Large inline shell payloads are hard to test and review.

**Study notes**
- Map each template to the writer/caller function to understand lifecycle.
- Check idempotency assumptions (append vs overwrite, repeated init/set operations).

---

## `sources/virtualization-containers/podman/pkg/machine/wsl/filelock.go`
**Purpose**
- Windows-only exclusive file lock helper for user-mode networking coordination.

**Important symbols/config**
- `fileLock{file *os.File}`
- `lockFile(path)` uses `os.O_CREATE|os.O_TRUNC|os.O_RDWR` and `windows.LockFileEx` across full 64-bit range.
- `(*fileLock).unlock()` calls `windows.UnlockFileEx`, closes file, nils pointer.

**Dependencies**
- `golang.org/x/sys/windows` Win32 lock APIs; standard `os`, `io/fs`, `math`.

**Integration role**
- Used by networking control paths (see `obtainUserModeNetLock`) to serialize start/stop/refcount mutations.

**Risks**
- Opens with truncate every lock attempt; safe for dedicated lock files but unsafe if reused elsewhere.
- Blocking semantics can stall callers if lock is held indefinitely.
- No timeout/cancellation mechanism.

**Study notes**
- Confirm all call sites defer `unlock()` and avoid lock-order deadlocks.
- Verify expected behavior across process crashes (handle close releases lock).

---

## `sources/virtualization-containers/podman/pkg/machine/wsl/machine.go`
**Purpose**
- Core WSL machine lifecycle utilities: provision/unprovision distro, configure guest OS, execute WSL commands, detect state, and bootstrap WSL feature installation.

**Important symbols/config**
- `ErrWslNotSupported` for HCS/virtualization feature failures.
- Provisioning: `provisionWSLDist`, `unprovisionWSL`, `configureSystem`, `configureBindMounts`, `installScripts`, `createKeys`.
- WSL feature/bootstrap: `attemptFeatureInstall`, `launchElevate`, `installWsl`, `reboot` path usage.
- Command wrappers: `wslCmd`, `wslInvoke`, `wslPipe`, `runCmdPassThrough*`.
- State checks: `getAllWSLDistros`, `isSystemdRunning`, `isRunning`, `terminateDist`, `unregisterDist`.

**Dependencies**
- Podman machine packages (`env`, `vmconfigs`, `ignition`, `define`, `wutil`, `windows` utils), plus OS/exec/io/logging helpers.

**Integration role**
- Shared operational backend for `WSLStubber` methods; orchestrates guest mutation and host-side feature enablement.

**Risks**
- Heavy shell command composition against guest as root; failures are runtime-only.
- Output parsing for error detection is string-based and locale/format sensitive.
- Writes security-sensitive files (`sudoers`, SSH keys, systemd units) with minimal structural validation.
- Mixed interactive/non-interactive flows (message boxes, elevated relaunch) complicate automation.

**Study notes**
- Trace init path in order: import → system config → scripts → keys → terminate.
- Review idempotency and rollback behavior when intermediate steps fail.

---

## `sources/virtualization-containers/podman/pkg/machine/wsl/machine_unsupported.go`
**Purpose**
- Non-Windows build stub ensuring package presence behind build tags.

**Important symbols/config**
- Only `//go:build !windows` and `package wsl`; no runtime symbols.

**Dependencies**
- None beyond Go build constraints.

**Integration role**
- Prevents Windows-specific implementation from compiling on unsupported platforms.

**Risks**
- None in-file; behavior depends on other platform-specific files supplying required APIs.

**Study notes**
- Useful only for build graph completeness analysis.

---

## `sources/virtualization-containers/podman/pkg/machine/wsl/stubber.go`
**Purpose**
- Implements WSL provider/stubber behavior for Podman machine interface: create/start/stop/state/remove/networking/provider attrs.

**Important symbols/config**
- Type: `WSLStubber`.
- Lifecycle methods: `CreateVM`, `StartVM`, `StopVM`, `State`, `Remove`.
- Networking hooks: `StartNetworking`, `PostStartNetworking`, `StopHostNetworking`, `UseProviderNetworkSetup`.
- Settings mutation: `SetProviderAttrs` (rootful toggle, user-mode networking toggle constraints).
- Uses cleanup callbacks (`machine.CleanUp`) during create.

**Dependencies**
- `machine`, `define`, `vmconfigs`, `ignition`, `env`, `wutil`, Windows helper packages, and `usermodenet`/`machine` helpers.

**Integration role**
- Primary adapter between generic Podman machine control plane and WSL-specific mechanics in sibling files.

**Risks**
- Create path is multi-step and side-effect heavy; partial failure cleanup must stay correct.
- `SetProviderAttrs` disallows many changes; caller UX depends on clear error handling.
- Stop flow relies on `enterns systemctl exit` and fallback terminate; possible race/warn-only paths.

**Study notes**
- Compare interface contract expectations in parent machine package to ensure method semantics align.
- Inspect start/stop ordering relative to proxy and user-mode networking lifecycle.

---

## `sources/virtualization-containers/podman/pkg/machine/wsl/usermodenet.go`
**Purpose**
- Manages shared WSL user-mode networking distribution and gvproxy/gvforwarder runtime for machines opting into user-mode networking.

**Important symbols/config**
- `gvForwarderPath`.
- Startup/teardown scripts: `startUserModeNet`, `stopUserModeNet`.
- Compatibility guard: `verifyWSLUserModeCompat`.
- Runtime ops: `startUserModeNetworking`, `stopUserModeNetworking`, `launchUserModeNetDist`, `installUserModeDist`.
- Shared-state bookkeeping: lock file (`obtainUserModeNetLock`), entries dir (`add/remove/cleanupAndCountNetEntries`), resolv.conf rewriting (`createUserModeResolvConf`), per-dist mode toggle (`changeDistUserModeNetworking`).

**Dependencies**
- `config.Default().FindHelperBinary` for `gvproxy.exe`, WSL command helpers, specgen path conversion, env data dirs, lock helper from `filelock.go`.

**Integration role**
- Extends baseline WSL machine behavior with optional network mode and reference-counted shared network VM lifecycle.

**Risks**
- Route/resolv.conf manipulation is fragile; failed teardown can leave networking altered.
- Entry-file refcount model can drift on abrupt exits despite cleanup attempts.
- Single shared user-mode net instance limits concurrency by design; lock contention/serialization required.

**Study notes**
- Validate exit-code mapping (2/3/42) end-to-end for operator diagnostics.
- Examine crash-recovery path (`cleanupAndCountNetEntries`) for stale state handling.

---

## `sources/virtualization-containers/podman/pkg/machine/wsl/util_windows.go`
**Purpose**
- Windows-specific OS utilities: version comparison, reboot orchestration, RunOnce relaunch registration, UTF-16 encoding helper.

**Important symbols/config**
- Version/reboot constants: `rebootPrivilege`, `rebootReason`, `rebootFlags`.
- `winVersionAtLeast` via `RtlGetNtVersionNumbers`.
- `reboot()` flow: serialize relaunch command, write `podman-relaunch.dat`, set RunOnce command, optional `wt.exe` launch path, invoke `ExitWindowsEx`.
- `addRunOnceRegistryEntry`, `encodeUTF16Bytes`.

**Dependencies**
- Win32 packages (`windows`, `registry`, `go-winio`), Podman Windows util package, homedir/fileutils helpers.

**Integration role**
- Supports WSL feature-install/elevation flow in `machine.go` by enabling reboot-and-resume behavior.

**Risks**
- RunOnce and command-length/path assumptions can fail in edge environments.
- Reboot flow is invasive; partial failure may leave stale relaunch artifacts.
- Depends on Windows privilege elevation correctness and user interaction.

**Study notes**
- Check cleanup/robustness around comm file lifecycle and repeated interrupted installs.
- Verify expected behavior when Windows Terminal is absent or path unavailable.

