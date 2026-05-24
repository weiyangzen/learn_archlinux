# Research: sources/virtualization-containers/podman/vendor/github.com/tklauser/numcpus/numcpus_list_unsupported.go

Source group: `group-035506-4c36ae7d81c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/tklauser/numcpus/.cirrus.yml`
- **Purpose:** CI config for validating this library on FreeBSD 13.5 and 14.2.
- **Important symbols/config:** `CIRRUS_CLONE_DEPTH: 1`, `GO_VERSION: go1.25.0`; per-task `install_script`, `build_script`, `test_script` (`test -race ./...`).
- **Dependencies:** Cirrus CI FreeBSD images, `pkg install go`, `golang.org/dl/<GO_VERSION>` bootstrap tool.
- **Integration role:** Ensures BSD support paths in `numcpus_bsd.go` keep building/testing.
- **Risks:** Pinned future/new Go toolchain can break if unavailable; race tests on FreeBSD can be slower/flakier.
- **Study notes:** CI explicitly prioritizes FreeBSD coverage rather than Linux/Windows here.

## `sources/virtualization-containers/podman/vendor/github.com/tklauser/numcpus/LICENSE`
- **Purpose:** Apache License 2.0 terms for redistribution/use.
- **Important symbols/config:** Standard Apache-2.0 clauses: copyright grant, patent grant/termination, NOTICE retention.
- **Dependencies:** None (legal metadata file).
- **Integration role:** Governs vendored usage inside Podman distribution.
- **Risks:** Downstream redistributors must preserve license/attribution conditions.
- **Study notes:** No custom license exceptions; plain upstream Apache-2.0 text.

## `sources/virtualization-containers/podman/vendor/github.com/tklauser/numcpus/README.md`
- **Purpose:** High-level package behavior and sample usage.
- **Important symbols/config:** Documents `GetOnline`, `GetPossible`, and sysfs/sysctl data sources.
- **Dependencies:** References Linux kernel docs; pkg.go.dev and GitHub Actions badges.
- **Integration role:** Consumer-facing contract summary for vendored lib.
- **Risks:** README OS support list omits Windows while code supports Windows (`numcpus_windows.go`) -> doc drift risk.
- **Study notes:** Clarifies unsupported-platform behavior via `ErrNotSupported`.

## `sources/virtualization-containers/podman/vendor/github.com/tklauser/numcpus/numcpus.go`
- **Purpose:** Public API surface and platform-agnostic wrappers.
- **Important symbols/config:** `ErrNotSupported`; exported functions `Get*` and `List*` delegating to OS-specific unexported implementations.
- **Dependencies:** Go `errors`; build-tag-selected files provide `get*/list*`.
- **Integration role:** Stable entry point used by callers without platform conditionals.
- **Risks:** Behavior consistency depends on each OS backend honoring same semantics.
- **Study notes:** Clean separation: exported API + per-OS backends.

## `sources/virtualization-containers/podman/vendor/github.com/tklauser/numcpus/numcpus_bsd.go`
- **Purpose:** Darwin/BSD implementation via sysctl.
- **Important symbols/config:** Build tag `darwin || dragonfly || freebsd || netbsd || openbsd`; sysctls `hw.ncpu`, `hw.ncpuonline`, FreeBSD-only `kern.smp.maxcpus`.
- **Dependencies:** `golang.org/x/sys/unix`, `runtime.GOOS`.
- **Integration role:** Supplies `get*` funcs for BSD-family targets.
- **Risks:** `hw.ncpuonline` fallback logic only for NetBSD/OpenBSD; offline CPUs unsupported.
- **Study notes:** `getPossible/getPresent/getConfigured` all map to `hw.ncpu` here.

## `sources/virtualization-containers/podman/vendor/github.com/tklauser/numcpus/numcpus_linux.go`
- **Purpose:** Linux implementation reading sysfs CPU topology and affinity.
- **Important symbols/config:** `sysfsCPUBasePath=/sys/devices/system/cpu`; files `offline/online/possible/present`; parser helpers `countCPURange`, `listCPURange`; affinity fallback in `getOnline`.
- **Dependencies:** `os`, `filepath`, `strconv`, `strings`, `golang.org/x/sys/unix`.
- **Integration role:** Most feature-complete backend, including list APIs and kernel max.
- **Risks:** Parsing depends on kernel file formatting; `strings.SplitSeq` requires newer Go; `getConfigured` counts `cpuN` dirs (filesystem view may differ in containerized/masked sysfs).
- **Study notes:** Empty `offline` file intentionally treated as valid zero.

## `sources/virtualization-containers/podman/vendor/github.com/tklauser/numcpus/numcpus_list_unsupported.go`
- **Purpose:** Non-Linux stubs for list-returning APIs.
- **Important symbols/config:** Build tag `!linux`; all `list*` return `nil, ErrNotSupported`.
- **Dependencies:** `ErrNotSupported` from `numcpus.go`.
- **Integration role:** Keeps package compile-complete where only count APIs are available.
- **Risks:** `nil` slice on unsupported platforms may require caller nil-checks if expecting empty list.
- **Study notes:** Count APIs may still work on non-Linux; only list APIs are Linux-only.

## `sources/virtualization-containers/podman/vendor/github.com/tklauser/numcpus/numcpus_solaris.go`
- **Purpose:** Solaris backend via `sysconf`.
- **Important symbols/config:** Build tag `solaris`; constants `_SC_NPROCESSORS_CONF`, `_SC_NPROCESSORS_ONLN`, `_SC_NPROCESSORS_MAX`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Provides counts for configured/online/kernel max on Solaris.
- **Risks:** Offline count unsupported; numeric `sysconf` constants hardcoded from system header.
- **Study notes:** `getPossible` and `getPresent` both map to configured count.

## `sources/virtualization-containers/podman/vendor/github.com/tklauser/numcpus/numcpus_unsupported.go`
- **Purpose:** Catch-all backend for unsupported OS targets.
- **Important symbols/config:** Negative build tag excluding all known supported OSes; every `get*` returns `ErrNotSupported`.
- **Dependencies:** `ErrNotSupported`.
- **Integration role:** Prevents missing symbol errors and gives explicit runtime unsupported signal.
- **Risks:** Any newly supported OS must be added to build tags or it will stay in this fallback.
- **Study notes:** Maintains API portability without silent incorrect values.

## `sources/virtualization-containers/podman/vendor/github.com/tklauser/numcpus/numcpus_windows.go`
- **Purpose:** Windows backend via processor group APIs.
- **Important symbols/config:** `windows.GetActiveProcessorCount(windows.ALL_PROCESSOR_GROUPS)`, `windows.GetMaximumProcessorCount`.
- **Dependencies:** `golang.org/x/sys/windows`.
- **Integration role:** Enables `GetConfigured/GetOnline/GetPossible/GetPresent/GetKernelMax` on Windows.
- **Risks:** Offline CPUs unsupported; multiple methods intentionally collapse to active count, so semantics differ from Linux’s richer topology distinctions.
- **Study notes:** Processor-group-aware calls avoid undercounting on large core-count systems.

