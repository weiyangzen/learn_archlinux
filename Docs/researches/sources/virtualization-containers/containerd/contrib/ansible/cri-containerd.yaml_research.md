# Research: sources/virtualization-containers/containerd/contrib/ansible/cri-containerd.yaml

Source group: `group-028351-e7faa797c25e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/contrib/ansible/README.md`

### Purpose
Operator runbook for provisioning Kubernetes nodes with `containerd` using Ansible, then bootstrapping a cluster with `kubeadm` (`init` + `join`), followed by CNI setup.

### Important symbols / configuration
- Explicit prerequisites:
  - Ubuntu `16.04`
  - Python `2.7+`
  - Ansible `2.4+`
- Inventory file (`hosts`) with node IPs.
- Main provisioning command:
  - `ansible-playbook -i hosts cri-containerd.yaml`
  - Optional SSH auth flags: `-u <username> --private-key <pem>`
- Cluster bootstrap flow:
  - `kubeadm init --skip-preflight-checks`
  - copy `/etc/kubernetes/admin.conf` to user kubeconfig
  - `kubeadm join --token ... <master>:6443 --skip-preflight-checks`
- Post-bootstrap dependency on pod network manifest (CNI) before workloads.

### Dependencies
- External tooling/docs: Ansible install/config docs, kubeadm docs, pod-network docs.
- Operational dependencies: passwordless SSH from control host to all targets, root/sudo privileges on nodes.

### Integration role
This README is the orchestration entrypoint for humans: it ties together the playbook (`cri-containerd.yaml`) and Kubernetes control-plane/node join steps into one install lifecycle.

### Risks / caveats
- Uses old ecosystem assumptions (Ubuntu 16.04, Python 2.7, kubeadm beta-era output).
- `--skip-preflight-checks` reduces safety and can mask misconfiguration.
- Token-based join instructions are time-sensitive in modern kubeadm behavior.
- Networking is not handled by the playbook itself; cluster is incomplete until CNI is deployed.

### Study notes
- Treat this as historical/legacy guidance unless validated against current kubeadm/containerd releases.
- For modernizing, compare each command/flag and package prerequisite against current upstream docs before reuse.

---

## `sources/virtualization-containers/containerd/contrib/ansible/cri-containerd.yaml`

### Purpose
Single-play Ansible installer that configures all hosts for Kubernetes+containerd CRI runtime usage, including OS bootstrap includes, kubelet runtime wiring, kernel/sysctl toggles, and service startup.

### Important symbols / configuration
- Play scope:
  - `hosts: all`, `become: true`
- Included assets:
  - `vars/vars.yaml`
  - `tasks/bootstrap_ubuntu.yaml` (conditional on `ansible_distribution == "Ubuntu"`)
  - `tasks/bootstrap_centos.yaml` (conditional on `ansible_distribution == "CentOS"`)
  - `tasks/k8s.yaml`
  - `tasks/binaries.yaml`
- Core local config/actions:
  - create `/etc/containerd`
  - start/enable `containerd`
  - load kernel module `br_netfilter`
  - set sysctls:
    - `net.bridge.bridge-nf-call-iptables=1`
    - `net.ipv4.ip_forward=1`
- Kubelet runtime injection (distro-specific paths):
  - Grep for existing `KUBELET_EXTRA_ARGS`
  - If missing, append:
    - `--runtime-cgroups=/system.slice/containerd.service`
    - `--container-runtime=remote`
    - `--runtime-request-timeout=15m`
    - `--container-runtime-endpoint=unix:///run/containerd/containerd.sock`
- Starts/enables `kubelet`.
- Pre-pulls pause image via both:
  - `/usr/local/bin/ctr pull registry.k8s.io/pause:3.10.2`
  - `/usr/local/bin/crictl ... pull registry.k8s.io/pause:3.10.2`

### Dependencies
- Ansible modules: `include_vars`, `include_tasks`, `file`, `systemd`, `modprobe`, `sysctl`, `shell`, `lineinfile`.
- Runtime binaries/services expected on node: `containerd`, `kubelet`, `ctr`, `crictl`, systemd unit drop-ins from kubeadm install.
- Relies on included task files/vars for package/bootstrap/install steps.

### Integration role
This is the automation core referenced by README Step 1. It prepares nodes so subsequent `kubeadm init/join` can succeed with containerd as CRI endpoint.

### Risks / caveats
- `shell` + `grep || true` idempotence pattern is brittle; may miss alternate formatting.
- `check_args` register name reused for Ubuntu/CentOS branches; safe by `when`, but readability risk.
- Hardcoded pause image tag/path can drift from cluster version expectations.
- Runtime flags are inserted as a single line; may conflict with existing kubelet drop-in semantics.
- No explicit error handling around pre-pull; pull failures can fail play late.

### Study notes
- Follow included task files next (`tasks/k8s.yaml`, `tasks/binaries.yaml`, distro bootstraps) to trace package versions and binary provenance.
- Verify whether kubelet extra args should now be managed via kubeadm config/API rather than service drop-in mutation in newer stacks.

