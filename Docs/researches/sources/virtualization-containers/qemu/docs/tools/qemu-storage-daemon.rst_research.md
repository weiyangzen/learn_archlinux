# Research: sources/virtualization-containers/qemu/docs/tools/qemu-storage-daemon.rst

Source group: `group-036187-f5d00d3dc414`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/docs/tools/index.rst`
- Purpose: Top-level index page for QEMU “tools” docs; establishes this section as standalone utilities outside core VM runtime docs.
- Important symbols/configuration: Sphinx anchor `.. _Tools:` and `toctree` with `:maxdepth: 2` including `qemu-img`, `qemu-storage-daemon`, `qemu-nbd`, `qemu-pr-helper`, `qemu-trace-stap`, `qemu-vmsr-helper`, `qemu-vnc`.
- Dependencies: Sphinx/reStructuredText doc build pipeline and presence of referenced `.rst` pages.
- Integration role: Navigation hub that defines doc IA for operational tooling around images, exports, tracing, and helper daemons.
- Risks: Broken doc navigation if filenames or anchors drift; missing toctree entries can hide tools from generated docs.
- Study notes: Treat as manifest of supported “tool” surfaces; useful starting point for feature-to-tool mapping.

### `sources/virtualization-containers/qemu/docs/tools/qemu-img.rst`
- Purpose: Full CLI reference for `qemu-img` offline disk-image lifecycle operations (create/convert/check/rebase/snapshot/etc.).
- Important symbols/configuration: Global flags (`--object`, `--image-opts`, `-U`, cache modes, tracing), rich subcommands (`check`, `convert`, `measure`, `map`, `rebase`, `resize`, etc.), and format option sets (`raw`, `qcow2`, plus compatibility formats).
- Dependencies: QEMU block layer, image drivers, QAPI schemas (`ImageInfo`, `ImageCheck`, `BlockMeasureInfo`), host FS semantics (sparse files, `posix_fallocate`), optional Linux capabilities/features (`io_uring`, btrfs NOCOW).
- Integration role: Canonical low-level image management tool used by operators, CI pipelines, and storage workflows complementary to `qemu-nbd`/`qemu-storage-daemon`.
- Risks: Explicit warning about touching in-use images; unsafe modes (`rebase -u`, repair modes, out-of-order writes, shrink without guest FS prep) can corrupt data; legacy qcow/qcow2 encryption is documented as cryptographically weak.
- Study notes: Focus on safety boundaries (`-n`, `-u`, `--force-share`, `--target-is-zero`), machine-readable outputs (`--output=json`), and backing-chain semantics for automation correctness.

### `sources/virtualization-containers/qemu/docs/tools/qemu-nbd.rst`
- Purpose: Reference for `qemu-nbd` as NBD server/client and Linux `/dev/nbdX` attach/detach utility.
- Important symbols/configuration: Server/client socket options (`--port`, `--bind`, `--socket`), export controls (`--read-only`, `--shared`, `--export-name`, `--description`), metadata contexts (`--allocation-depth`, `--bitmap`), security (`--tls-creds`, `--tls-authz`, `--tls-hostname`, `--object`), lifecycle (`--persistent`, `--fork`, `--pid-file`), and Linux connect/disconnect (`-c`, `-d`).
- Dependencies: NBD protocol, QEMU block drivers, Linux kernel NBD client for `/dev/nbdX`, TLS credential/authz objects, optional system capabilities/root for device binding.
- Integration role: Bridges image files/block nodes to network block consumers and host kernel block devices; also useful as remote-export inspection client (`--list`).
- Risks: Kernel attack surface warning when mounting untrusted guest images through `/dev/nbd`; insecure defaults if no TLS/auth; incompatible option combinations around list mode/export-specific flags.
- Study notes: Distinguish three modes early (serve, kernel attach, list client); pay attention to snapshot/export-readonly combinations and metadata context exposure for backup tooling.

### `sources/virtualization-containers/qemu/docs/tools/qemu-pr-helper.rst`
- Purpose: Documents privileged helper for SCSI persistent reservation passthrough used by clustered/shared-storage VM setups.
- Important symbols/configuration: Daemon/socket controls (`--daemon`, `--pidfile`, `--socket`), privilege drop (`--user`, `--group`), verbosity, trace flag, systemd socket activation example.
- Dependencies: QEMU `scsi-block`/`scsi-generic` passthrough path, host SCSI PR support, service manager (often systemd).
- Integration role: Security boundary component: QEMU forwards PR requests to helper instead of requiring QEMU process full privileges.
- Risks: Misconfiguration can break cluster reservation semantics; helper socket exposure and privilege handling are sensitive.
- Study notes: Read alongside QEMU “persistent reservation managers” manual section; deployment is service-oriented, not ad hoc per-VM.

### `sources/virtualization-containers/qemu/docs/tools/qemu-storage-daemon.rst`
- Purpose: Reference for `qemu-storage-daemon` as long-running, QMP-controlled storage service without guest CPU emulation.
- Important symbols/configuration: Core config primitives (`--blockdev`, `--chardev`, `--monitor`, `--object`), export surfaces (`--export` types `nbd`, `vhost-user-blk`, `fuse`, `vduse-blk`), server setup (`--nbd-server`), process controls (`--pidfile`, `--daemonize`).
- Dependencies: QMP protocol (`qemu-storage-daemon-qmp-ref`), QEMU block graph, char devices, optional TLS/authz objects, kernel/user-space stacks for vhost-user, FUSE, VDUSE/vDPA.
- Integration role: Central composable storage plane for orchestration systems needing block jobs/exports with API control and long process lifetime.
- Risks: Same concurrent-image-modification corruption warning; startup sequencing matters (pidfile indicates readiness); export type misconfiguration can create security or availability faults.
- Study notes: Model it as “block graph + export frontends + QMP control plane”; examples show robust FD-passing startup patterns to avoid racey socket readiness checks.

### `sources/virtualization-containers/qemu/docs/tools/qemu-trace-stap.rst`
- Purpose: Wrapper CLI to trace QEMU probes through SystemTap.
- Important symbols/configuration: Global `-v`; commands `list BINARY PATTERN...` and `run [--pid PID] BINARY PATTERN...`; wildcard pattern behavior and requirement of at least one pattern for `run`.
- Dependencies: Installed SystemTap runtime (`stap`), QEMU binaries exposing probes, PATH/binary resolution.
- Integration role: Observability aid for live/debug tracing of QEMU internals across existing and future processes.
- Risks: Broad probe selection can overflow trace buffers (explicitly noted); tracing overhead and privilege/runtime requirements from SystemTap.
- Study notes: Use `list` to tighten probe scope before `run`; PID scoping is key for noisy multi-QEMU hosts.

### `sources/virtualization-containers/qemu/docs/tools/qemu-vmsr-helper.rst`
- Purpose: Documents privileged helper for virtual RAPL MSR access so guests can interact with power/energy metrics via QEMU.
- Important symbols/configuration: Same operational surface as PR helper (`--daemon`, `--pidfile`, `--socket`, `--user`, `--group`, verbosity, tracing), plus systemd socket activation pattern.
- Dependencies: Host privileged MSR access (`CAP_SYS_RAWIO`), QEMU RAPL MSR support path, service manager.
- Integration role: Privilege separation mechanism allowing QEMU to delegate sensitive MSR access to a controlled helper.
- Risks: Incorrect privilege/socket setup can expose raw hardware interfaces or break telemetry behavior.
- Study notes: Operationally parallels `qemu-pr-helper`; study both as a helper-daemon pattern reused in QEMU for privileged operations.

### `sources/virtualization-containers/qemu/docs/tools/qemu-vnc.rst`
- Purpose: Standalone VNC server that proxies display/input/audio/clipboard/console via QEMU D-Bus display instead of QEMU listening on VNC directly.
- Important symbols/configuration: D-Bus targeting (`--dbus-address`, `--dbus-p2p-fd`, `--bus-name`, `--wait`), VNC endpoints (`--vnc-addr`, `--websocket`), auth/security (`--password`, systemd `vnc-password` credential, `--tls-creds`, `--tls-authz`, `--sasl`, `--sasl-authz`, `--object`), sharing policy (`--share`), console exposure (`--vt-chardev`, `--no-vt`), codec behavior (`--lossy`, `--non-adaptive`).
- Dependencies: QEMU D-Bus display and dbus-vnc interfaces, VNC/RFB clients, optional TLS PKI, SASL stack, optional systemd credential injection.
- Integration role: Decouples remote-access serving from VM process lifecycle/network binding; enables flexible auth/TLS policy and externalized VNC management.
- Risks: Weak/no auth if misconfigured; mutually exclusive D-Bus connection modes can be misused; exposing monitor/serial chardevs over VNC may widen attack surface.
- Study notes: Clarify connection mode first (bus vs p2p), then layer transport security/auth; password flow differs between runtime `SetPassword` and systemd credential bootstrap.

