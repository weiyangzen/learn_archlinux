# Research: sources/virtualization-containers/runc/libcontainer/standard_init_linux.go

Source group: `group-037031-42c52030cefe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/libcontainer/rootfs_linux.go`
- **Purpose:** Core rootfs/mount orchestration for container init: preparing root mount namespace, mounting configured filesystems, `/dev` setup, pivot/chroot, read-only remounting, proc/sys safety checks, and path masking.
- **Important symbols/config:**
  - `prepareRootfs`, `finalizeRootfs`, `mountToRootfs`, `mountEntry.mountPropagate` are the main lifecycle path.
  - `mountConfig` carries shared mount context (`root`, SELinux label, cgroup2 path, rootless cgroup flags, cgroupns flag).
  - `checkProcMount` enforces policy for mounts on/under `/proc`.
  - `needsSetupDev`, `createDevices`, `setupPtmx`, `setupDevSymlinks`, `reOpenDevNull` manage `/dev`.
  - `mountCgroupV1` / `mountCgroupV2` implement cgroup mount behavior and fallback logic.
  - `maskPaths`, `maskDir`, `readonlyPath`, `remountReadonly` implement hardening and ro semantics.
- **Dependencies:**
  - Kernel/syscall heavy: `unix`, mount propagation flags, `pivot_root`, `chroot`, `mount_setattr`.
  - runc internals: `pathrs`, `linux`, `sys`, `utils`, sync protocol (`syncSocket` + mountfd exchange).
  - external libs: `cgroups`, `mountinfo`, `selinux/label`, `fileutils`.
- **Integration role:** Used by standard container init path to materialize OCI mount/device/rootfs config safely before `execve`.
- **Risks/hard parts:**
  - TOCTOU around reopening mountpoints (`reopenAfterMount` explicitly documents residual race until move_mount-based path).
  - Complex bind-remount flag semantics and kernel quirks for locked flags/atime.
  - Rootless/userns fallbacks (cgroup2 bind/mask behavior) can silently diverge from privileged path.
  - `--no-pivot` path (`msMoveRoot`) is security-sensitive and best-effort.
- **Study notes:**
  - Trace call chain: `prepareRoot` → per-mount `setupAndMountToRootfs`/`mountToRootfs` → hooks sync → `pivotRoot|msMoveRoot|chroot` → `finalizeRootfs`.
  - Focus on `checkProcMount` allowlist and why `/proc` is special.
  - Compare `mountViaFds` usage vs path-based mounts to understand escape mitigation.

## `sources/virtualization-containers/runc/libcontainer/rootfs_linux_test.go`
- **Purpose:** Unit tests for rootfs safety helpers, mainly `/proc` mount validation and `/dev` setup decision logic.
- **Important symbols/config:**
  - `TestCheck*` cases validate `checkProcMount` behavior for allowed/disallowed targets.
  - `TestNeedsSetupDev*` verifies `needsSetupDev` depends on destination path `/dev`, not source strictness.
- **Dependencies:** `testing`, `configs.Mount`, `unix` mount flags.
- **Integration role:** Regression coverage for mount-policy logic that protects against unsafe proc overlays/binds.
- **Risks/gaps:**
  - Tests are table-like but explicit; coverage for many edge cases in huge `rootfs_linux.go` is still limited.
  - No direct tests here for copy-up, cgroup mount fallback, or `reopenAfterMount` race behavior.
- **Study notes:** Good first file to infer intended `checkProcMount` contract before reading production code.

## `sources/virtualization-containers/runc/libcontainer/setns_init_linux.go`
- **Purpose:** Init sequence for `exec` into an existing container namespace set (`setns` path).
- **Important symbols/config:**
  - `linuxSetnsInit.Init()` applies keyring, console/pidfd setup, `no_new_privs`, scheduler/IO priority/personality/mempolicy, seccomp timing, apparmor, namespace finalization, then `exec`.
  - Dual seccomp placement: early if privileged (`!NoNewPrivileges`), late if `NoNewPrivileges`.
  - `utils.UnsafeCloseFrom` before exec is explicit CVE-2024-21626 mitigation.
- **Dependencies:** SELinux, AppArmor, seccomp, keyring, low-level `unix.Prctl`, `linux.Exec`, sync protocol to parent.
- **Integration role:** Complements `standard_init_linux.go`; used when joining existing container rather than creating fresh mount/net state.
- **Risks/hard parts:**
  - Ordering-sensitive security operations (seccomp/caps/exec label/fd-closing).
  - Must avoid fd operations after `UnsafeCloseFrom`.
- **Study notes:** Compare line-by-line with `linuxStandardInit.Init()` to understand what is skipped in setns mode (no `prepareRootfs`, fewer namespace setup steps).

## `sources/virtualization-containers/runc/libcontainer/standard_init_linux.go`
- **Purpose:** Main first-process container init path for new container startup.
- **Important symbols/config:**
  - `linuxStandardInit.Init()` orchestrates network/route setup, rootfs prep/finalize, hostname/domainname, apparmor/sysctl, readonly/masked paths, scheduler/ioprio/personality/mempolicy, hooks, seccomp, fifo handshake, and final exec.
  - `getSessionRingParams()` keyring permission model differs for userns vs non-userns.
  - Parent-death signal capture/restore and parent PID consistency check guard lifecycle correctness.
  - FIFO reopen/write sync gates actual container process exec.
