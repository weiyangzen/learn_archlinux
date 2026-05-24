# Research: sources/virtualization-containers/runc/libcontainer/configs/namespaces_syscall_unsupported.go

Source group: `group-037034-293f9e8bb561`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/libcontainer/configs/config.go`
- **Purpose:** Core configuration model for libcontainer: process isolation, namespaces, cgroups, mounts, security policy (seccomp/caps), hooks, scheduling, and affinity.
- **Important symbols/config:**
  - `Config` is the central runtime config object (rootfs, namespaces, cgroups, seccomp, hooks, labels, rootless flags, scheduler, I/O priority, CPU affinity).
  - Security types: `Seccomp`, `Action`, `Operator`, `Syscall`, `Arg`, `Capabilities`.
  - Hook model: `HookName`, lifecycle constants (`Prestart`, `CreateRuntime`, ...), `Hooks`, `HookList`, `Hook` interface, `FuncHook`, `CommandHook`.
  - CPU/scheduler helpers: `ToSchedAttr`, `ToCPUSet`, `ConvertCPUAffinity`.
- **Dependencies:** `opencontainers/runtime-spec/specs-go`, `opencontainers/cgroups`, `x/sys/unix`, `logrus`, stdlib (`exec`, `json`, `time`, `unsafe`, etc.).
- **Integration role:** Translation layer between OCI-ish config input and kernel-facing structures (`unix.SchedAttr`, `unix.CPUSet`, clone namespace setup, hook execution contract).
- **Risks:**
  - `Command.Dir` exists in JSON/schema but is not assigned into `exec.Cmd` in `Command.Run`, so working-directory control appears ignored.
  - `Hooks.MarshalJSON` serializes only `CommandHook`; other hook implementations are dropped with warning.
  - CPU set parsing is strict in some ways (range syntax) but permissive for extra commas/spaces; callers must validate expected behavior.
- **Study notes:** Understand lifecycle ordering of hook names and which namespace each runs in; this controls side effects and privilege boundaries.

## `sources/virtualization-containers/runc/libcontainer/configs/config_linux.go`
- **Purpose:** Linux-specific UID/GID mapping utilities and personality constants.
- **Important symbols/config:** `HostUID`, `HostGID`, `HostRootUID`, `HostRootGID`, `hostIDFromMapping`, `LinuxPersonality`, `PerLinux`, `PerLinux32`.
- **Dependencies:** `math` for `MaxInt`; userns presence checked via `Namespaces.Contains(NEWUSER)`.
- **Integration role:** Converts container IDs to host IDs when user namespaces are enabled; used before host-level syscalls needing `int` IDs.
- **Risks:** Missing mappings or gaps return hard errors; very large mapped IDs rejected on small-int platforms.
- **Study notes:** Mapping is first-match linear scan over `[]IDMap`; mapping order and overlap semantics matter.

## `sources/virtualization-containers/runc/libcontainer/configs/config_linux_test.go`
- **Purpose:** Unit tests for namespace removal and root UID/GID mapping behavior.
- **Important symbols/config:** `HookNameList` test helper; tests for `Remove`, `HostRootUID`, `HostRootGID` with/without `NEWUSER`.
- **Dependencies:** Go `testing`; `Config`, `Namespaces`, `IDMap`.
- **Integration role:** Guards basic userns mapping expectations.
- **Risks:** Coverage is narrow (no error-path assertions for missing mappings/range overflow).
- **Study notes:** `HookNameList` is reused by other tests, creating cross-test coupling.

## `sources/virtualization-containers/runc/libcontainer/configs/config_test.go`
- **Purpose:** Tests JSON (un)marshalling and execution behavior of hooks.
- **Important symbols/config:** `TestUnmarshalHooks`, `TestMarshalHooks`, round-trip tests, `FuncHook`/`CommandHook` run tests, timeout behavior.
- **Dependencies:** `configs` package API, `runtime-spec/specs-go`, `os`, `time`, `reflect`.
- **Integration role:** Verifies serialized hook contract and runtime hook execution semantics (stdin state JSON, env propagation, timeout kill path).
- **Risks:**
  - Uses `/tmp` and `/bin/sleep`; platform/environment-sensitive.
  - String-equality assertions on full JSON output are brittle to encoding changes.
- **Study notes:** Demonstrates expected state payload contract for external hook executables.

## `sources/virtualization-containers/runc/libcontainer/configs/configs_fuzzer.go`
- **Purpose:** Fuzz target for hook JSON unmarshal robustness.
- **Important symbols/config:** `//go:build gofuzz`, `FuzzUnmarshalJSON`.
- **Dependencies:** `Hooks.UnmarshalJSON`.
- **Integration role:** Hardens parser against malformed input.
- **Risks:** Only exercises unmarshal path; no semantic/property checks.
- **Study notes:** Minimal harness, useful as crash detector rather than correctness oracle.

