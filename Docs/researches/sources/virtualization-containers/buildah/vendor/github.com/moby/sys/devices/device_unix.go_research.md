# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/sys/devices/device_unix.go

Source group: `group-027774-5ec921787e73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/devices/LICENSE`

- **Purpose**: Defines Apache License 2.0 terms for the vendored `github.com/moby/sys/devices` code.
- **Important configuration/legal terms**:
  - Grants broad copyright + patent rights.
  - Imposes redistribution conditions (include license, preserve notices, mark modifications, handle `NOTICE` if present).
  - Includes patent-termination trigger on patent litigation.
  - Disclaims warranty/liability.
- **Dependencies**: None at code level; this is legal metadata.
- **Integration role**: Governs how this vendored code may be used, modified, and redistributed within Buildah and downstream distributions.
- **Risks**:
  - Compliance risk if redistributed binaries/sources omit required notices or modification markings.
  - Policy risk if internal license-scanning tooling misses vendored obligations.
- **Study notes**:
  - Check whether a corresponding `NOTICE` file exists in this vendored subtree.
  - Ensure packaging/release process preserves Apache-2.0 attribution requirements.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/devices/device_unix.go`

- **Purpose**: Unix-only device discovery and normalization helpers for building OCI/runc-compatible device rules.
- **Important symbols/configuration**:
  - Build tag: `//go:build !windows` (excluded on Windows).
  - `ErrNotADevice`: sentinel for non-device filesystem entries.
  - Test seams: `unixLstat`, `osReadDir` vars allow dependency injection in tests.
  - `DeviceFromPath(path, permissions)`: maps filesystem node metadata (`stat.Rdev`, mode, uid/gid) into `config.Device`.
  - `HostDevices()`: convenience wrapper scanning `/dev`.
  - `GetDevices(path)`: recursive directory traversal with skip list:
    - dirs: `pts`, `shm`, `fd`, `mqueue`, `.lxc`, `.lxd-mounts`, `.udev`
    - file: `console`
    - ignores FIFOs and races (`os.ErrNotExist`).
- **Dependencies**:
  - `github.com/opencontainers/cgroups/devices/config` for `Device`, `Rule`, type enums, permissions.
  - `golang.org/x/sys/unix` for `Lstat`, mode constants, major/minor extraction.
  - stdlib `os`, `filepath`, `errors`.
- **Integration role**:
  - Supplies higher-level container runtime logic with discovered host device definitions that can be passed into cgroup/runc device policies.
  - Acts as vendored runtime plumbing for Buildah/container setup on Linux-like systems.
- **Risks**:
  - Recursive traversal returns immediately on first subdirectory error; partial device availability is not tolerated.
  - Static skip list may miss environment-specific pseudo-filesystems.
  - TOCTOU/race handling is minimal (only `ErrNotADevice` + `ErrNotExist` explicitly tolerated).
  - Hardcoded `"rwm"` in scanning path can over-grant unless caller later tightens rules.
- **Study notes**:
  - Confirm where callers consume `HostDevices/GetDevices` and whether they filter permissions/types afterward.
  - Check whether current runc/moby upstream changed skip rules or error-handling semantics since referenced `runc v1.4.0`.

## `sources/virtualization-containers/buildah/vendor/github.com/moby/sys/devices/doc.go`

- **Purpose**: Package-level documentation for `devices`.
- **Important symbols/configuration**:
  - Declares intent: helper functions to construct runc device configurations from existing devices.
- **Dependencies**: None directly; documentation-only file.
- **Integration role**:
  - Clarifies this package is low-level support consumed by higher-level runtimes, not end-user API logic.
- **Risks**:
  - Minimal; potential drift if docs lag behavior in `device_unix.go`.
- **Study notes**:
  - Keep doc intent aligned with current exported API (`DeviceFromPath`, `HostDevices`, `GetDevices`).

