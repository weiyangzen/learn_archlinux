# Research: sources/virtualization-containers/runc/vendor/github.com/moby/sys/devices/device_unix.go

Source group: `group-037107-8b520ea5b416`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/moby/sys/devices/LICENSE`

- **Purpose**: Declares Apache License 2.0 terms for this vendored `moby/sys/devices` code.
- **Important clauses**:
  - Broad copyright and patent grants.
  - Patent grant terminates if licensee initiates patent litigation over the work.
  - Redistribution requires preserving license text, notices, and marking modifications.
  - Warranty/liability are disclaimed (`AS IS`).
- **Dependencies/Configuration**: No runtime impact; this is legal metadata.
- **Integration role**: Governs how this vendored code can be used, modified, and redistributed inside `runc`.
- **Risks**:
  - Compliance risk if redistributed binaries/sources omit required notices.
  - Contribution handling defaults to Apache-2.0 unless explicitly stated otherwise.
- **Study notes**: Track NOTICE obligations and ensure downstream packaging keeps license + attribution files intact.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/moby/sys/devices/device_unix.go`

- **Purpose**: Unix-only helpers to discover host device nodes and convert filesystem metadata into cgroup device rules (`config.Device`).
- **Important symbols/configuration**:
  - `ErrNotADevice`: sentinel when a path is not block/char/FIFO device.
  - `unixLstat`, `osReadDir`: package-level vars to allow test stubbing.
  - `DeviceFromPath(path, permissions)`: maps `stat` info to `config.Device` (type, major/minor, uid/gid, mode, path, permissions).
  - `HostDevices()`: convenience wrapper for `/dev`.
  - `GetDevices(path)`: recursive enumeration with skip list (`pts`, `shm`, `fd`, `mqueue`, `.lxc`, `.lxd-mounts`, `.udev`) and ignores `console` + FIFOs.
  - Build tag `//go:build !windows`.
- **Dependencies**:
  - `github.com/opencontainers/cgroups/devices/config` for rule/device structs and device types.
  - `golang.org/x/sys/unix` for `Lstat`, `Stat_t`, `Major`, `Minor`, mode constants.
  - Standard libs: `os`, `filepath`, `errors`.
- **Integration role**: Supplies higher-level runtimes with a host-derived device list suitable for runc/libcontainer cgroup device policy setup.
- **Risks**:
  - Recursive walk fails fast on unexpected read/stat errors; one bad subtree aborts full discovery.
  - Hardcoded skip list may miss environment-specific pseudo-fs mount points.
  - Default `"rwm"` permissions in `GetDevices` are broad; caller must enforce tighter policy elsewhere.
  - TOCTOU/device churn: disappearing entries are partially tolerated (`os.ErrNotExist`) but other transient errors still fail.
- **Study notes**:
  - `Lstat` (not `Stat`) avoids following symlinks, relevant for `/dev` correctness/safety.
  - `mode &^ S_IFMT` preserves permission bits while removing file type bits for `FileMode`.

## FILE: `sources/virtualization-containers/runc/vendor/github.com/moby/sys/devices/doc.go`

- **Purpose**: Package-level documentation for `devices` helpers.
- **Important symbols/configuration**: No executable symbols; clarifies intended scope (helpers for constructing runc device configs).
- **Dependencies**: None directly.
- **Integration role**: States this package is for higher-level runtimes preparing runc device lists.
- **Risks**: Minimal; documentation can drift from implementation if behavior changes (for example skip rules or permission defaults).
- **Study notes**: Use this as intent anchor when evaluating whether behavior in `device_unix.go` is policy-neutral helper logic vs runtime-specific policy.

