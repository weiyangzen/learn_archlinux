# Research: sources/virtualization-containers/containerd/contrib/gce/cloud-init/master.yaml

Source group: `group-028362-cc747936fa5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/contrib/gce/cloud-init/master.yaml`

**Purpose**
- Cloud-init bootstrap for a Kubernetes **master/control-plane** VM on GCE using `containerd` (instead of legacy Docker-managed runtime), then Kubernetes install/config + health/log maintenance via systemd.

**Important symbols/configuration**
- `users`: creates `etcd` user (`homedir=/var/etcd`, locked password, SSH redirect).
- `write_files`: defines systemd units:
  - `containerd-installation.service`: fetches `/home/containerd/configure.sh` from GCE instance metadata and executes it.
  - `containerd.service`: runs `/home/containerd/usr/local/bin/containerd`, loads `overlay` module, aggressive limits (`LimitNOFILE=1048576`, `TasksMax=infinity`, etc.).
  - `containerd.target`: umbrella target, wanted by `kubernetes.target`.
  - `kube-master-installation.service`: fetches `/home/kubernetes/bin/configure.sh` from metadata and executes.
  - `kube-master-configuration.service`: runs `configure-helper.sh`.
  - `kube-container-runtime-monitor.service`, `kubelet-monitor.service`: run `health-monitor.sh` in restart loops.
  - `kube-logrotate.timer` + `kube-logrotate.service`: hourly logrotate.
  - `kubernetes.target`: tied to `multi-user.target`.
- `runcmd`: stops preexisting `containerd` if active, daemon-reload, enables all units/targets, starts `kubernetes.target`, then conditionally starts Docker.

**Dependencies**
- Hard dependency on GCE metadata server `metadata.google.internal` and instance attributes:
  - `containerd-configure-sh`
  - `configure-sh`
- Runtime/tooling dependencies: `systemd`, `curl`, `mount`, `modprobe`, `logrotate`, expected scripts under `/home/kubernetes/bin` and `/home/containerd`.
- Service ordering chains Kubernetes startup through `containerd.target`.

**Integration role**
- Acts as node provisioning contract between GCE metadata-provided scripts and systemd lifecycle.
- Bridges container runtime setup and Kubernetes control-plane bootstrap with monitoring and log rotation hooks.

**Risks**
- Remote bootstrap scripts are executed directly from metadata without integrity/signature verification.
- `/home/*` bind-mount + remount `exec` widens executable surface.
- `RemainAfterExit=yes` appears twice in `kube-container-runtime-monitor.service` (redundant/noisy).
- `runcmd` assumes Docker coexistence behavior (`systemctl is-enabled docker`) and may mask runtime migration issues.
- No explicit failure handling beyond `curl --retry`; downstream units depend on successful script content.

**Study notes**
- Compare metadata-provided `configure.sh`/`configure-helper.sh` to understand exact binary versions, kubelet flags, and cert/bootstrap flow.
- Check whether `containerd.service` should consume env file here (it does not in master YAML, unlike node YAML).
- Validate unit ordering against modern control-plane components and whether `kubernetes.target` should gate API server readiness.

---

## FILE: `sources/virtualization-containers/containerd/contrib/gce/cloud-init/node.yaml`

**Purpose**
- Cloud-init bootstrap for a Kubernetes **worker/node** VM on GCE with `containerd`, node-specific Kubernetes install/config, health monitors, and log rotation.

**Important symbols/configuration**
- `write_files`: similar structure to master, but node-specific units:
  - `containerd-installation.service`: same metadata-driven installer.
  - `containerd.service`: same runtime config plus `EnvironmentFile=-/etc/containerd/containerd.env` (optional env overrides).
  - `containerd.target`.
  - `kube-node-installation.service`: metadata `configure-sh` fetch + run.
  - `kube-node-configuration.service`: runs `configure-helper.sh`.
  - Monitor/logrotate/target units parallel master variant, but `After=` references node configuration service.
- `runcmd`: same orchestration pattern, enabling node service names and starting `kubernetes.target`.

**Dependencies**
- Same GCE metadata dependency and instance attributes (`containerd-configure-sh`, `configure-sh`).
- Depends on script payloads creating expected helper/monitor scripts in `/home/kubernetes/bin`.
- Requires optional `/etc/containerd/containerd.env` if runtime flags/env overrides are needed.

**Integration role**
- Worker-side bootstrap entrypoint for container runtime + kubelet lifecycle under systemd.
- Provides operational glue (health monitor restart loops, logrotate timer) after installation/config phases.

**Risks**
- Same remote-script trust and execution risk as master YAML.
- Same `exec` remount pattern on bind-mounted directories.
- Duplicate `RemainAfterExit=yes` in `kube-container-runtime-monitor.service`.
- `EnvironmentFile` is optional (`-` prefix); silent omission can hide missing intended runtime config.
- Docker conditional restart may cause mixed-runtime assumptions on older images.

**Study notes**
- Diff node `configure-helper.sh` behavior from master to identify kubelet registration, taints/labels, and CNI/runtime endpoint settings.
- Inspect actual use of `/etc/containerd/containerd.env` in deployment pipelines; verify expected overrides are documented.
- Confirm monitor script semantics (`health-monitor.sh container-runtime|kubelet`) to understand remediation behavior on failure.

