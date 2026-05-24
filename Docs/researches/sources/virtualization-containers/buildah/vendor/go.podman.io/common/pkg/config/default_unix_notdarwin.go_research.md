# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/default_unix_notdarwin.go

Source group: `group-027913-24ad685a5978`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/config.go`
- **Purpose:** Core config model and validation/lookup helpers for containers, engine, network, machine, secrets, farms, and podmansh.
- **Important symbols/config:** `Config`, `ContainersConfig`, `EngineConfig`, `NetworkConfig`, `MachineConfig`, `Destination`, `PodmanshConfig`; validators (`Validate*`), binary discovery (`FindConmon`, `FindHelperBinary`, `FindInitBinary`), env propagation (`GetDefaultEnvEx`, `setupEnv`), device parsing (`Device`, `IsValidDeviceMode`), cgroup fallback (`CheckCgroupsAndAdjustConfig`).
- **Dependencies:** `go-units`, SELinux libs, `logrus`, Podman network `types`, storage helpers (`configfile`, `fileutils`, `homedir`, `unshare`), stdlib `exec/path/filepath`.
- **Integration role:** Main runtime config contract consumed by Podman/Buildah logic; bridges TOML-defined settings to executable/runtime behavior.
- **Risks:** Large surface with many deprecated fields kept for compatibility; helper binary lookup depends on path ordering and env overrides; rootless/systemd detection can silently switch cgroup manager; `NetworkConfig.Validate` condition on subnet pools is subtle and easy to misread.
- **Study notes:** Focus on precedence paths: defaults -> parsed config -> env/runtime adjustments; note compatibility shims (`InitPath` dual fields, `PodmanshTimeout` fallback, `SetOptions`).

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/config_bsd.go`
- **Purpose:** BSD-specific default helper binary search paths.
- **Important symbols/config:** `defaultHelperBinariesDir`.
- **Dependencies:** Build tag `freebsd || netbsd || openbsd`.
- **Integration role:** Feeds `defaultEngineConfig()` helper binary lookup defaults.
- **Risks:** Duplicate entries in list can cause redundant search work.
- **Study notes:** Compare with Darwin/Windows lists for packaging differences.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/config_darwin.go`
- **Purpose:** macOS helper binary search defaults.
- **Important symbols/config:** `defaultHelperBinariesDir` includes `$BINDIR` relative path and Homebrew locations.
- **Dependencies:** None beyond package scope.
- **Integration role:** Enables macOS installations (bundle/Homebrew/manual) to resolve helper binaries.
- **Risks:** Hardcoded install paths may miss nonstandard package layouts.
- **Study notes:** `$BINDIR` token is resolved in `FindHelperBinary`.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/config_linux.go`
- **Purpose:** Linux-specific SELinux gating and capability merge behavior.
- **Important symbols/config:** `selinuxEnabled()`, Linux `defaultHelperBinariesDir`, `Config.Capabilities(...)`.
- **Dependencies:** `opencontainers/selinux`, `go.podman.io/common/pkg/capabilities`.
- **Integration role:** Determines whether labeling defaults on; computes effective capability set with user/root logic.
- **Risks:** Non-root user clears defaults before merge, so callers must rely on explicit add/drop semantics.
- **Study notes:** Capability behavior differs from non-Linux stub (`config_unsupported.go`).

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/config_local.go`
- **Purpose:** Validation implementation for non-remote builds.
- **Important symbols/config:** `validatePaths`, `validateRuntimeNames`, `validateDevices`, `validateUlimits`, `validateTZ`, `validateUmask`, `validateLogPath`, `isRemote=false`.
- **Dependencies:** `go-units`, `fileutils`, CDI parser (`tags.cncf.io/container-device-interface/pkg/parser`), stdlib path/strconv/env.
- **Integration role:** Enforces safety and correctness for local engine/container config before runtime use.
- **Risks:** Strict absolute-path requirements can break legacy relative configs; timezone validity depends on host TZ database presence.
- **Study notes:** Device validation supports either CDI qualified names or `/dev/...` mappings.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/config_remote.go`
- **Purpose:** Remote-build variant that disables most local validations.
- **Important symbols/config:** No-op validators; `isRemote=true`.
- **Dependencies:** Build tag `remote`.
- **Integration role:** Avoids validating host-local paths/devices when client is remote from execution host.
- **Risks:** Invalid values may pass client-side and fail later on remote service side.
- **Study notes:** Critical behavioral split versus `config_local.go`.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/config_unix.go`
- **Purpose:** Unix symlink resolution helper.
- **Important symbols/config:** `safeEvalSymlinks` -> `filepath.EvalSymlinks`.
- **Dependencies:** Build tag `!windows`.
- **Integration role:** Used by `$BINDIR` discovery (`findBindir`) to canonicalize executable path.
- **Risks:** Follows symlinks fully; behavior differs from Windows special handling.
- **Study notes:** Keep in mind with relocatable installs.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/config_unsupported.go`
- **Purpose:** Non-Linux fallback for SELinux/capabilities APIs.
- **Important symbols/config:** `selinuxEnabled=false`; `Capabilities` returns `(nil, nil)`.
- **Dependencies:** Build tag `!linux`.
- **Integration role:** Allows cross-platform compilation where Linux capability logic is unavailable.
- **Risks:** Returning nil capabilities silently may surprise callers expecting concrete lists.
- **Study notes:** Verify downstream code handles nil slice safely.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/config_windows.go`
- **Purpose:** Windows-specific helper directory defaults and symlink-safe path normalization.
- **Important symbols/config:** `_typeBind`, `defaultHelperBinariesDir={"$BINDIR"}`, Windows `safeEvalSymlinks`.
- **Dependencies:** `os`, `filepath`, `io/fs`.
- **Integration role:** Prevents `EvalSymlinks` mount-point regression by only resolving when path is symlink.
- **Risks:** Behavior tied to Go runtime specifics; only `$BINDIR` default may require explicit config in unusual installs.
- **Study notes:** Comments document Go 1.23 behavior change for mount points.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/connections.go`
- **Purpose:** Read/write/merge logic for remote connection and farm definitions (`podman-connections.json`).
- **Important symbols/config:** `ConnectionConfig`, `ConnectionsFile`, `Connection`, `Farm`; `EditConnectionConfig`, `GetConnection`, `GetAllConnections`, `GetFarmConnections`, `GetAllFarms`.
- **Dependencies:** JSON encoder/decoder, `configfile.UserConfigPath`, atomic writer (`ioutils`), lockfile for concurrency.
- **Integration role:** Overlay model: writable user JSON overrides static `containers.conf` destinations/farms.
- **Risks:** Name collisions prefer rw file entries; missing defaults yield explicit errors; farm resolution requires referenced connection names to exist in the same source set.
- **Study notes:** Locking + atomic write is solid for concurrent CLI/service edits.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/containers.conf`
- **Purpose:** Canonical Linux-oriented sample/reference `containers.conf` with documented options and defaults.
- **Important symbols/config:** `[containers]`, `[engine]`, `[network]`, `[machine]`, `[farms]`, `[podmansh]`, runtime maps and flags.
- **Dependencies:** Consumed by `configfile.ParseTOML` into `Config` structs.
- **Integration role:** Documentation + baseline config template for users/packagers.
- **Risks:** Commented sample can drift from code defaults; users may copy stale values across versions.
- **Study notes:** Useful for mapping TOML keys to struct tags and behavior.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/containers.conf-freebsd`
- **Purpose:** FreeBSD-focused sample config with platform-specific paths/defaults.
- **Important symbols/config:** FreeBSD config locations (`/usr/local/...`), runtime/helper path differences, init path.
- **Dependencies:** Same parser flow as main sample.
- **Integration role:** Platform-tailored operator guidance.
- **Risks:** Contains at least one suspicious typo-like entry (`lock_type**` in comment), and some section naming differs from Linux doc style.
- **Study notes:** Compare against code defaults in `default_bsd.go` and runtime maps for consistency.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/db_backend.go`
- **Purpose:** Enum and parsing/validation for DB backend selection.
- **Important symbols/config:** `DBBackend` constants (`BoltDB`, `SQLite`, `Default`, `Unsupported`), `ParseDBBackend`, `Validate`, `String`.
- **Dependencies:** `fmt`.
- **Integration role:** Validates `[engine].database_backend` and maintains backward-compatible default semantics.
- **Risks:** `Default` represented as empty string can be ambiguous to external tooling.
- **Study notes:** Detection of existing BoltDB is intentionally delegated outside this package.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/default.go`
- **Purpose:** Core built-in defaults and host-aware baseline initialization.
- **Important symbols/config:** many defaults/constants (`DefaultCapabilities`, `DefaultSubnetPools`, paths, log/pull/pids), `defaultConfig`, `defaultEngineConfig`, security/env accessor methods, rootless temp-dir logic.
- **Dependencies:** SELinux/AppArmor/system storage opts/unshare/homedir/network types.
- **Integration role:** First layer in config precedence chain before TOML overrides and runtime adjustment.
- **Risks:** Large platform-sensitive logic; rootless temp-dir setup can fail due to perms; runtime auto-detection may vary by host PATH/filesystem.
- **Study notes:** Key path: `defaultConfig()` -> parse TOML (`new.go`) -> `Validate()` -> `setupEnv()`.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/default_bsd.go`
- **Purpose:** BSD defaults for init path, lock type, tmp dir, machine volumes.
- **Important symbols/config:** `DefaultInitPath`, `getDefaultLockType="file"`, `getLibpodTmpDir`, `getDefaultMachineVolumes`.
- **Dependencies:** Build tag for BSDs.
- **Integration role:** Overrides common defaults with BSD-safe behavior.
- **Risks:** File lock fallback chosen due to kernel issues; performance/behavior differs from shm-lock platforms.
- **Study notes:** Comment explains concrete kernel error rationale for lock-type divergence.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/default_common.go`
- **Purpose:** Non-FreeBSD/NetBSD default init binary path.
- **Important symbols/config:** `DefaultInitPath="/usr/libexec/podman/catatonit"`.
- **Dependencies:** Build tag `!freebsd && !netbsd`.
- **Integration role:** Shared constant used by init binary discovery fallback.
- **Risks:** Path assumes distro layout; must align with packaging or helper dir search.
- **Study notes:** BSD variant differs.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/default_darwin.go`
- **Purpose:** macOS defaults for cgroups mode, lock type, tmp dir, machine mounts, compose providers.
- **Important symbols/config:** `getDefaultMachineVolumes` (Users/private/folders), `getDefaultComposeProviders`.
- **Dependencies:** None beyond std package scope.
- **Integration role:** Drives machine UX and compose command provider resolution on macOS.
- **Risks:** Hardcoded host paths and compose locations may miss custom setups.
- **Study notes:** Compose providers are ordered fallback candidates.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/default_linux.go`
- **Purpose:** Linux defaults for tmp dir, lock type, machine volumes.
- **Important symbols/config:** `getDefaultTmpDir` honors `TMPDIR`, else `/var/tmp`.
- **Dependencies:** `os`.
- **Integration role:** Injected into `defaultEngineConfig` and machine defaults.
- **Risks:** Environment-controlled tmp dir can redirect large image temp I/O unexpectedly.
- **Study notes:** Separate from `defaultTmpDir()` which handles libpod runtime temp.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/default_unix_notdarwin.go`
- **Purpose:** Default compose provider candidates for Linux/BSD (non-Darwin).
- **Important symbols/config:** `defaultUnixComposeProviders`, `getDefaultComposeProviders`.
- **Dependencies:** Build tag `linux || freebsd || netbsd || openbsd`.
- **Integration role:** Seeds `[engine].compose_providers` defaults.
- **Risks:** Search order may prioritize Docker plugin paths before standalone binaries.
- **Study notes:** Works with `ComposeProviders` “first found wins” behavior.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/default_unsupported.go`
- **Purpose:** Fallback tmp-dir default for non-Linux/non-Windows.
- **Important symbols/config:** `getDefaultTmpDir` uses `TMPDIR` else `/var/tmp`.
- **Dependencies:** `os`.
- **Integration role:** Keeps unsupported platforms compilable with basic temp-dir behavior.
- **Risks:** Minimal platform specialization.
- **Study notes:** Paired with other `default_*` files via build tags.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/default_windows.go`
- **Purpose:** Windows defaults for temp dir, machine volume mappings, compose providers.
- **Important symbols/config:** `getDefaultTmpDir` (`TEMP`/`LOCALAPPDATA\Temp`), `getDefaultMachineVolumes` mapping drive/root to guest `/mnt/<drive>`.
- **Dependencies:** `homedir`, `filepath`, `strings`, `fmt`, `os`.
- **Integration role:** Supports Hyper-V/WSL-like mount expectations and compose fallback on Windows.
- **Risks:** Drive-letter assumptions and path transformations can fail in atypical profile locations.
- **Study notes:** Compose providers rely on `LookPath` behavior.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/modules.go`
- **Purpose:** Exposes loaded module list; module directory discovery currently stubbed.
- **Important symbols/config:** `LoadedModules()`, `ModuleDirectories()` returning `nil, nil`.
- **Dependencies:** None.
- **Integration role:** `LoadedModules` is usable; directory API appears intentionally disabled (`FIXME`).
- **Risks:** Callers expecting module directory discovery will get empty success result, not explicit unsupported error.
- **Study notes:** Potential technical debt marker.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/new.go`
- **Purpose:** Config loading entry points, caching, and default-singleton lifecycle.
- **Important symbols/config:** `Options{Modules, SetDefault}`, `New`, `Default`, `Reload` (in `config.go`), `newLocked`, env names `CONTAINERS_CONF`/`_OVERRIDE`.
- **Dependencies:** `configfile.ParseTOML`, `unshare.GetRootlessUID`, mutex for cache.
- **Integration role:** Main API for creating validated config from defaults + layered TOML modules.
- **Risks:** Global mutable cache implies shared read-only contract; callers mutating returned config can cause cross-call side effects.
- **Study notes:** Pipeline is explicit: default creation -> parse TOML -> normalize caps -> validate -> setup env.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/nosystemd.go`
- **Purpose:** Build-time fallback when systemd/cgo unavailable.
- **Important symbols/config:** `DefaultLogDriver="k8s-file"`, `defaultCgroupManager=cgroupfs`, `defaultEventsLogger=file`, `useSystemd/useJournald=false`.
- **Dependencies:** Build tag `!systemd || !cgo`.
- **Integration role:** Determines runtime defaults for non-systemd builds.
- **Risks:** Behavior differs materially from systemd builds (logging backend, cgroup manager).
- **Study notes:** Must be considered when reproducing config behavior across distributions.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/pod_exit_policy.go`
- **Purpose:** Enum/parser for pod exit behavior.
- **Important symbols/config:** `PodExitPolicy` (`continue`, `stop`, `invalid`), `ParsePodExitPolicy`, `PodExitPolicies`.
- **Dependencies:** `fmt`.
- **Integration role:** Validates/normalizes `[engine].pod_exit_policy`.
- **Risks:** Unsupported values map to sentinel + error; callers must not ignore parse errors.
- **Study notes:** Empty string maps to `continue` default.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/pull_policy.go`
- **Purpose:** Pull policy type, validation, and parser with aliases.
- **Important symbols/config:** `PullPolicy` enum, `ParsePullPolicy`, `Validate`, `String`; aliases `ifmissing/ifnotpresent/ifnewer`.
- **Dependencies:** `strings`, `fmt`.
- **Integration role:** Used during engine config validation and CLI behavior alignment.
- **Risks:** Numeric enum order is historical; unsupported sentinel is `-1`, so external serialization should use strings.
- **Study notes:** Empty string intentionally means `missing`.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/config/systemd.go`
- **Purpose:** systemd+cgo variant of cgroup/logging defaults with journald detection.
- **Important symbols/config:** `defaultCgroupManager`, `defaultEventsLogger`, `defaultLogDriver`, `useSystemd`, `useJournald`, `DefaultLogDriver="journald"`.
- **Dependencies:** `go.podman.io/common/pkg/systemd`, filesystem checks under `/run/log/journal` and `/var/log/journal`.
- **Integration role:** Enables dynamic runtime defaults based on host init/logging environment.
- **Risks:** Journald detection is heuristic (directory probing), so edge environments may fall back to file logging.
- **Study notes:** `sync.Once` memoizes journald detection for process lifetime.

