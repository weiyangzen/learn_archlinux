# Research: sources/virtualization-containers/podman/libpod/volume_internal_freebsd.go

Source group: `group-034645-c03cab7913e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/libpod/state.go`
- **Purpose:** Defines `State`, the central persistence abstraction for libpod runtime objects (containers, pods, volumes, networks, exec sessions, exit codes).
- **Important symbols/configuration:**  
  - `State` interface (very broad API surface).  
  - CRUD + lookup methods for `Container`, `Pod`, `Volume`.  
  - Sync contract: callers should `UpdateContainer`/`UpdatePod` before using mutable state.  
  - High-risk mutators: `RewriteContainerConfig`, `RewritePodConfig`, `RewriteVolumeConfig`.
- **Dependencies:** Uses libpod model types plus `go.podman.io/common/libnetwork/types` for network attachment state.
- **Integration role:** This is the boundary between runtime logic and backend DB implementations (e.g., SQLite, in-memory).
- **Risks:**  
  - Interface bloat increases implementation and test burden.  
  - Rewrite methods can violate cross-process consistency if multiple libpod instances run concurrently.  
  - Callers can get stale state if sync/update contract is skipped.
- **Study notes:** Read this first when mapping data lifecycle and backend responsibilities.

## `sources/virtualization-containers/podman/libpod/state_test.go`
- **Purpose:** Behavioral contract tests for `State` implementations.
- **Important symbols/configuration:**  
  - `testedStates` map currently includes `"sqlite"` via `getEmptySqliteState`.  
  - `runForAllStates` enables backend-agnostic test execution.  
  - Tests enforce ID/name uniqueness, pod/container namespace separation, dependency constraints, save/update semantics, and rewrite behavior.
- **Dependencies:** `testify/assert`, `testify/require`, libpod `define`, lock manager, storage config.
- **Integration role:** Guards backend conformance to interface semantics; catches regression in DB-backed state operations.
- **Risks:**  
  - Only SQLite is active in `testedStates`; other backends would need inclusion to share coverage.  
  - File is very large; hard to maintain and reason about failures quickly.
- **Study notes:** Use as executable spec for allowed/forbidden transitions (especially dependency and pod membership rules).

## `sources/virtualization-containers/podman/libpod/stats_common.go`
- **Purpose:** Cross-platform container stats entrypoint and CPU helper wrapper.
- **Important symbols/configuration:**  
  - `(*Container).GetContainerStats(previousStats)` sets base fields, syncs state, checks running/paused, fills network + platform stats.  
  - `GetOnlineCPUs` delegates to platform-specific `getOnlineCPUs`.
- **Dependencies:** `define.ContainerStats`, container locking/sync, `getContainerNetIO`, platform hooks.
- **Integration role:** Common orchestration layer used by API/CLI stats paths.
- **Risks:**  
  - Returns mostly zero/default stats for non-running containers; callers must handle that shape.  
  - Requires consistent `previousStats` handling for accurate CPU percentages.
- **Study notes:** Start here, then read `stats_linux.go` or `stats_freebsd.go`.

## `sources/virtualization-containers/podman/libpod/stats_freebsd.go`
- **Purpose:** FreeBSD implementation of container resource stats.
- **Important symbols/configuration:**  
  - Uses jail-based accounting via `rctl.GetRacct("jail:"+jailName)`.  
  - Maps racct keys (`cputime`, `memoryuse`, `maxproc`, `wallclock`, `pcpu`, `readbps`, `writebps`) into `ContainerStats`.  
  - `getMemLimit()` caps configured limit by physical memory.
- **Dependencies:** `pkg/rctl`, `storage/pkg/system` meminfo, `unix.SysctlUint32` for CPU count.
- **Integration role:** Supplies platform-specific metrics for common stats path.
- **Risks:**  
  - Sparse/default handling for many racct keys may hide missing metrics.  
  - Restart detection resets prior stats in a minimal way (`previousStats = &define.ContainerStats{}` comment indicates unresolved cleanup).
