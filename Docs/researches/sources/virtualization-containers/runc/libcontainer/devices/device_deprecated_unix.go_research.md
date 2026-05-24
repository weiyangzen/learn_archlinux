# Research: sources/virtualization-containers/runc/libcontainer/devices/device_deprecated_unix.go

Source group: `group-037036-c3b9ae2db897`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/libcontainer/devices/device_deprecated_unix.go`

### Purpose
Unix-only deprecation shim for `runc/libcontainer/devices`. It preserves old package API while forwarding all behavior to `github.com/moby/sys/devices`, with explicit notice that this package is slated for removal in `runc 1.6`.

### Important Symbols / Configuration
- Build tag: `//go:build !windows`  
  - Excludes Windows builds.
- `var ErrNotADevice = devices.ErrNotADevice`  
  - Deprecated alias to upstream error.
- Wrapper functions (all deprecated, `//go:fix inline`):
  - `DeviceFromPath(path, permissions string) (*config.Device, error)`
  - `HostDevices() ([]*config.Device, error)`
  - `GetDevices(path string) ([]*config.Device, error)`
- `//go:fix inline` indicates intent for automated inlining/rewrite during migration to direct `moby/sys/devices` calls.

### Dependencies
- `github.com/moby/sys/devices`  
  - Real implementation source.
- `github.com/opencontainers/cgroups/devices/config`  
  - Device type returned by wrappers.

### Integration Role
Acts as backward-compatibility surface for higher-level runtimes still importing `runc/libcontainer/devices`. It minimizes breakage during migration by keeping signatures stable while delegating logic entirely to `moby/sys/devices`.

### Risks
- Imminent removal risk (`runc 1.6`): downstreams relying on this import path will break if not migrated.
- Potential drift risk if callers assume this package has independent behavior; it does not.
- Unix-only compilation can hide portability assumptions for consumers building cross-platform code.

### Study Notes
- Migration target is unambiguous: replace imports/usages with `github.com/moby/sys/devices`.
- Since wrappers are pure pass-through, behavior/debugging should be traced in `moby/sys/devices`, not here.
- Useful as an indicator file when auditing deprecation debt in container runtime integrations.

