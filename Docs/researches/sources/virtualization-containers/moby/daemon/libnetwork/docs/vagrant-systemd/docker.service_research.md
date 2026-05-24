# Research: sources/virtualization-containers/moby/daemon/libnetwork/docs/vagrant-systemd/docker.service

Source group: `group-032524-b9fba6f6af4a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/docs/vagrant-systemd/docker.service`

### Purpose
Systemd unit file for running the Docker daemon in a Vagrant/systemd setup. It defines startup ordering, socket activation linkage, daemon launch command, and process/resource limits.

### Important symbols / configuration
- `[Unit]`
  - `Description`: Human-readable service label.
  - `Documentation=https://docs.docker.com`: Upstream docs pointer.
  - `After=network.target docker.socket`: Start after basic network and socket unit are up.
  - `Requires=docker.socket`: Hard dependency on socket unit.
- `[Service]`
  - `EnvironmentFile=-/etc/default/docker`: Optional env file (`-` means ignore if missing), used for daemon flags via `DOCKER_OPTS`.
  - `ExecStart=/usr/bin/docker daemon -H fd:// $DOCKER_OPTS`: Starts daemon using inherited file descriptor socket (`fd://`) from systemd socket activation.
  - `MountFlags=slave`: Mount propagation constraint for daemon namespace behavior.
  - `LimitNOFILE=1048576`, `LimitNPROC=1048576`, `LimitCORE=infinity`: Raises fd/process limits and allows core dumps.
- `[Install]`
  - `WantedBy=multi-user.target`: Enable for normal multi-user boot target.

### Dependencies
- Systemd service manager and companion `docker.socket` unit.
- Docker binary at `/usr/bin/docker`.
- Optional `/etc/default/docker` for local runtime customization.
- Network target availability before daemon startup.

### Integration role
Acts as the daemon-side service definition complementing `docker.socket`. Integrates Docker startup into boot lifecycle and allows runtime tuning via env file without editing the unit. The `fd://` host option indicates socket activation workflow rather than direct TCP/UNIX bind here.

### Risks / caveats
- Uses legacy invocation `docker daemon` (modern installs typically use `dockerd`), which may break on newer versions.
- Reliance on `DOCKER_OPTS` from `/etc/default/docker` can create hidden config drift across environments.
- Very high `NOFILE`/`NPROC` limits may be unnecessary or undesirable on constrained hosts.
- `MountFlags=slave` semantics can affect container mount propagation expectations.
- Strong `Requires=docker.socket` means socket unit failure prevents daemon start.

### Study notes
- Compare with modern upstream systemd units (`dockerd.service`) to identify deprecated fields/flags.
- Review matching `docker.socket` to fully understand socket activation path.
- Track migration path from env-file flags to structured daemon config (`daemon.json`) for maintainability.

