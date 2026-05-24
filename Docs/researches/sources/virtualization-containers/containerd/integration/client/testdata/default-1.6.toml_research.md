# Research: sources/virtualization-containers/containerd/integration/client/testdata/default-1.6.toml

Source group: `group-028444-9a7e6aef4b98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/integration/client/testdata/custom-1.7.toml`

- **Purpose:** Non-default Containerd `1.7` fixture for integration tests; it intentionally mixes current values, legacy commented keys, and migration-sensitive omissions (notably removing `io.containerd.timeout.bolt.open`) to exercise config parsing/migration behavior.
- **Important symbols/configuration:** `version = 2`, CRI plugin section (`io.containerd.grpc.v1.cri`) with explicit overrides (`enable_cdi = true`, `enable_tls_streaming = true`, `enable_unprivileged_* = true`, custom `sandbox_image`, custom stream server `127.0.1.1:15000`), runtime `io.containerd.runc.v2`, enabled NRI plugin (`disable = false`), transfer plugin config, and explicit timeout map without `bolt.open`.
- **Dependencies:** Containerd plugin namespace stability, `runc` v2 runtime shim, CNI directories (`/opt/cni/bin`, `/etc/cni/net.d`), NRI socket/plugins (`/var/run/nri/nri.sock`, `/opt/nri/plugins`), OCICrypt decoder binary `ctd-decoder`, pause image registry availability (`custom.io/pause:3.10.2`), and Linux cgroup/snapshotter support.
- **Integration role:** Acts as a “customized real-world” counterpart to default fixtures to validate client-side config load/normalize/migrate logic across release boundaries and removed/added fields.
- **Risks:** Fixture drift against upstream defaults, ambiguity from commented legacy keys, and migration behavior coupling to specific plugin names/keys. Custom endpoints/image names can hide portability issues if tests assume local availability.
- **Study notes:** Best used as a diff anchor versus `default-1.7.toml` to isolate migration semantics from pure version-default changes.

## `sources/virtualization-containers/containerd/integration/client/testdata/default-1.6.toml`

- **Purpose:** Baseline default config snapshot for Containerd `1.6`, used to test backward compatibility and upgrade/migration handling.
- **Important symbols/configuration:** Minimal/default CRI settings (`enable_tls_streaming = false`, `stream_server_port = "0"`), runtime `io.containerd.runc.v2`, standard snapshotters (`btrfs`, `devmapper`, `native`, `overlayfs`), timeout map includes `io.containerd.timeout.bolt.open = "0s"`, and comments marking keys removed/changed in later releases.
- **Dependencies:** Same core daemon/plugin dependencies as other fixtures, plus defaults tied to Kubernetes pause image (`registry.k8s.io/pause:3.10.2`) and OCICrypt decoder path.
- **Integration role:** Serves as the pre-1.7 reference point for schema evolution tests; verifies client behavior when newer fields/plugins are absent.
- **Risks:** Default-value assumptions can become stale; comments indicating “latest” changes can become inaccurate over time and mislead tests or reviewers.
- **Study notes:** Compare with `default-1.7.toml` to identify true schema additions vs. value flips (e.g., CDI/NRI/transfer-related growth).

## `sources/virtualization-containers/containerd/integration/client/testdata/default-1.7.toml`

- **Purpose:** Baseline default config snapshot for Containerd `1.7`, representing expanded plugin/config surface relative to `1.6`.
- **Important symbols/configuration:** Newer CRI fields (`cdi_spec_dirs`, `drain_exec_sync_io_timeout`, `enable_cdi`, `image_pull_progress_timeout`, `setup_serially`), runtime stanza growth (`sandbox_mode`, `snapshotter`, `privileged_without_host_devices_all_devices_allowed`), added NRI plugin section, added snapshotter `blockfile`, added transfer plugin `io.containerd.transfer.v1.local`, and timeout map including both `bolt.open` and `metrics.shimstats`.
- **Dependencies:** Adds stronger dependency on CDI/NRI ecosystems (`/etc/cdi`, `/var/run/cdi`, NRI socket/plugins) and transfer plugin behavior while retaining CRI/CNI/runc/snapshotter dependencies.
- **Integration role:** Canonical `1.7` default fixture for parser round-trip and migration tests; baseline for validating custom overrides (`custom-1.7.toml`).
- **Risks:** As with other defaults, prone to drift; tests may overfit exact defaults rather than semantic compatibility. Commented “updated/removed in latest” annotations can age quickly.
- **Study notes:** Key evolution from `1.6`: broader CRI controls, NRI introduction, transfer plugin introduction, block I/O config path support, and expanded runtime metadata fields.

