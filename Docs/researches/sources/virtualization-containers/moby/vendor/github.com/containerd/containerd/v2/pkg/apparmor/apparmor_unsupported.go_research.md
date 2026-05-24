# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/apparmor/apparmor_unsupported.go

Source group: `group-033176-b84ab247f714`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/apparmor/apparmor.go`
- **Purpose**: Exposes package-level API `HostSupports()` for callers to check whether AppArmor support is usable on the current host.
- **Important symbols/config**:
  - `HostSupports() bool`: thin wrapper that delegates to platform-specific `hostSupports()`.
- **Dependencies**: No direct imports; relies on same-package implementations selected by build tags / file naming.
- **Integration role**: Provides a stable cross-platform entrypoint while hiding Linux vs non-Linux logic in separate files.
- **Risks/limitations**:
  - Behavior is entirely delegated; correctness depends on platform-specific files.
- **Study notes**:
  - This file is API surface only; real decision logic is in `apparmor_linux.go` and fallback in `apparmor_unsupported.go`.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/apparmor/apparmor_linux.go`
- **Purpose**: Linux implementation of AppArmor capability detection with one-time cached evaluation.
- **Important symbols/config**:
  - `appArmorSupported bool`: cached result.
  - `checkAppArmor sync.Once`: ensures detection runs once per process.
  - `hostSupports() bool`: checks:
    1. `/sys/kernel/security/apparmor` exists,
    2. `container` env var is empty (avoid docker-in-docker case),
    3. `/sbin/apparmor_parser` exists,
    4. `/sys/module/apparmor/parameters/enabled` starts with `'Y'`.
- **Dependencies**:
  - Standard library: `os`, `sync`.
  - Kernel/sysfs paths and environment variable convention.
- **Integration role**: Security capability gate used before AppArmor-dependent operations; avoids repeated filesystem reads via caching.
- **Risks/limitations**:
  - Hardcoded parser path `/sbin/apparmor_parser` may miss installations in other locations.
  - Single-shot cache means runtime changes (mounts/env/module state) are not re-detected.
  - `container` env var heuristic may be imperfect across runtimes.
  - Silent failure path: any check failure returns `false` without diagnostics.
- **Study notes**:
  - Comment indicates derivation from `runc/libcontainer` with extra checks (parser presence + container env).

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/pkg/apparmor/apparmor_unsupported.go`
- **Purpose**: Non-Linux fallback implementation.
- **Important symbols/config**:
  - Build tag `//go:build !linux`.
  - `hostSupports() bool { return false }`.
- **Dependencies**: None.
- **Integration role**: Ensures consistent API behavior and successful cross-platform builds by providing a deterministic negative result.
- **Risks/limitations**:
  - Always false on non-Linux, so no platform-specific probing is attempted.
- **Study notes**:
  - Confirms package design: exported API remains constant while support is compile-time platform-selected.