## `sources/virtualization-containers/runc/libcontainer/configs/doc.go`
- **Purpose:** Package-level documentation stub.
- **Important symbols/config:** `package configs` doc comment.
- **Dependencies:** None.
- **Integration role:** Defines package description for Go docs.
- **Risks:** Very high-level; no behavior detail.
- **Study notes:** Entry point only; real semantics live in per-file comments/types.

## `sources/virtualization-containers/runc/libcontainer/configs/intelrdt.go`
- **Purpose:** Intel RDT/resctrl configuration model.
- **Important symbols/config:** `IntelRdt` (`ClosID`, `Schemata`, `L3CacheSchema`, `MemBwSchema`, `EnableMonitoring`).
- **Dependencies:** None direct.
- **Integration role:** Carries cache/memory-bandwidth control settings into runtime setup.
- **Risks:** Schema fields are free-form strings; validation likely deferred elsewhere.
- **Study notes:** `Schemata` appears to supersede single-schema fields for generic resctrl writes.

## `sources/virtualization-containers/runc/libcontainer/configs/memorypolicy.go`
- **Purpose:** NUMA memory policy config representation.
- **Important symbols/config:** `LinuxMemoryPolicy` with `Mode`, `Flags`, `Nodes`.
- **Dependencies:** `x/sys/unix` (`CPUSet` used as node mask container).
- **Integration role:** Data carrier for `set_mempolicy`-style runtime setup.
- **Risks:** No inline validation of mode/flags/node consistency.
- **Study notes:** Reuses `CPUSet` as bitmask storage for NUMA nodes, not CPUs.

## `sources/virtualization-containers/runc/libcontainer/configs/mount.go`
- **Purpose:** Defines runc-specific mount extension bit flags.
- **Important symbols/config:** `EXT_COPYUP`.
- **Dependencies:** None.
- **Integration role:** Option flag for tmpfs-over-dir copy-up semantics.
- **Risks:** Single bit constant here; behavior implemented elsewhere.
- **Study notes:** Marked with linter suppression due to ALL_CAPS naming.

## `sources/virtualization-containers/runc/libcontainer/configs/mount_linux.go`
- **Purpose:** Linux mount configuration types and helpers.
- **Important symbols/config:** `MountIDMapping`, `Mount` (source/destination/device/flags/propagation/data/`RecAttr`/`IDMapping`), `IsBind`, `IsIDMapped`.
- **Dependencies:** `x/sys/unix` (`MountAttr`, `MS_BIND`).
- **Integration role:** Encodes mount operations including newer idmapped mount semantics (`MOUNT_ATTR_IDMAP`).
- **Risks:** Constraints (e.g., `UserNSPath` mutually exclusive with mapping slices) are documented but not enforced in this file.
- **Study notes:** `ClearedFlags` explicitly tracks “user asked to unset this flag,” which is important for merge/default logic.

## `sources/virtualization-containers/runc/libcontainer/configs/mount_unsupported.go`
- **Purpose:** Non-Linux fallback stub for `Mount`.
- **Important symbols/config:** Empty `Mount` type; `IsBind` returns `false`.
- **Dependencies:** Build tag `!linux`.
- **Integration role:** Keeps package compiling on unsupported platforms.
- **Risks:** API surface differs from Linux (`IsIDMapped` absent), so cross-platform call sites must be guarded.
- **Study notes:** Pure compatibility shim, no runtime behavior.

## `sources/virtualization-containers/runc/libcontainer/configs/namespaces.go`
- **Purpose:** Core namespace type aliases.
- **Important symbols/config:** `NamespaceType`, `Namespaces`.
- **Dependencies:** None.
- **Integration role:** Shared definitions used by Linux/unsupported implementations.
- **Risks:** None alone; behavior is in platform files.
- **Study notes:** Minimal foundation file.

