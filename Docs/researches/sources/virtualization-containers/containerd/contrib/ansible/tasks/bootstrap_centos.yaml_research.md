# Research: sources/virtualization-containers/containerd/contrib/ansible/tasks/bootstrap_centos.yaml

Source group: `group-028352-c08383fe5e85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/contrib/ansible/tasks/binaries.yaml`
**Purpose**
- Downloads and unpacks a prebuilt Containerd+CNI bundle, then ensures CNI bin/config directories exist.

**Important symbols/config**
- `containerd_release_version`: interpolated into GitHub release URL (`cri-containerd-cni-...-linux-amd64.tar.gz`).
- `cni_bin_dir`, `cni_conf_dir`: target directories created with `file` module.
- `unarchive` with `dest: "/"` and `remote_src: yes`: extracts directly into root filesystem from remote URL.

**Dependencies**
- Network access to GitHub releases.
- Archive tooling on target host.
- Variables must be defined by role/inventory.

**Integration role**
- Core provisioning step for runtime binaries before kubelet or higher-level orchestration setup.

**Risks**
- Hardcoded `linux-amd64` limits architecture portability.
- Extracting to `/` is high-impact; archive layout mistakes could overwrite system paths.
- No checksum/signature verification in this task.
- Version pinning exists, but repository URL availability is an external SPOF.

**Study notes**
- Trace where `containerd_release_version`, `cni_bin_dir`, `cni_conf_dir` are set.
- Verify extracted paths and idempotency behavior of `unarchive` for repeated runs.

---

### `sources/virtualization-containers/containerd/contrib/ansible/tasks/bootstrap_centos.yaml`
**Purpose**
- Installs prerequisite OS packages on CentOS for containerd/k8s bootstrap.

**Important symbols/config**
- `yum` + `with_items` loop.
- `state: latest` upgrades each listed package (`unzip`, `tar`, `btrfs-progs`, `libseccomp`, `util-linux`, `libselinux-python`).

**Dependencies**
- CentOS yum repos configured and reachable.
- Package naming must match target CentOS major version.

**Integration role**
- Base dependency layer expected before runtime install and Kubernetes tasks.

**Risks**
- `state: latest` can reduce reproducibility and introduce unexpected upgrades.
- `libselinux-python` is Python2-era naming on some platforms; may fail on newer distributions.

**Study notes**
- Check target CentOS versions supported by the role.
- Consider whether pinned/minimum versions are needed for deterministic provisioning.

---

### `sources/virtualization-containers/containerd/contrib/ansible/tasks/bootstrap_ubuntu.yaml`
**Purpose**
- Installs Ubuntu-side prerequisite packages for container runtime/k8s setup.

**Important symbols/config**
- Generic `package` module with loop and `state: latest`.
- Includes `apt-transport-https`, `btrfs-tools`, `libseccomp2`, etc.

**Dependencies**
- Apt repositories and cache availability.
- Correct package names for the Ubuntu release.

**Integration role**
- Ubuntu equivalent of CentOS bootstrap task; prepares host for subsequent repository/runtime/k8s tasks.

**Risks**
- `state: latest` can cause drift across runs/time.
- `btrfs-tools` naming may be deprecated/replaced on newer Ubuntu releases.

**Study notes**
- Validate package compatibility with each supported Ubuntu codename.
- Compare with `k8s.yaml` repo setup to ensure no missing apt prerequisites.

---

### `sources/virtualization-containers/containerd/contrib/ansible/tasks/k8s.yaml`
**Purpose**
- Configures Kubernetes package repositories and installs `kubelet`, `kubeadm`, `kubectl` for Ubuntu/CentOS.

**Important symbols/config**
- OS gating via `when: ansible_distribution == "Ubuntu"` / `"CentOS"`.
- Ubuntu path:
  - `apt_key` from `packages.cloud.google.com`.
  - `apt_repository` with `deb http://apt.kubernetes.io/ kubernetes-{{ ansible_distribution_release }} main`.
  - `apt update_cache`.
- CentOS path:
  - `yum_repository` at `kubernetes-el7-x86_64`, GPG checks enabled.
  - `selinux: state: disabled`.
  - Installs three Kubernetes binaries via yum.
- Install loops for both distros.

**Dependencies**
- External Google-hosted package endpoints and GPG key URLs.
- Correct distro detection (`ansible_distribution`, `ansible_distribution_release`).
- SELinux management capability on CentOS hosts.

**Integration role**
- Provides kubeadm toolchain required to bootstrap/join Kubernetes clusters after containerd runtime setup.

**Risks**
- Uses legacy mechanisms/endpoints (`apt_key`, old apt/yum URLs) that may break as upstream packaging evolves.
- Ubuntu repo string tied to `ansible_distribution_release`; compatibility depends on repo publishing by codename.
- CentOS repo fixed to `el7-x86_64`; not portable to newer RHEL-family versions/architectures.
- Disabling SELinux is a broad security tradeoff.

**Study notes**
- Verify current Kubernetes packaging recommendations for each distro.
- Check whether role expects kubelet service enable/start in another task.
- Assess if SELinux should be permissive/policy-tuned instead of disabled.