- **Study notes:** Compare key mapping with Linux for parity gaps.

## `sources/virtualization-containers/podman/libpod/stats_linux.go`
- **Purpose:** Linux implementation of container resource stats from cgroups.
- **Important symbols/configuration:**  
  - Loads cgroup via `c.cGroupPath()` + `cgroups.Load`.  
  - Handles race where cgroup disappears during `Stat()`, mapping to `define.ErrCtrStopped`.  
  - Computes CPU %, average CPU, memory %, PID count, block I/O totals.
- **Dependencies:** `github.com/opencontainers/cgroups` stats struct, podman/common cgroups wrapper, `unix.SchedGetaffinity`.
- **Integration role:** Primary metrics source on Linux for `GetContainerStats`.
- **Risks:**  
  - cgroup stat collection is non-atomic; intermittent errors are expected in stop/restart windows.  
  - Memory limit logic depends on syscall data and cgroup-reported limits.
- **Study notes:** Inspect `calculateCPUPercent` and `calculateBlockIO` when validating stats deltas.

## `sources/virtualization-containers/podman/libpod/storage.go`
- **Purpose:** Storage service wrapper for container filesystem lifecycle and metadata.
- **Important symbols/configuration:**  
  - `storageService` over `storage.Store`.  
  - `RuntimeContainerMetadata` JSON stored in c/storage metadata (image info, name, mount label, created time).  
  - Core operations: create/delete container storage, metadata get/set, mount/unmount, mountpoint/workdir/rundir lookup.
- **Dependencies:** c/storage, image transport/reference APIs, OCI image config (`v1.Image`), `define` errors, SELinux labels from storage container object.
- **Integration role:** Bridges libpod runtime/container creation with lower-level storage primitives.
- **Risks:**  
  - Partial create rollback relies on deferred delete; failures there can leave residue.  
  - Metadata JSON schema changes can break mount flows (`MountContainerImage` unmarshal).  
  - Name/layer naming side effects may impact tooling assumptions.
- **Study notes:** Follow `CreateContainerStorage` end-to-end to understand container rootfs provisioning.

## `sources/virtualization-containers/podman/libpod/util.go`
- **Purpose:** Misc shared helpers across mounts, deep-copy, seccomp path selection, HTTP hijack framing, inspect ports, filesystem helpers, GPU CDI vendor/device conversion.
- **Important symbols/configuration:**  
  - Mount ordering: `parts`, `sortMounts`.  
  - `JSONDeepCopy` via marshal/unmarshal.  
  - `DefaultSeccompPath` precedence: config override -> override path -> default path.  
  - HTTP attach framing: `makeHTTPAttachHeader`, `writeHijackHeader`.  
  - GPU helpers: `discoverGPUVendorFromCDI`, `gpusToCDIDevices`.
- **Dependencies:** runtime spec mounts, selinux labeling, API version helper, libnetwork port mapping type, CDI vendor lister interface.
- **Integration role:** Reused utilities for container setup, API compatibility, and GPU option translation.
- **Risks:**  
  - Vendor detection is whitelist-based (`nvidia.com`, `amd.com`) and order-dependent.  
  - JSON deep copy can silently drop non-JSON-serializable fields.  
  - Hijack header version branching must stay aligned with client expectations.
- **Study notes:** Useful “glue” file; track callsites to see real behavior impact.

## `sources/virtualization-containers/podman/libpod/util_freebsd.go`
- **Purpose:** FreeBSD variants for labeling/unmount helpers.
- **Important symbols/configuration:**  
  - `LabelVolumePath` is a no-op (returns nil).  
  - `Unmount` uses `unix.MNT_FORCE`.
