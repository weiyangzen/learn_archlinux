# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/subscriptions/subscriptions.go

Source group: `group-027931-32176393e0df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/subscriptions/mounts.conf`

- **Purpose**: Default subscription mount mapping for RHEL-like secret injection into containers.
- **Configured mapping**: `/usr/share/rhel/secrets:/run/secrets`
- **Integration role**: Consumed by subscription mount logic as a `host_path:container_path` entry; host secrets content is copied into container-run storage and bind-mounted to `/run/secrets`.
- **Risk notes**:
  - Host path may be absent on non-RHEL systems (handled upstream by skip logic).
  - Secrets are copied to runtime storage; permissions/labeling correctness is critical.
- **Study notes**:
  - This file is data-only and intentionally minimal.
  - Behavior depends entirely on parsing/handling in `subscriptions.go`.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/subscriptions/subscriptions.go`

- **Purpose**: Buildah/Podman-side implementation for default subscription mounts and FIPS-related bind mounts, including copy-up, SELinux relabel, ownership fixups, and OCI mount spec generation.
- **Important symbols/configuration**:
  - `DefaultMountsFile`, `OverrideMountsFile`, `UserOverrideMountsFile`: precedence sources for `mounts.conf`.
  - `MountsWithUIDGID(...)`: main entrypoint returning `[]rspec.Mount`.
  - `addSubscriptionsFromMountsFile(...)`: parses mappings, copies host dir/file content into `containerRunDir`, then bind-mounts.
  - `shouldAddFIPSMounts()` + `addFIPSMounts(...)`: conditional FIPS mounts based on `/proc/sys/crypto/fips_enabled`.
  - `containerHasEtcSystemFips(...)`: validates `/etc/system-fips` symlink semantics before creating `/run/secrets/system-fips`.
  - `mountExists(...)`: deduplicates mount destinations.
- **Dependencies**:
  - OCI spec: `github.com/opencontainers/runtime-spec/specs-go` (`rspec.Mount`).
  - SELinux relabeling: `github.com/opencontainers/selinux/go-selinux/label`.
  - Secure path resolution: `github.com/cyphar/filepath-securejoin`.
  - Storage helpers: `go.podman.io/storage/pkg/fileutils`, `idtools`.
  - Umask-safe writes: `go.podman.io/common/pkg/umask`.
  - Logging: `logrus`.
- **Integration role**:
  - Runs during container setup to materialize subscription/FIPS files in a host-side runtime dir and mount them into container paths.
  - Supports rootless/rootful override precedence and test override via explicit `mountFile`.
  - Bridges host policy state (FIPS enabled) with in-container crypto-policy wiring.
- **Key behavior details**:
  - Mount file parsing only accepts lines starting with `/` (absolute-path style).
  - First existing mounts file in precedence order is used; later files are ignored once selected.
  - Copy operation is restart-aware: skips recopy if destination already exists.
  - Handles regular files and directories; other file types error out.
  - For FIPS policy config, uses container-provided `default-fips-config` when present, else writes fallback `FIPS\n` file in runtime dir.
- **Risks / edge cases**:
  - `getMounts` checks `scanner.Err()` before scanning; late scanner errors after `Scan()` loop are not checked.
  - `rchown` callback ignores `filepath.Walk`’s incoming `err` and may call `Lchown` on problematic entries.
  - Recursive copy reads full file contents into memory (`[]byte`) per file; large trees can increase memory pressure.
  - FIPS behavior depends on host kernel flag and in-container path layout; distro/image differences can change mount outcomes.
  - Security-sensitive path handling is mixed: `securejoin` used for container paths in FIPS flow, but general subscription source paths rely on host `os.Stat`/symlink resolution.
- **Study notes**:
  - Focus on precedence and idempotency semantics in `MountsWithUIDGID`.
  - Trace SELinux + ownership lifecycle (`Mkdir/Write -> Relabel -> Chown`) for correctness under rootless UID/GID mappings.
  - FIPS path is effectively a compatibility layer for older/newer RHEL/CentOS crypto-policy layouts.

