# Research: sources/virtualization-containers/podman/cmd/podman/machine/machine_unsupported.go

Source group: `group-034574-344e5032cbe9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/cmd/podman/machine/client9p.go`
- **Purpose:** Hidden Linux-only helper command `client9p PORT DIR` that mounts a host-served 9p filesystem inside the VM via vsock FD passing.
- **Important symbols/config:** `client9pCommand`, `remoteDirClient`, `client9p(portNum, mountPath)`, retry loop (`retries=20`, `250ms` backoff), `mount -t 9p -o trans=fd,rfdno=3,wfdno=3,version=9p2000.L`.
- **Dependencies:** `mdlayher/vsock`, `os/exec` (`mount` binary), Cobra/registry, logrus.
- **Integration role:** Internal bridge for host<->VM directory sharing in Podman machine workflows.
- **Risks/study notes:** Comment says “5 retries” but code does 20; depends on external `mount` command and kernel 9p support; FD handling via `SyscallConn.Control` is low-level and brittle.

### `sources/virtualization-containers/podman/cmd/podman/machine/cp.go`
- **Purpose:** `podman machine cp` for host↔VM secure copy.
- **Important symbols/config:** `cpOpts {Quiet, IsSrc}`, `copy.ParseSourceAndDestination`, Windows-path override via `specgen.IsHostWinPath`, `resolveMachineName`, `machine.LocalhostSSHCopy`.
- **Dependencies:** `pkg/copy`, `pkg/machine`, `pkg/machine/shim`, machine state enums/events.
- **Integration role:** CLI adapter around SSH-based copy, enforcing one machine endpoint and running-state checks.
- **Risks/study notes:** Known Windows drive-letter ambiguity workaround is partial; `cpOpts.IsSrc` is global mutable state; operation hard-fails if VM not running.

### `sources/virtualization-containers/podman/cmd/podman/machine/info.go`
- **Purpose:** `podman machine info` outputs host/machine metadata (YAML default, JSON/template optional).
- **Important symbols/config:** `infoCmd`, `inFormat`, `info()`, `hostInfo()`, fields: arch/os, machine counts, default/current machine, VM type, dirs, events dir.
- **Dependencies:** `entities.MachineInfo`, `report`, `yaml.v3`, machine dirs/config loaders, provider state checks.
- **Integration role:** Read-only status command aggregating config + runtime state across machine definitions.
- **Risks/study notes:** Current machine selection prioritizes running/starting iteration order; no partial-result mode (state lookup errors abort entire command).

### `sources/virtualization-containers/podman/cmd/podman/machine/init.go`
- **Purpose:** `podman machine init` command setup/validation and VM initialization.
- **Important symbols/config:** Large flag surface (`cpus`, `memory`, `disk-size`, `image`, `volume`, `usb`, `provider`, `user-mode-networking`, `tls-verify`, `import-native-ca`, `--now`), `initOpts`, `InitOptionalFlags`, `maxMachineNameSize=30`, `checkMaxMemory`, `checkMaxCPUs`.
- **Dependencies:** provider discovery (`provider.GetAll`), VM existence checks (`shim.VMExists`, `VMExistsOnHyperVisor`), connection config APIs, `shim.Init`.
- **Integration role:** Front-door provisioning flow before `start`; also handles privileged relaunch success signal (`define.ErrRelaunchSucceeded`).
- **Risks/study notes:** Extensive global option state; several behavior flags depend on `Flags().Changed` semantics; name/connection/provider collision checks are critical and easy regression points.

### `sources/virtualization-containers/podman/cmd/podman/machine/inspect.go`
- **Purpose:** `podman machine inspect [MACHINE...]` returns detailed machine structs (JSON default or template).
- **Important symbols/config:** `inspectFlag.format`, loop over args/default machine, build `machine.InspectInfo` with connection info, resources, SSH, state, rosetta, user-mode net.
- **Dependencies:** `shim.VMExists`, provider `State`/`GetRosetta`, env dir discovery, report formatter.
- **Integration role:** Per-machine deep metadata endpoint for scripting and diagnostics.
- **Risks/study notes:** Mixed error behavior (some per-machine errors accumulated, others return immediately); output is array even for single machine.