- **Dependencies:** Depends directly on rootfs helpers (`prepareRootfs`, `finalizeRootfs`, `readonlyPath`, `maskPaths`) plus SELinux/AppArmor/seccomp/system helpers.
- **Integration role:** Central runtime path implementing OCI create/start semantics and hook timing.
- **Risks/hard parts:**
  - Very strict ordering constraints; moving seccomp/hooks/finalizeNamespace can break functionality or security.
  - Legacy compatibility behaviors (hook env defaults, fifo flow, older kernel CVE workarounds) are easy to regress.
- **Study notes:** Read in phases: pre-rootfs, rootfs+mount namespace, post-rootfs security, parent sync+seccomp, pre-exec handshake, fd sanitization.

## `sources/virtualization-containers/runc/libcontainer/state_linux.go`
- **Purpose:** Container lifecycle state machine plus destroy semantics.
- **Important symbols/config:**
  - `containerState` interface: `transition`, `destroy`, `status`.
  - Concrete states: `stoppedState`, `createdState`, `runningState`, `pausedState`, `restoredState`, `loadedState`.
  - `stateTransitionError` standardizes invalid transition errors.
  - Shared `destroy(c *Container)` tears down cgroup/IntelRDT/state dir and runs poststop hooks.
- **Dependencies:** Container internals (`cgroupManager`, hooks, currentOCIState), cgroups freeze/thaw, unix signals.
- **Integration role:** Governs legal API operations and cleanup behavior across create/run/pause/restore/load flows.
- **Risks/hard parts:**
  - Transition rules are distributed across types; subtle inconsistency risk.
  - Destroy path for shared PID namespace intentionally SIGKILLs remaining processes best-effort.
- **Study notes:** Map allowed transitions per state; then correlate with test expectations in `state_linux_test.go`.

## `sources/virtualization-containers/runc/libcontainer/state_linux_test.go`
- **Purpose:** Validates state status reporting and transition allow/deny behavior.
- **Important symbols/config:**
  - `states` map defines expected `Status` for each state type.
  - `testTransitions` checks both allowed transitions and that all others return `*stateTransitionError`.
- **Dependencies:** `testing`, `reflect`, `errors`.
- **Integration role:** Regression safety net for lifecycle invariants in `state_linux.go`.
- **Risks/gaps:**
  - Focuses on transition API; does not deeply test state-specific `destroy()` side effects.
- **Study notes:** Useful executable spec for legal transitions.

## `sources/virtualization-containers/runc/libcontainer/stats_linux.go`
- **Purpose:** Minimal aggregate stats struct for container metrics.
- **Important symbols/config:**
  - `Stats` fields: network interfaces, cgroup stats, Intel RDT stats.
- **Dependencies:** `opencontainers/cgroups`, `intelrdt`, `runc/types` network interface type.
- **Integration role:** Data model passed to callers for observability/monitoring.
- **Risks:** Struct-only file; risk is mostly compatibility when upstream stats schema changes.
- **Study notes:** Follow usages of `Stats` construction/serialization elsewhere for full semantics.

## `sources/virtualization-containers/runc/libcontainer/sync.go`
- **Purpose:** Parent-child synchronization protocol over `syncSocket` during init.
- **Important symbols/config:**
  - `syncType` constants define protocol phases (`procReady`, `procRun`, `procHooks`, `procMountPlease`, `procMountFd`, `procSeccomp`, etc.).
  - `syncT` message includes typed payload (`Arg`) and optional FD transfer marker (`syncFlagHasFd`).
  - `doWriteSync`/`doReadSync` handle JSON packets + SCM_RIGHTS fd passing via `cmsg`.
  - `procError` is special: decodes into `initError`.
- **Dependencies:** `encoding/json`, `internal/cmsg`, `syncSocket` packet layer, `logrus`.
- **Integration role:** Critical control-plane handshake for mountfd broker flow, hooks, seccomp fd passing, and init readiness.
- **Risks/hard parts:**
  - Protocol mismatch causes deadlock or opaque init failures.
  - Strict expected message ordering enforced by `readSyncFull`.
- **Study notes:** Read together with call sites in init/rootfs code to reconstruct full state machine.

## `sources/virtualization-containers/runc/libcontainer/sync_unix.go`
- **Purpose:** Unix-specific packet socket wrapper for sync protocol using `SOCK_SEQPACKET`.
- **Important symbols/config:**
  - `syncSocket` wraps `*os.File` with closed-state tracking.
  - `ReadPacket` peeks packet length (`Recvfrom` with `MSG_TRUNC|MSG_PEEK`) then reads exact packet.
  - `newSyncSockpair` creates cloexec local seqpacket pair for parent/child sync.
- **Dependencies:** `internal/linux.Recvfrom`, `golang.org/x/sys/unix`, atomic bool.
- **Integration role:** Transport layer used by `sync.go` to avoid stream-decoder issues with packet sockets.
- **Risks/hard parts:**
  - Any divergence from packet semantics can hang protocol reads.
  - Zero-size packet interpreted as EOF; relies on seqpacket behavior and peer closure.
- **Study notes:** Key detail is why plain `json.Decoder` on socket stream is avoided; packet framing is explicit here.

