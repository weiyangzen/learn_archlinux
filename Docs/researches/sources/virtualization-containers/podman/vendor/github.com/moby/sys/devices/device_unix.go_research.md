# Research: sources/virtualization-containers/podman/vendor/github.com/moby/sys/devices/device_unix.go

Source group: `group-035362-f1be11e73eeb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/sys/devices/LICENSE`

- **Purpose**: Declares Apache License 2.0 terms for the vendored `moby/sys/devices` code.
- **Important symbols/configuration**: Legal sections 1–9 define rights and obligations; redistribution conditions in Section 4; patent grant/termination in Section 3; warranty/liability disclaimers in Sections 7–8.
- **Dependencies**: No code dependencies; this is legal metadata consumed by distribution/compliance workflows.
- **Integration role**: Governs how this vendored module can be used, modified, and redistributed inside Podman’s source tree and downstream builds.
- **Risks**: Compliance risk if redistributors omit license/notice requirements or fail to mark modifications; legal risk misunderstanding patent-termination clause.
- **Study notes**: For repo-wide licensing reviews, pair this with any module-level `NOTICE` files and packaging scripts to verify attribution propagation.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/sys/devices/device_unix.go`

- **Purpose**: Unix-only helper implementation to discover device nodes and convert them into OCI/runc cgroup device config entries.
- **Important symbols/configuration**:
  - Build constraint: `//go:build !windows`.
  - `ErrNotADevice`: sentinel for non-device paths.
  - Test seams: `unixLstat`, `osReadDir` are package vars for injection/mocking.
  - `DeviceFromPath(path, permissions)`: `lstat` + mode decode (`S_IFBLK`, `S_IFCHR`, `S_IFIFO`) + major/minor extraction + `config.Device` construction.
  - `HostDevices()`: convenience wrapper for `/dev`.
  - `GetDevices(path)`: recursive scan, skip-list for known special dirs (`pts`, `shm`, `fd`, `mqueue`, `.lxc`, `.lxd-mounts`, `.udev`), skips `console`, ignores `ErrNotADevice` and transient `os.ErrNotExist`, drops FIFOs from output.
- **Dependencies**:
  - `github.com/opencontainers/cgroups/devices/config` for `Device`, `Rule`, `Type`, permissions types.
  - `golang.org/x/sys/unix` for `Lstat`, `Stat_t`, mode constants, major/minor helpers.
  - Stdlib: `errors`, `os`, `path/filepath`.
- **Integration role**: Supplies low-level host-device enumeration data used by higher-level runtimes to prepare device allow-lists for OCI/runc/cgroup configuration.
- **Risks**:
  - Recursive traversal may fail hard on non-ignored filesystem errors, aborting full enumeration.
  - Static skip-list can miss future special mounts or environment-specific virtual dirs.
  - TOCTOU-style races in `/dev` are partially tolerated (`ErrNotExist`) but not fully eliminated.
  - Assumes Unix device semantics; behavior intentionally excluded on Windows.
- **Study notes**:
  - Compare with upstream `runc/libcontainer/devices` for drift.
  - Check callers to confirm expected failure behavior (fail-fast vs best-effort).
  - Validate test coverage around skip-list, disappearing nodes, and permission string handling (`"rwm"` default in `GetDevices`).

## FILE: `sources/virtualization-containers/podman/vendor/github.com/moby/sys/devices/doc.go`

- **Purpose**: Package-level documentation for `devices`.
- **Important symbols/configuration**: Declares package intent: helper functions to construct runc device configuration from existing devices; aimed at higher-level runtimes.
- **Dependencies**: None directly; documentation only.
- **Integration role**: Clarifies architectural boundary: this package is utility plumbing, not policy-level runtime orchestration.
- **Risks**: Minimal technical risk; documentation can become stale if implementation scope changes.
- **Study notes**: Useful as a quick orientation point before reading `device_unix.go` and caller sites in Podman/runc integration paths.