### `sources/virtualization-containers/podman/cmd/podman/machine/list.go`
- **Purpose:** `podman machine list|ls` across all providers with human or JSON/template output.
- **Important symbols/config:** `listFlag {format,noHeading,quiet}`, `shim.List`, converters `toMachineFormat`/`toHumanFormat`, default-connection marker (`*`).
- **Dependencies:** provider registry (`provider.GetAll`), report engine, docker units helpers, entities list reporter.
- **Integration role:** Cross-provider inventory view and default-machine visibility.
- **Risks/study notes:** Second sort comparator (`func(i, _ int) bool`) ignores `j` and can violate sort ordering expectations; default flag description says “Format volume output” (copy/paste typo).

### `sources/virtualization-containers/podman/cmd/podman/machine/machine.go`
- **Purpose:** Defines top-level `podman machine` command, provider pre-run wiring, completion helpers, and machine event socket publishing.
- **Important symbols/config:** `machineCmd`, package-level `json = registry.JSONLibrary()`, `machineProvider`, `machinePreRunE`, `newMachineEvent`, `resolveEventSock`, `closeMachineEvents`.
- **Dependencies:** Cobra registry, provider/env/vmconfigs loaders, rootless runtime dir utility, libpod events.
- **Integration role:** Core command hub used by nearly all machine subcommands; central event-emission plumbing.
- **Risks/study notes:** Global mutable sockets/provider state; if `eventSockDir()` fails, `WalkDir` still runs with possibly empty path (worth hardening); build tag excludes `darwin/amd64` but includes `arm64`.

### `sources/virtualization-containers/podman/cmd/podman/machine/machine_unix.go`
- **Purpose:** Unix implementation helpers for socket detection and rootless enforcement.
- **Important symbols/config:** `isUnixSocket(file os.DirEntry)`, `rootlessOnly`.
- **Dependencies:** `pkg/rootless`.
- **Integration role:** Shared platform guard used in pre-run checks and socket scanning.
- **Risks/study notes:** Root execution is blocked for machine commands on Unix-like platforms by design.

### `sources/virtualization-containers/podman/cmd/podman/machine/machine_unsupported.go`
- **Purpose:** Prevents registering machine command on unsupported architectures (`!amd64 && !arm64`).
- **Important symbols/config:** no-op `init()`.
- **Dependencies:** none.
- **Integration role:** Compile-time feature gating.
- **Risks/study notes:** Silent omission behavior; users on unsupported arch won’t see `machine` command.

### `sources/virtualization-containers/podman/cmd/podman/machine/machine_windows.go`
- **Purpose:** Windows-specific implementations of socket detection and rootless guard.
- **Important symbols/config:** `isUnixSocket` checks `*.sock` suffix; `rootlessOnly` no-op.
- **Dependencies:** stdlib only.
- **Integration role:** Enables shared machine codepaths on Windows despite Go socket mode limitations.
- **Risks/study notes:** `.sock` suffix heuristic may misclassify non-socket files.

### `sources/virtualization-containers/podman/cmd/podman/machine/os.go`
- **Purpose:** Registers `podman machine os` subcommand namespace.
- **Important symbols/config:** `OSCmd` with `validate.SubCommandExists`.
- **Dependencies:** Cobra registry/validate.
- **Integration role:** Parent command container for OS-management subcommands elsewhere.
- **Risks/study notes:** No direct behavior here; functionality depends on child commands.

### `sources/virtualization-containers/podman/cmd/podman/machine/reset.go`
- **Purpose:** `podman machine reset` removes all machines/config/data/images.
- **Important symbols/config:** `resetOptions.Force`, provider permission/install warnings, interactive confirmation, `shim.Reset`.
- **Dependencies:** provider utilities, machine listing, tabwriter output.
- **Integration role:** Global cleanup/destructive maintenance path across providers.
- **Risks/study notes:** High-impact operation; warning flow intentionally allows continuing with partial provider visibility if lacking admin perms.