## `sources/virtualization-containers/runc/libcontainer/configs/namespaces_linux.go`
- **Purpose:** Linux namespace constants and collection management.
- **Important symbols/config:** Namespace constants (`NEWNET`, `NEWUSER`, ...), `NsName`, `IsNamespaceSupported`, `NamespaceTypes`, `Namespace` struct, methods `GetPath`, `Add`, `Remove`, `Contains`, `PathOf`.
- **Dependencies:** `os.Stat` against `/proc/self/ns/*`, `sync.Mutex`, `slices.Delete`.
- **Integration role:** Supplies namespace declaration, support probing cache, and config mutation helpers.
- **Risks:**
  - `supportedNamespaces` cache is process-lifetime; does not react to dynamic environment changes.
  - Unknown namespace type silently maps to `""`/unsupported in some helpers.
- **Study notes:** Ordering in `NamespaceTypes` intentionally keeps `NEWUSER` first.

## `sources/virtualization-containers/runc/libcontainer/configs/namespaces_syscall.go`
- **Purpose:** Linux syscall flag mapping for namespace operations.
- **Important symbols/config:** `Namespace.Syscall`, `namespaceInfo`, `Namespaces.CloneFlags`, `Namespaces.IsPrivate`.
- **Dependencies:** `x/sys/unix` clone constants.
- **Integration role:** Converts high-level namespace config into `clone`/`unshare` bitmasks.
- **Risks:** `namespaceInfo` map lookup default-zero if unknown type reaches `CloneFlags`.
- **Study notes:** `CloneFlags` skips entries with `Path != ""` (shared/joined namespace).

## `sources/virtualization-containers/runc/libcontainer/configs/namespaces_syscall_unsupported.go`
- **Purpose:** Non-Linux/non-Windows stubs for namespace syscall helpers.
- **Important symbols/config:** `Syscall` and `CloneFlags` panic.
- **Dependencies:** Build tag `!linux && !windows`.
- **Integration role:** Compile-time placeholder preventing silent misuse.
- **Risks:** Runtime panic if called on unsupported targets.
- **Study notes:** Explicit failure model rather than no-op.

## `sources/virtualization-containers/runc/libcontainer/configs/namespaces_unsupported.go`
- **Purpose:** Non-Linux placeholder `Namespace` type.
- **Important symbols/config:** Empty struct.
- **Dependencies:** Build tag `!linux`.
- **Integration role:** Package compatibility for non-Linux builds.
- **Risks:** Missing fields/method behavior vs Linux implementation.
- **Study notes:** Structural stub only.

## `sources/virtualization-containers/runc/libcontainer/configs/netdevices.go`
- **Purpose:** Model for network devices moved into container netns.
- **Important symbols/config:** `LinuxNetDevice{Name}`.
- **Dependencies:** None.
- **Integration role:** Used by `Config.NetDevices` map.
- **Risks:** Minimal schema; richer device attributes must be handled elsewhere.
- **Study notes:** Complements (not replaces) broader `Network` struct.

## `sources/virtualization-containers/runc/libcontainer/configs/network.go`
- **Purpose:** Container network interface and route configuration models.
- **Important symbols/config:** `Network` (type/name/bridge/IPs/MTU/txqlen/veth options), `Route` (destination/source/gateway/interface).
- **Dependencies:** None direct.
- **Integration role:** Data contract for network namespace provisioning at container startup.
- **Risks:** Strings are unvalidated here (CIDR/IP/interface correctness handled downstream).
- **Study notes:** Supports both IPv4 and IPv6 fields, plus host-side veth naming.

## `sources/virtualization-containers/runc/libcontainer/configs/tocpuset_test.go`
- **Purpose:** Table-driven tests for CPU affinity string parsing (`ToCPUSet`).
- **Important symbols/config:** Valid/invalid cases, helper to set large CPU indexes.
- **Dependencies:** `testing`, `x/sys/unix`.
- **Integration role:** Locks down parser behavior for whitespace, commas, ranges, bounds, and empty-set handling.
- **Risks:** Upper-bound error case assumes fixed max (`1024`) from current `CPUSet` size; could vary by platform/ABI.
- **Study notes:** Confirms “empty input means unset (`nil`)” and “syntactically present but no members is error.”

