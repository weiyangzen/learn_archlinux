# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/subscriptions/subscriptions.go

Source group: `group-035650-45b239ca0f48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/subscriptions/mounts.conf`

- **Purpose**: No content in provided snapshot (empty file).
- **Important symbols/config**: None present.
- **Dependencies**: None directly; this path likely serves as a sample/default config location for mounts entries consumed by `subscriptions.go`.
- **Integration role**: As provided, it contributes nothing at runtime unless populated externally.
- **Risks**: Empty config means no additional subscription mounts are sourced from this file.
- **Study notes**: Treat this as data-only input; behavior is defined by parser logic in `subscriptions.go`.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/subscriptions/subscriptions.go`

- **Purpose**: Builds container bind-mount specs for “subscriptions” data and FIPS-related files, copying required host content into a per-container run directory with SELinux labels/ownership, then returning OCI mounts (`[]rspec.Mount`).

- **Important symbols/configuration**:
  - `DefaultMountsFile`, `OverrideMountsFile`, `UserOverrideMountsFile`: prioritized sources of `host[:container]` mount rules.
  - `MountsWithUIDGID(...)`: main entry; chooses mounts file, imports subscriptions, optionally adds FIPS mounts.
  - `addSubscriptionsFromMountsFile(...)`: core copy-and-bind flow for dirs/files.
  - `addFIPSMounts(...)`: FIPS mode behavior (`/run/secrets/system-fips`, crypto-policies bind mounts, fallback `FIPS\n` config file).
  - `shouldAddFIPSMounts()`: host FIPS detection via `/proc/sys/crypto/fips_enabled`.
  - `containerHasEtcSystemFips(...)`: validates container-side `/etc/system-fips` symlink expectation.
  - `subscriptionData` + `saveTo`: preserve file bytes and modes while recreating tree in run dir.

- **Dependencies**:
  - Standard library: file I/O, path ops, scanning, string parsing.
  - `github.com/opencontainers/runtime-spec/specs-go`: OCI mount struct.
  - `github.com/opencontainers/selinux/go-selinux/label`: relabel copied artifacts.
  - `go.podman.io/storage/pkg/fileutils`, `idtools`: existence checks, mkdir/chown helpers.
  - `github.com/cyphar/filepath-securejoin`: safe path resolution inside container mount root.
  - `go.podman.io/common/pkg/umask`: file/dir creation ignoring caller umask.
  - `logrus`: diagnostics.

- **Integration role**:
  - Feeds container spec assembly with bind mounts required for entitlement/subscription material and host-driven FIPS compliance behavior.
  - Bridges host config (`mounts.conf`) to per-container filesystem state (`containerRunDir`) before runtime start.

- **Risks / edge cases**:
  - `getMounts()` checks `scanner.Err()` before scanning; real scan errors are not checked after loop.
  - In `MountsWithUIDGID`, once an existing mounts file is found, loop `break`s even if `addSubscriptionsFromMountsFile` returns error; later fallback files are not attempted.
  - `UserOverrideMountsFile` is built from `HOME` at package init; empty/unusual env can produce unexpected path.
  - `rchown` ignores `filepath.Walk` callback `err` and always calls `Lchown`; this can mask traversal issues.
  - Copy logic resolves symlinks for top-level configured source, but recursive reads rely on `os.Stat` behavior; symlink handling within source trees should be reviewed for policy expectations.

- **Study notes**:
  - Read this alongside Podman container-creation flow that consumes returned mounts to understand when this runs and how `containerRunDir` lifecycle is managed.
  - FIPS path handling is conservative and container-image-aware (checks inside `mountPoint`), which is key for avoiding host/container crypto-policy mismatches.