- **Dependencies:** `unix.Unmount`, logrus.
- **Integration role:** OS-specific override layer for shared utility API.
- **Risks:** No SELinux-equivalent labeling on FreeBSD; behavior diverges from Linux security model.
- **Study notes:** Keep in mind cross-OS semantic differences when debugging volumes.

## `sources/virtualization-containers/podman/libpod/util_linux.go`
- **Purpose:** Linux-specific utility implementations for cgroup existence/systemd slice creation, SELinux labeling, and unmount behavior.
- **Important symbols/configuration:**  
  - `systemdSliceFromPath`, `assembleSystemdCgroupName`, `makeSystemdCgroup`, `deleteSystemdCgroup`.  
  - Rootless path logic in systemd cgroup naming.  
  - `LabelVolumePath` with injectable function vars (`lvpRelabel`, etc.) for testing.  
  - `Unmount` uses `unix.MNT_DETACH`.
- **Dependencies:** common cgroups package, rootless helpers, SELinux libs, runtime-spec resources.
- **Integration role:** Core for resource-control integration and SELinux volume setup on Linux.
- **Risks:**  
  - Incorrect slice naming or rootless path handling can break cgroup setup.  
  - SELinux failures (except `ENOTSUP`) propagate and can block volume ops.
- **Study notes:** Key file for rootless + systemd cgroup troubleshooting.

## `sources/virtualization-containers/podman/libpod/util_linux_test.go`
- **Purpose:** Regression/unit coverage for Linux `LabelVolumePath`.
- **Important symbols/configuration:**  
  - Temporarily overrides `lvpRelabel/lvpInitLabels/lvpReleaseLabel` mocks.  
  - Verifies `ENOTSUP` relabel does not fail overall call.
- **Dependencies:** `testify/assert`, syscall errors.
- **Integration role:** Protects expected fallback behavior on systems without labeling support.
- **Risks:** Covers only one branch; does not assert non-`ENOTSUP` failure path.
- **Study notes:** Demonstrates test seam via function-variable injection.

## `sources/virtualization-containers/podman/libpod/util_test.go`
- **Purpose:** Tests for generic utility logic (`sortMounts`, CDI GPU conversion/vendor detection).
- **Important symbols/configuration:**  
  - `mockVendorLister` test double.  
  - Table-driven tests for nil/empty/known/unknown vendor cases and multi-GPU expansion.
- **Dependencies:** runtime-spec mount type, testify.
- **Integration role:** Guards deterministic helper behavior used by higher-level parsing and inspect paths.
- **Risks:** Vendor precedence behavior (`amd.com`, `nvidia.com` mixed case returning first known in internal order) is intentional but may surprise users.
- **Study notes:** Good place to confirm intended edge-case semantics quickly.

## `sources/virtualization-containers/podman/libpod/volume.go`
- **Purpose:** Main `Volume` domain model and public behaviors (introspection, mount lifecycle, import/export, state-aware accessors).
- **Important symbols/configuration:**  
  - `VolumeConfig` (immutable config), `VolumeState` (mutable mount/chown/copy-up state).  
  - Accessors clone maps (`Labels`, `Options`) to avoid mutation leakage.  
  - `UsesVolumeDriver` differentiates local vs plugin/image behavior.  
  - `Export`/`Import` perform mount, tar/untar, and deferred unmount.
- **Dependencies:** runtime state backend, lock manager, volume plugin layer, chrootarchive, directory size helpers.
- **Integration role:** User-visible volume operations depend on this object’s lock/state discipline.
- **Risks:**  
  - Concurrency correctness depends on consistent `lock` + `update()` usage.  
  - Deferred unmount errors are logged, not returned, in `Export`/`Import`.
- **Study notes:** Read with `volume_internal*.go` for full mount/unmount semantics.

## `sources/virtualization-containers/podman/libpod/volume_inspect.go`
- **Purpose:** Builds API inspect payload for volumes.
- **Important symbols/configuration:**  
  - `Inspect()` composes `define.InspectVolumeData`.  
  - For plugin volumes, queries plugin `GetVolume` and uses state mountpoint/status.  
  - Timeout resolution: explicit config timeout else runtime default for plugin volumes.
