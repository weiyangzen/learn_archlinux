# Research: sources/virtualization-containers/containerd/contrib/gce/cni.template

Source group: `group-028361-d0c549185334`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/contrib/gce/cni.template`

- **Purpose**: Go-template JSON used by containerd CRI to render node-local CNI config for Kubernetes pod networking on GCE.
- **Key symbols/config**:
  - `name: "k8s-pod-network"` and `cniVersion: "1.0.0"`.
  - Plugin chain: `ptp` (with `mtu: 1460`) then `portmap` (`portMappings: true` capability).
  - IPAM: `host-local` with templated `ranges` from `.PodCIDRRanges` and `routes` from `.Routes`.
- **Dependencies**:
  - CNI binaries for `ptp`, `host-local`, `portmap`.
  - containerd CRI CNI templating path (`conf_template`) configured elsewhere.
  - Upstream values for `.PodCIDRRanges` / `.Routes` supplied by kube/containerd integration.
- **Integration role**: Acts as the default network config template when containerd manages CNI on GCE nodes (unless overridden to Kubernetes-managed CNI daemonset path).
- **Risks**:
  - Hardcoded `mtu: 1460` assumes GCE path MTU; mismatch can cause fragmentation or connectivity issues.
  - Invalid/missing template inputs can render malformed CNI config.
  - `host-local` state persistence issues can create IP allocation conflicts after node/network disruptions.
- **Study notes**:
  - Confirm where template rendering occurs in containerd CRI flow and how `.Routes` is populated.
  - Compare behavior when `conf_template` is empty (Kubernetes-managed CNI mode).

---

### FILE: `sources/virtualization-containers/containerd/contrib/gce/configure.sh`

- **Purpose**: Bootstrap script for GCE instances to install/configure containerd + CNI and generate containerd runtime/registry configuration for Kubernetes nodes.
- **Key symbols/config**:
  - Metadata retrieval: `fetch_metadata`, `fetch_env` (loads `kube-env` and `containerd-env` from GCE metadata).
  - Artifact selection: `CONTAINERD_TEST`, `CONTAINERD_DEPLOY_PATH`, `CONTAINERD_VERSION`, `CONTAINERD_PKG_PREFIX`, `CONTAINERD_TAR_SHA1`.
  - Config outputs:
    - containerd config TOML (`CONTAINERD_CONFIG_PATH`, default `/etc/containerd/config.toml`).
    - registry hosts config (`/etc/containerd/certs.d/docker.io/hosts.toml` using `mirror.gcr.io`).
    - profile PATH injection (`/etc/profile.d/containerd_env.sh`).
  - Runtime knobs: `CONTAINERD_SYSTEMD_CGROUP`, `CONTAINERD_LOG_LEVEL`, `CONTAINERD_MAX_CONTAINER_LOG_LINE`, `CONTAINERD_DEFAULT_RUNTIME`, optional `CONTAINERD_EXTRA_RUNTIME_HANDLER`.
  - CNI mode switch: chooses containerd-bundled CNI vs kube-managed CNI (`NETWORK_POLICY_PROVIDER`, `ENABLE_NETD`, `KUBERNETES_MASTER`).
- **Dependencies**:
  - System tools: `curl`, `grep`, `sha1sum`, `awk`, `tar`, `jq`, `sed`, `uname`.
  - Python + PyYAML for metadata YAML parsing.
  - GCE metadata server and GCS/GitHub artifact endpoints.
  - Preload marker file: `${KUBE_HOME}/preload_info`.
- **Integration role**:
  - Consumed via instance metadata (`containerd-configure-sh`) from kube-up/GCE provisioning.
  - Aligns kubelet with remote CRI endpoint (`containerd.sock`) by installing compatible binaries/config.
  - Handles both production and CI/test flows (including extra init script hook in test mode).
- **Risks**:
  - `eval` on parsed metadata env content increases injection risk if metadata is compromised.
  - Python/YAML compatibility assumptions (Python2/3 fallback logic) can fail on minimal images.
  - Architecture handling is partial: general tarball naming is amd64-centric; arm64 uses a separate branch/path.
  - Network/bootstrap fragility if metadata/GCS/GitHub unavailable.
  - Limited artifact integrity checks unless preload sha1 path is used.
- **Study notes**:
  - Trace exact callers in kube-up/cloud-init to see ordering vs kubelet/containerd systemd units.
  - Verify whether PyYAML is guaranteed on target images.
  - Review how `containerd-extra-init-sh` is authored/secured in CI.

---

### FILE: `sources/virtualization-containers/containerd/contrib/gce/env`

- **Purpose**: Local helper env script for kube-up style deployments to wire containerd bootstrap metadata and kube runtime flags.
- **Key symbols/config**:
  - Exports metadata for master/node:
    - `user-data` cloud-init YAML
    - `containerd-configure-sh` (this repo’s `configure.sh`)
    - `containerd-env` from adjacent `../version` file
  - Forces Kubernetes runtime settings:
    - `KUBE_CONTAINER_RUNTIME="remote"`
    - `KUBE_CONTAINER_RUNTIME_ENDPOINT="unix:///run/containerd/containerd.sock"`
    - `KUBE_CONTAINER_RUNTIME_NAME=containerd`
    - image import command via `ctr`.
  - Networking/kubelet extras:
    - `NON_MASQUERADE_CIDR="0.0.0.0/0"`
    - kubelet runtime cgroup flag
    - feature gates `ExperimentalCriticalPodAnnotation` and `CRIContainerLogRotation`.
- **Dependencies**:
  - Presence of `../version` file.
  - kube-up tooling honoring `KUBE_*_EXTRA_METADATA` and related `KUBE_*` vars.
- **Integration role**:
  - Developer/operator entrypoint to launch GCE clusters with containerd-specific metadata and kube runtime wiring.
  - Bridges repo artifacts into node bootstrap without manual metadata assembly.
- **Risks**:
  - Missing `version` file hard-fails setup.
  - Feature gates may become obsolete across Kubernetes versions.
  - Empty `NETWORK_PROVIDER` + broad `NON_MASQUERADE_CIDR` assumptions may not fit all cluster network models.
- **Study notes**:
  - Confirm target Kubernetes version compatibility for exported feature gates/flags.
  - Cross-check with current kube-up variable contract to ensure none are deprecated.