### `sources/virtualization-containers/podman/cmd/podman/machine/rm.go`
- **Purpose:** `podman machine rm [MACHINE]` removes one machine.
- **Important symbols/config:** `destroyOptions` (`force`, `save-ignition`, `save-image`, hidden `reexec`), default machine fallback.
- **Dependencies:** `shim.VMExists`, `shim.Remove`, relaunch sentinel `define.ErrRelaunchSucceeded`, events.
- **Integration role:** Standard per-machine deletion path with optional artifact retention.
- **Risks/study notes:** Destructive semantics depend on flag defaults; elevated relaunch success is treated as non-error.

### `sources/virtualization-containers/podman/cmd/podman/machine/server9p.go`
- **Purpose:** Hidden Windows helper `server9p` that serves host dirs over 9p/hvsock and exits when a target PID dies.
- **Important symbols/config:** `--serve path:GUID` repeated, `remoteDirServer`, `fileserver.StartShares`, process liveness loop via gopsutil.
- **Dependencies:** `pkg/fileserver`, `gopsutil/process`, Cobra.
- **Integration role:** Host-side counterpart to VM-side 9p mount client.
- **Risks/study notes:** Share parsing relies on colon-splitting and recombining path segments; error text references `--share` though flag is `--serve`; no advanced lifecycle controls beyond PID polling.

### `sources/virtualization-containers/podman/cmd/podman/machine/set.go`
- **Purpose:** `podman machine set` updates mutable machine settings.
- **Important symbols/config:** `SetFlags` + `setOpts`, changed-flag gating, conversions to `strongunits` for memory/disk, `checkMaxCPUs`/`checkMaxMemory`.
- **Dependencies:** `shim.VMExists`, `shim.Set`, machine define options.
- **Integration role:** Post-provision tuning endpoint for resource and behavior flags.
- **Risks/study notes:** Only explicitly changed flags are applied; global option structs mean tests/multi-invocation contexts should ensure reset.

### `sources/virtualization-containers/podman/cmd/podman/machine/ssh.go`
- **Purpose:** `podman machine ssh [NAME] [COMMAND...]` into machine, with optional username.
- **Important symbols/config:** `sshOpts`, VM name disambiguation logic, running-state check, rootful->`root` username override, `machine.LocalhostSSHShell`.
- **Dependencies:** `shim.VMExists`, machine state enums, OS exec error handling.
- **Integration role:** Primary interactive/command execution path into managed VM.
- **Risks/study notes:** Arg parsing is intentionally permissive but subtle (first arg may be machine name or command); global `sshOpts` mutation can retain state in long-lived process/test scenarios.

### `sources/virtualization-containers/podman/cmd/podman/machine/start.go`
- **Purpose:** `podman machine start [MACHINE]`.
- **Important symbols/config:** `startOpts` (`no-info`, `quiet`), `setDefaultSystemConn` and `processSystemConnUpdate`, event emission on success.
- **Dependencies:** `shim.VMExists`, `shim.Start`, events.
- **Integration role:** Boot entrypoint coordinating startup and optional default-connection update.
- **Risks/study notes:** `NoInfo` is forced true when `quiet`; update-connection tri-state behavior (`nil` when unchanged) matters for backend defaults.

### `sources/virtualization-containers/podman/cmd/podman/machine/stop.go`
- **Purpose:** `podman machine stop [MACHINE]`.
- **Important symbols/config:** default machine fallback, `shim.Stop(..., false)`, success message + stop event.
- **Dependencies:** `shim.VMExists`, `shim.Stop`, events.
- **Integration role:** Controlled VM shutdown command.
- **Risks/study notes:** TODO indicates default-machine behavior/history still imperfect; otherwise straightforward lifecycle endpoint.

