# Research: sources/virtualization-containers/moby/contrib/init/systemd/docker.service

Source group: `group-032376-cc4dba313351`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/contrib/init/systemd/docker.service`

### Purpose
Systemd service unit for running Docker Engine (`dockerd`) as a long-lived daemon, with socket activation linkage and automatic restart behavior.

### Important symbols / configuration
- `[Unit]`
  - `After=... docker.socket ... containerd.service ...`: startup ordering after network/socket/container runtime/time targets.
  - `Wants=network-online.target containerd.service`: soft dependency pull-in.
  - `Requires=docker.socket`: hard dependency on the socket unit.
  - `StartLimitBurst=3`, `StartLimitIntervalSec=60`: restart rate limiting window.
- `[Service]`
  - `Type=notify`: expects sd_notify readiness from daemon.
  - `ExecStart=/usr/bin/dockerd -H fd:// --containerd=/run/containerd/containerd.sock`: uses systemd-passed FD socket and external containerd socket.
  - `ExecReload=... HUP $MAINPID`: in-place config reload signal.
  - `TimeoutStartSec=0`: disables startup timeout.
  - `Restart=always`, `RestartSec=2`: persistent self-healing restart policy.
  - `LimitNPROC=infinity`, `LimitCORE=infinity`, `TasksMax=infinity`: avoids systemd task/process limits (comment notes old systemd compatibility for `TasksMax`).
  - `Delegate=yes`: critical for container cgroup subtree management.
  - `KillMode=process`: only kill main daemon process on stop/restart.
  - `OOMScoreAdjust=-500`: reduces OOM kill likelihood.
- `[Install]`
  - `WantedBy=multi-user.target`: normal multi-user boot target enablement.

### Dependencies
- Runtime: `dockerd` binary, `containerd` socket path, systemd notify support.
- Unit-level: `docker.socket`, optionally `firewalld.service`, `containerd.service`, networking/time targets.

### Integration role
Bridges system boot/service lifecycle with Docker daemon lifecycle. Relies on `docker.socket` for API socket creation and FD passing, and on `containerd` as lower-level runtime backend.

### Risks / caveats
- `TimeoutStartSec=0` can mask hangs during startup.
- `Restart=always` may cause restart loops (partially mitigated by start limit).
- `TasksMax=infinity` may not be supported on very old systemd versions (noted inline).
- Cgroup behavior depends on `Delegate=yes`; misconfiguration can break container isolation/accounting.
- Hard-coded containerd socket path can fail if distro/runtime layout differs.

### Study notes
- Compare with distro-packaged Docker units for cgroup driver defaults (`systemd` vs `cgroupfs`) and security hardening deltas.
- Validate how `Type=notify` is implemented in current `dockerd` versions and failure behavior if notify is missing.

---

## `sources/virtualization-containers/moby/contrib/init/systemd/docker.socket`

### Purpose
Systemd socket unit defining Docker API Unix socket and permissions, enabling socket activation and controlled access.

### Important symbols / configuration
- `[Socket]`
  - `ListenStream=/run/docker.sock`: Unix socket endpoint.
  - Comment notes `/var/run/docker.sock` alternative on systems without `/var/run -> /run` symlink.
  - `SocketMode=0660`, `SocketUser=root`, `SocketGroup=docker`: root-owned socket with group-based access control.
- `[Install]`
  - `WantedBy=sockets.target`: enable as part of system socket activation set.

### Dependencies
- Requires systemd socket activation framework.
- Access control assumes existence/management of `docker` group.

### Integration role
Provides the API socket consumed by clients and required by `docker.service` (`Requires=docker.socket` + `-H fd://`). Decouples socket availability from immediate daemon process availability.

### Risks / caveats
- Group membership in `docker` effectively grants privileged Docker API access.
- Incorrect `ListenStream` path breaks daemon/client connection.
- Systems with nonstandard `/var/run` handling may require manual path adjustment (noted inline).

### Study notes
- Review security implications of Docker socket group access in ops policies.
- Check whether rootless Docker setups replace this socket/unit model with user-level systemd units.

