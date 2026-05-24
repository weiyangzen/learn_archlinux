# Research: sources/virtualization-containers/containerd/test/e2e_node/gci-init.sh

Source group: `group-028629-08c90d5350dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/test/e2e_node/gci-init.sh`

**Purpose**
- Performs GCI/COS node bootstrap steps for containerd e2e-node tests.
- Optionally switches COS cgroup mode (`v1`/`v2`) before runtime setup, then prepares mount/layout needed by kubelet/containerized mounter flows.

**Important symbols/configuration**
- `CONTAINERD_HOME=/home/containerd`
- `CONTAINERD_ENV_METADATA=containerd-env` and optional `source /home/containerd/containerd-env`
- `CONTAINERD_COS_CGROUP_MODE`:
  - `v1` => switch COS from `unified` to `hybrid`
  - `v2` => switch COS from `hybrid` to `unified`
- `configure_cgroup_mode()` guards:
  - requires readable `/etc/os-release`
  - requires `ID=cos`
  - requires `cgroup_helper` command (noted as introduced in COS M97)

**Dependencies**
- OS tools: `bash`, `grep`, `sed`, `mount`, `usermod`, `wget`, `tar`, `reboot`
- COS-specific: `cgroup_helper`
- Network access to `https://storage.googleapis.com/kubernetes-release/gci-mounter/mounter.tar`
- Expected users/paths: `jenkins`, `/home/kubernetes/containerized_mounter`, `/var/lib/kubelet`

**Integration role**
- Runs as pre-test node initialization to make GCI image usable for containerd-focused e2e scenarios.
- Bridges host kubelet paths into the containerized mounter rootfs (`rbind` + `rshared`) and bind-mounts `/proc`/`/dev`.
- Handles compatibility with differing cgroup modes on COS, including reboot when mode change is required.

**Risks**
- Reboot side effect in `configure_cgroup_mode` can interrupt orchestrations if caller is not reboot-aware.
- Uses `source` on metadata file without validation (potential command injection if file is compromised).
- Pulls mounter tarball over network at runtime with no checksum/signature validation.
- Several global mount mutations (`remount exec`, bind/rbind/rshared) may affect host behavior and test isolation.
- `usermod -a -G docker jenkins` assumes user exists and may fail noisily on non-matching images.

**Study notes**
- Compare with current Kubernetes node bootstrap practices; this script contains TODOs indicating technical debt and duplicated setup logic.
- Check whether `kubernetes-release/gci-mounter/mounter.tar` path is still authoritative for current test environments.
- Verify expected behavior if cgroup mode already matches requested mode (no reboot path).

---

## FILE: `sources/virtualization-containers/containerd/test/e2e_node/init.yaml`

**Purpose**
- Cloud-init config that installs and starts containerd on test nodes via systemd units.
- Fetches a per-instance install/config script from GCE metadata, then launches containerd target stack.

**Important symbols/configuration**
- Defines three units under `write_files`:
  - `containerd-installation.service` (oneshot installer)
  - `containerd.service` (runtime daemon)
  - `containerd.target` (grouping target, wanted by `multi-user.target`)
- `containerd-installation.service` key steps:
  - prepare `/home/containerd` and remount executable
  - fetch `containerd-configure-sh` from metadata endpoint
  - chmod `544`, execute script
- `containerd.service` key settings:
  - `Restart=always`, `RestartSec=5`, `Delegate=yes`, `OOMScoreAdjust=-999`
  - high limits (`LimitNOFILE`, `LimitNPROC`, `TasksMax`, etc.)
  - `ExecStartPre=/sbin/modprobe overlay`
  - `ExecStart=/home/containerd/usr/local/bin/containerd`
- `runcmd` sequence:
  - stop preexisting `containerd` if active
  - daemon-reload, enable services/target, start `containerd.target`
  - start docker if inactive

**Dependencies**
- cloud-init execution
- systemd
- GCE metadata service (`metadata.google.internal`) and header `X-Google-Metadata-Request: True`
- binaries: `curl`, `chmod`, `modprobe`, containerd binary staged by `configure.sh`
- Docker/service coexistence assumptions (Docker 18.09+ note)

**Integration role**
- Acts as declarative bootstrap for node lifecycle in e2e environments.
- Externalizes install logic into metadata-provided script, allowing test jobs to vary containerd build/config without editing image.
- Ensures containerd service ordering: install service first, then runtime, then target activation.

**Risks**
- Strong trust in metadata-provided `configure.sh`; compromise or malformed metadata directly affects root execution path.
- No explicit integrity verification for fetched script.
- Mount/remounting `/home/containerd` with `exec` may conflict with hardened host policies.
- Co-management with Docker can introduce runtime contention depending on host/containerd packaging state.
- Unit assumes containerd binary location `/home/containerd/usr/local/bin/containerd`; failures if installer diverges.

**Study notes**
- Track where instance attribute `containerd-configure-sh` is injected (test infra/templates) to fully understand version pinning and provenance.
- Validate whether stopping/starting host `containerd` and `docker` is still required on current base images.
- Review if service hardening options (e.g., sandboxing directives) are intentionally omitted for test flexibility.