- **Dependencies:** docker volume plugin API helper, libpod define types.
- **Integration role:** Powers `podman volume inspect` data contract.
- **Risks:** Missing plugin for plugin-backed volume causes inspect failure (`ErrMissingPlugin`).
- **Study notes:** Confirms split between `config.MountPoint` and `state.MountPoint`.

## `sources/virtualization-containers/podman/libpod/volume_internal.go`
- **Purpose:** Internal constructors and state-management helpers for volumes.
- **Important symbols/configuration:**  
  - `newVolume` initializes defaults (`NeedsCopyUp`, `NeedsChown`, maps).  
  - `needsMount` logic filters option keys (`UID`, `GID`, `SIZE`, `NOQUOTA`, `copy/nocopy`, plus `"o"` coupling).  
  - `update/save/refresh/resetVolumeState` handle DB sync and reboot reset.
- **Dependencies:** runtime state and lock manager, define constants.
- **Integration role:** Encapsulates invariants used by external `Volume` methods.
- **Risks:** `needsMount` key-count heuristic is subtle and regression-prone if option taxonomy changes.
- **Study notes:** Critical for understanding why some volumes mount lazily while others don’t.

## `sources/virtualization-containers/podman/libpod/volume_internal_common.go`
- **Purpose:** Shared mount/unmount engine for volumes requiring host/plugin/image mounts.
- **Important symbols/configuration:**  
  - `pseudoCtrID` for plugin mount identity.  
  - `mount()` increments `MountCount`, performs plugin/image/system mount on transition 0->1.  
  - `unmount(force)` decrements count and performs real unmount at 0.
- **Dependencies:** plugin API, runtime `storageService`, `exec.Command("mount")`, OS-specific `detachUnmount`.
- **Integration role:** Central lifecycle path used by `Volume.Mount`, `Volume.Unmount`, `Import`, `Export`.
- **Risks:**  
  - External `mount` command invocation depends on host binary and option correctness.  
  - Counter corruption can cause leaked mounts or premature unmounts.
- **Study notes:** Mount-count semantics are key to preventing duplicate mount/unmount churn.

## `sources/virtualization-containers/podman/libpod/volume_internal_freebsd.go`
- **Purpose:** FreeBSD detach unmount implementation.
- **Important symbols/configuration:** `detachUnmount` uses `unix.MNT_FORCE`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** OS backend for common volume unmount flow.
- **Risks:** Force unmount semantics can differ from Linux detach behavior.
- **Study notes:** Pair with `volume_internal_linux.go` for platform divergence.

## `sources/virtualization-containers/podman/libpod/volume_internal_linux.go`
- **Purpose:** Linux detach unmount implementation.
- **Important symbols/configuration:** `detachUnmount` uses `unix.MNT_DETACH`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Linux backend for volume unmount path.
- **Risks:** Lazy detach can defer cleanup visibility; callers rely on mount count/state, not immediate full teardown.
- **Study notes:** Simple file but behavior materially affects unmount timing.

## `sources/virtualization-containers/podman/libpod/volume_test.go`
- **Purpose:** Regression tests for volume mountpoint selection and driver classification (issue `#27858`).
- **Important symbols/configuration:**  
  - Verifies `mountPoint()` uses `config.MountPoint` for local/empty driver and `state.MountPoint` for plugin driver.  
  - Confirms `UsesVolumeDriver()` false for local driver.
- **Dependencies:** `testify/assert`, config engine plugin map, define volume driver constants.
- **Integration role:** Protects API-visible mountpoint correctness for plugin volumes.
- **Risks:** Narrow scope; does not cover dynamic mount/unmount count transitions.
- **Study notes:** Fast reference for expected plugin-vs-local mountpoint source of truth.

