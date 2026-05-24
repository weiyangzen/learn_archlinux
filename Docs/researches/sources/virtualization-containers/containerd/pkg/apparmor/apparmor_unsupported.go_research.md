# Research: sources/virtualization-containers/containerd/pkg/apparmor/apparmor_unsupported.go

Source group: `group-028502-6da7d4074e30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/pkg/apparmor/apparmor.go`
- **Purpose:** Public package entrypoint for AppArmor host capability detection via `HostSupports()`.
- **Important symbols/config:** `HostSupports()` is a thin wrapper that delegates to platform-specific `hostSupports()`.
- **Dependencies:** Depends on same-package implementation split by Go build constraints (`apparmor_linux.go` vs `apparmor_unsupported.go`).
- **Integration role:** Provides a stable API for other containerd components to gate AppArmor-related behavior without importing OS-specific logic.
- **Risks:** Wrapper itself is low risk; correctness depends entirely on `hostSupports()` implementations and their runtime assumptions.
- **Study notes:** This file defines package contract and documentation intent (Linux checks + parser presence + no Docker-in-Docker).

### `sources/virtualization-containers/containerd/pkg/apparmor/apparmor_linux.go`
- **Purpose:** Linux implementation of AppArmor capability probing with one-time cached evaluation.
- **Important symbols/config:**  
  - `appArmorSupported bool`: cached result.  
  - `checkAppArmor sync.Once`: ensures probe runs once per process.  
  - `hostSupports() bool`: probe logic.  
  - Paths checked: `/sys/kernel/security/apparmor`, `/sbin/apparmor_parser`, `/sys/module/apparmor/parameters/enabled`.  
  - Env gate: `os.Getenv("container") == ""` blocks support when running inside a container.
- **Dependencies:** Standard library `os`, `sync`; Linux sysfs layout; presence of `apparmor_parser` binary at a fixed path.
- **Integration role:** Central runtime gate used before enabling/loading AppArmor profiles in containerd on Linux hosts.
- **Risks:**  
  - Hardcoded parser path (`/sbin/apparmor_parser`) may fail on distros using different locations.  
  - `sync.Once` caches first observed state; later system/env changes are ignored until process restart.  
  - Docker-in-Docker detection relies only on `container` env var and may produce false positives/negatives.  
  - Read of `enabled` expects leading `'Y'`; unusual kernel output formats could mis-detect.
- **Study notes:** Derived from runc/libcontainer logic with extra checks (parser presence + container env). Good candidate to compare against upstream runc drift.

### `sources/virtualization-containers/containerd/pkg/apparmor/apparmor_unsupported.go`
- **Purpose:** Non-Linux fallback implementation.
- **Important symbols/config:** Build tag `//go:build !linux`; `hostSupports()` always returns `false`.
- **Dependencies:** Go build tags only; no runtime OS probing.
- **Integration role:** Ensures consistent API behavior across platforms and avoids accidental AppArmor enablement where unsupported.
- **Risks:** Minimal; intentionally conservative. Any non-Linux AppArmor-like environment is explicitly not considered.
- **Study notes:** Confirms package portability strategy: compile-time platform split with safe default false.

