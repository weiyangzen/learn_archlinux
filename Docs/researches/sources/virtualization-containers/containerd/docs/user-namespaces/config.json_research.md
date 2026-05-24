# Research: sources/virtualization-containers/containerd/docs/user-namespaces/config.json

Source group: `group-028439-6c03f8db38d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/docs/user-namespaces/README.md`

**Purpose**  
Explains how containerd supports Kubernetes Pod user namespaces, with version-gated requirements, operational behavior, and low-level `ctr` usage.

**Important symbols / configuration**  
- `hostUsers: false` in Pod spec is the Kubernetes switch; with containerd `1.6` or older it is silently ignored.  
- Version gates are explicit:  
  - K8s `1.25–1.26`: containerd `1.7`, runc `>=1.1` or crun `>=1.4.3`.  
  - K8s `1.27+`: Linux `>=6.3`, containerd `>=2.0`, runc `>=1.2` or crun `>=1.9`.  
- Filesystem/idmap requirement is central (`ext4`, `xfs`, `btrfs`, `tmpfs`, `overlayfs`, etc. with kernel support).  
- Overlay snapshotter fallback control:  
  - `[plugins."io.containerd.snapshotter.v1.overlayfs"] slow_chown = true`  
  - Without idmap support, container creation fails unless opted in to fallback chown.

**Dependencies**  
- Kubernetes behavior differs significantly before/after `1.27`.  
- Linux kernel capabilities (especially overlayfs idmap mount support from `5.19`, and stronger baseline at `6.3+`).  
- OCI runtime (`runc`/`crun`) minimum versions.  
- containerd snapshotter choice, especially overlayfs.

**Integration role**  
Serves as operator-facing guidance linking Kubernetes feature flags to containerd runtime/storage behavior, including practical diagnostics (`mount | grep overlay`, `/proc/self/uid_map`) and a reproducible `ctr` workflow.

**Risks / caveats**  
- Mis-versioned stack can lead to silent non-enforcement (`hostUsers: false` ignored on old containerd).  
- On containerd `1.7` (or fallback path), expensive recursive chown causes duplicated image storage and startup latency.  
- Enabling overlay `metacopy=Y` mitigates overhead but affects all containers/snapshots system-wide.  
- If kubelet backing filesystem lacks idmap support, pod features like projected files (configmaps/secrets) may break expectations.

**Study notes**  
- Treat this doc as a compatibility matrix plus performance/safety decision tree.  
- Validate kernel/filesystem first, then containerd/runtime versions, then fallback policy (`slow_chown`).  
- Use provided low-level `ctr` example to verify namespace mapping independently of Kubernetes.

---

## FILE: `sources/virtualization-containers/containerd/docs/user-namespaces/config.json`

**Purpose**  
Provides a runnable OCI bundle config for testing user namespaces via `ctr`, mapping container root to non-root host IDs.

**Important symbols / configuration**  
- `linux.uidMappings` and `linux.gidMappings`: `containerID:0 -> hostID:65536 size:65536` (core userns mapping).  
- `linux.namespaces` includes `"user"` plus `pid/network/ipc/uts/mount/cgroup`.  
- `root.path` is absolute (`/tmp/userns-test/rootfs`), matching README requirement.  
- `process.user` is UID/GID `0` inside container; isolation relies on mapping, not dropping to non-root inside container.  
- `noNewPrivileges: true`, limited capabilities (`CAP_AUDIT_WRITE`, `CAP_KILL`, `CAP_NET_BIND_SERVICE`), masked/readonly paths harden runtime.

**Dependencies**  
- Requires a prepared rootfs with ownership matching host mapping (`chown -R 65536:65536` in README flow).  
- Depends on OCI runtime support for user namespaces and kernel namespace/mount capabilities.

**Integration role**  
Acts as the concrete artifact behind README’s `ctr c create --config config.json` path; demonstrates exact minimal OCI settings needed for userns validation.

**Risks / caveats**  
- Hardcoded absolute `root.path` makes the file environment-specific.  
- Fixed host ID range (`65536`) assumes subordinate ID allocation conventions; mismatch can fail or weaken isolation assumptions.  
- Capability set is reduced but still non-empty; not a maximal-hardening profile.  
- Includes network namespace; behavior may differ from restricted test environments without proper networking setup.

**Study notes**  
- Key learning is that “root in container” is remapped via UID/GID mapping, confirmed with `/proc/self/uid_map`.  
- Compare this config against default OCI specs to see exactly what userns requires beyond standard namespace isolation.

