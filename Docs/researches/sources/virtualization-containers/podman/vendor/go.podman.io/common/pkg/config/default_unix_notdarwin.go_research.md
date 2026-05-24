# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/default_unix_notdarwin.go

Source group: `group-035619-6d8ea62a875a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/config.go`
- **Purpose:** Core schema and runtime behavior for Podman/common config: defines top-level `Config`, nested sections (`Containers`, `Engine`, `Network`, `Machine`, `Secrets`, `Farms`, `Podmansh`), validation entry points, env/binary lookup helpers, and compatibility shims.
- **Important symbols/config:**
  - Structs: `Config`, `ContainersConfig`, `EngineConfig`, `NetworkConfig`, `MachineConfig`, `Destination`, `SetOptions`, `PodmanshConfig`.
  - Validation methods: `(*Config).Validate`, `(*EngineConfig).Validate`, `(*ContainersConfig).Validate`, `(*NetworkConfig).Validate`.
  - Runtime helpers: `FindConmon`, `FindConmonRs`, `FindHelperBinary`, `FindInitBinary`, `ImageCopyTmpDir`, `CheckCgroupsAndAdjustConfig`, `GetDefaultEnvEx`.
  - Parsers/utilities: `Device`, `IsValidDeviceMode`, `ValidateImageVolumeMode`, `eventsLogMaxSize` marshal/unmarshal.
- **Dependencies:** `go-units` for size parsing, SELinux package for label toggle, storage libs (`configfile`, `fileutils`, `homedir`, `unshare`), `logrus`, libnetwork `types`, stdlib `os/exec/path/filepath/strings`.
- **Integration role:** Central contract used by `New()/Default()` loading path and by callers (Podman/Buildah) for defaults + post-parse validation + environment setup + runtime binary discovery.
- **Risks / study notes:**
  - Build-tag split behavior is significant: many validators no-op in remote builds.
  - `CheckCgroupsAndAdjustConfig` mutates runtime state and env (`DBUS_SESSION_BUS_ADDRESS`).
  - `FindHelperBinary` supports `$BINDIR` indirection + cache; packaging path mistakes can break runtime tools.
  - Validation gaps are intentional in some fields; policy correctness relies on downstream use.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/config_bsd.go`
- **Purpose:** BSD-specific default helper binary search paths.
- **Important symbols/config:** `defaultHelperBinariesDir` includes `/usr/local/...` podman directories.
- **Dependencies:** None beyond package scope.
- **Integration role:** Consumed by `defaultEngineConfig()` to seed `Engine.HelperBinariesDir`.
- **Risks / study notes:** Duplicate entries appear in list; benign but worth checking for packaging cleanup.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/config_darwin.go`
- **Purpose:** macOS helper binary search defaults.
- **Important symbols/config:** `defaultHelperBinariesDir` includes `$BINDIR/../libexec/podman`, Homebrew paths, and generic Unix paths.
- **Dependencies:** None.
- **Integration role:** Enables relocatable/macOS package-friendly helper discovery.
- **Risks / study notes:** `$BINDIR` expansion behavior depends on `safeEvalSymlinks` and executable path correctness.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/config_linux.go`
- **Purpose:** Linux-specific capability resolution and helper path defaults.
- **Important symbols/config:** `(*Config).Capabilities(user, add, drop)`; root/non-root default capability behavior.
- **Dependencies:** `go.podman.io/common/pkg/capabilities`.
- **Integration role:** Merges configured defaults with CLI add/drop lists at runtime.
- **Risks / study notes:** Non-root user string handling is simple (`""/"root"/"0"` treated as root); caller must normalize user input consistently.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/config_local.go`
- **Purpose:** Non-remote validation logic.
- **Important symbols/config:**
  - Engine validators: absolute paths (`StaticDir`, `TmpDir`, `VolumePath`), runtime flag key consistency.
  - Container validators: devices (including CDI qualified names), `interface_name`, ulimits, timezone file existence, umask parse, `log_path` checks.
  - `isRemote() == false`.
- **Dependencies:** `go-units`, storage `fileutils`, CDI parser.
- **Integration role:** Called through top-level `Validate()` in local builds.
- **Risks / study notes:** Timezone validation depends on host filesystem (`TZDIR`, zoneinfo paths); behavior differs across distros/containers.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/config_remote.go`
- **Purpose:** Remote-build stubs that bypass local host validation.
- **Important symbols/config:** validator methods all return `nil`; `isRemote() == true`.
- **Dependencies:** None.
- **Integration role:** Keeps remote client config parsing permissive when host-local checks are not meaningful.
- **Risks / study notes:** Misconfigurations can survive parse-time and fail later server-side.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/config_unix.go`
- **Purpose:** Non-Windows symlink resolution helper.
- **Important symbols/config:** `safeEvalSymlinks` delegates to `filepath.EvalSymlinks`.
- **Dependencies:** stdlib `filepath`.
- **Integration role:** Used by `$BINDIR` discovery in `findBindir()`.
- **Risks / study notes:** Symlink resolution failures disable `$BINDIR` helper expansion (with warning).

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/config_unsupported.go`
- **Purpose:** Non-Linux placeholder for capabilities merging.
- **Important symbols/config:** `Capabilities(...)` returns `(nil, nil)`.
- **Dependencies:** None.
- **Integration role:** Satisfies API surface on unsupported OSes.
- **Risks / study notes:** Callers must tolerate nil capability list semantics outside Linux.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/config_windows.go`
- **Purpose:** Windows-specific helper defaults and safer symlink evaluation.
- **Important symbols/config:**
  - `defaultHelperBinariesDir = ["$BINDIR"]`.
  - `safeEvalSymlinks` avoids `EvalSymlinks` unless path is symlink; uses `filepath.Clean` otherwise.
  - `_typeBind` constant.
- **Dependencies:** `io/fs`, stdlib path/os.
- **Integration role:** Prevents known Go behavior issues on Windows mount points while supporting helper lookup.
- **Risks / study notes:** Windows path semantics and PATHEXT behavior influence `exec.LookPath` outcomes.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/connections.go`
- **Purpose:** Persistent management of Podman connections/farms (`podman-connections.json`) with lock-safe edits.
- **Important symbols/config:**
  - Types: `ConnectionsFile`, `ConnectionConfig`, `Connection`, `Farm`.
  - IO functions: `connectionsConfigFile`, `readConnectionConf`, `writeConnectionConf`, `EditConnectionConfig`.
  - Query APIs: `GetConnection`, `GetAllConnections`, `GetFarmConnections`, `GetDefaultFarmConnections`, `GetAllFarms`.
- **Dependencies:** storage `configfile`, `ioutils` atomic writer, `lockfile`.
- **Integration role:** Merges mutable user config file with static `containers.conf` destinations/farms; file entries override static names.
- **Risks / study notes:**
  - Precedence rules are easy to misread (rw file overrides built-in maps).
  - Missing defaults return explicit errors.
  - Locking is local-file based; external manual edits can still race if they skip lock discipline.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/containers.conf`
- **Purpose:** Canonical Linux-oriented sample/default `containers.conf` documenting all tunables and defaults.
- **Important symbols/config:** Rich docs for `[containers]`, `[network]`, `[engine]`, `[machine]`, `[farms]`, `[podmansh]`, including runtime paths, pull policy, security, networking, compose providers, and remote destinations.
- **Dependencies:** Interpreted by `configfile.ParseTOML` into `Config`.
- **Integration role:** User/system override layer above compiled defaults; read in standard precedence order.
- **Risks / study notes:** File is mostly comments; real defaults are in Go code. Some comments include caveats and deprecations that must stay aligned with code behavior.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/containers.conf-freebsd`
- **Purpose:** FreeBSD-tailored sample/default config with path and feature differences.
- **Important symbols/config:** FreeBSD-specific config search paths, helper paths, runtime lists, and docs tuned to BSD environment.
- **Dependencies:** Same TOML parser pipeline.
- **Integration role:** Platform-specific baseline for BSD packaging/user guidance.
- **Risks / study notes:** Diverges from Linux sample; drift between docs and compiled defaults is a maintenance risk.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/db_backend.go`
- **Purpose:** Typed database backend enum and parser/validator.
- **Important symbols/config:** `DBBackend` constants (`BoltDB`, `SQLite`, `Default`), `ParseDBBackend`, `String`, `Validate`.
- **Dependencies:** stdlib `fmt`.
- **Integration role:** Used by engine config validation and CLI/config parsing interoperability.
- **Risks / study notes:** `Default` maps to empty string and defers actual migration/detection logic to Podman core.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/default.go`
- **Purpose:** Constructs built-in defaults independent of host config files; supplies many shared constants and getter helpers.
- **Important symbols/config:**
  - Defaults: capability set, subnet pools, hooks/CDI dirs, pull policy, SHM/log limits, runtime tables, compose providers, machine defaults.
  - Constructors: `defaultConfig`, `defaultEngineConfig`, `defaultMachineConfig`, `defaultSecretConfig`, `defaultFarmConfig`, `defaultPodmanshConfig`.
  - Utility/getters: `DefaultMaskedPaths` (once), `MachineVolumes`, `PidsLimit`, `SecurityOptions`, etc.
- **Dependencies:** SELinux/AppArmor, storage defaults (`types.DefaultStoreOptions`), homedir/unshare, net parsing, logrus.
- **Integration role:** Base layer for `newLocked`; config files only override this baseline.
- **Risks / study notes:**
  - Runtime autodetection (`findRuntime`) and storage-derived paths make defaults environment-sensitive.
  - Rootless-specific tmpdir and pids behavior can surprise users.
  - Large table-like defaults (runtimes/paths) are high-drift surfaces with packaging.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/default_bsd.go`
- **Purpose:** BSD-specific runtime defaults.
- **Important symbols/config:** `DefaultInitPath` in `/usr/local/...`, lock type forced to `"file"`, machine volumes `"$HOME:$HOME"`.
- **Dependencies:** None.
- **Integration role:** Overrides shared defaults via build tags.
- **Risks / study notes:** Explicit comment documents kernel/runtime issues with shm locks; portability rationale is embedded here.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/default_common.go`
- **Purpose:** Shared non-FreeBSD/NetBSD `DefaultInitPath`.
- **Important symbols/config:** `DefaultInitPath = "/usr/libexec/podman/catatonit"`.
- **Dependencies:** None.
- **Integration role:** Fallback path used by `FindInitBinary`.
- **Risks / study notes:** Packaging mismatch can force fallback helper lookup path resolution.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/default_darwin.go`
- **Purpose:** macOS defaults for cgroups/lock/tmp/machine volumes/compose providers.
- **Important symbols/config:** `getDefaultMachineVolumes` mounts `/Users`, `/private`, `/var/folders`; compose provider preference list.
- **Dependencies:** None.
- **Integration role:** Selected by build tags in default construction.
- **Risks / study notes:** Compose provider ordering affects which external tool is executed first.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/default_linux.go`
- **Purpose:** Linux defaults for tmpdir, lock type, machine volumes.
- **Important symbols/config:** `getDefaultTmpDir` honors `TMPDIR`, else `/var/tmp`; lock type `"shm"`.
- **Dependencies:** `os`.
- **Integration role:** Used by `defaultEngineConfig()` and machine config defaults.
- **Risks / study notes:** `TMPDIR` can silently redirect image copy temp behavior unless explicitly overridden.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/default_unix_notdarwin.go`
- **Purpose:** Compose provider defaults for Linux/BSD (excluding Darwin).
- **Important symbols/config:** `defaultUnixComposeProviders` includes Docker CLI plugin locations plus `docker-compose`/`podman-compose`.
- **Dependencies:** None.
- **Integration role:** Seeds `Engine.ComposeProviders`.
- **Risks / study notes:** Provider order is execution policy; first found binary wins.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/default_unsupported.go`
- **Purpose:** Tmpdir default fallback for non-Linux/non-Windows.
- **Important symbols/config:** `getDefaultTmpDir` uses `TMPDIR` then `/var/tmp`.
- **Dependencies:** `os`.
- **Integration role:** Keeps build portability for less common targets.
- **Risks / study notes:** Minimal fallback only; other platform nuances may be unaddressed.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/default_windows.go`
- **Purpose:** Windows defaults for temp path, machine volumes, compose providers.
- **Important symbols/config:**
  - Temp path from `TEMP` or `%LOCALAPPDATA%\Temp`.
  - Hyper-V/WSL-like `getDefaultMachineVolumes` mapping host profile and drive root to `/mnt/<drive>`.
  - Compose providers: `docker-compose`, `podman-compose`.
- **Dependencies:** `homedir`, `filepath`, `strings`, `os`, `fmt`.
- **Integration role:** Windows specialization for engine/machine defaults.
- **Risks / study notes:** Drive-letter/path transformations are fragile if home path is unusual.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/modules.go`
- **Purpose:** Exposes loaded module paths and module search directories.
- **Important symbols/config:** `LoadedModules()`, `ModuleDirectories()`.
- **Dependencies:** storage `configfile`.
- **Integration role:** Supports module-aware UX (e.g., shell completion and introspection).
- **Risks / study notes:** `ModuleDirectories()` relies on configfile search-path internals and rootless UID context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/new.go`
- **Purpose:** Config loader entry points and cache management.
- **Important symbols/config:** `Options`, `New`, `Default`, `newLocked`, cache globals (`cachedConfig*`), env constants (`CONTAINERS_CONF`, `_OVERRIDE` name).
- **Dependencies:** storage `configfile`, `unshare`, `sync`.
- **Integration role:** Orchestrates full flow: built-in defaults -> TOML parse -> module tracking -> capability normalization -> validation -> engine env setup.
- **Risks / study notes:**
  - `Default()` returns shared mutable pointer; callers are expected read-only.
  - Cache lock only guards default-setting path; intentional but important for thread-safety assumptions.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/nosystemd.go`
- **Purpose:** Non-systemd or non-cgo defaults.
- **Important symbols/config:** `DefaultLogDriver="k8s-file"`, cgroup manager defaults to `cgroupfs`, events logger `file`, `useSystemd/useJournald` false.
- **Dependencies:** None.
- **Integration role:** Build-tag alternative to `systemd.go`.
- **Risks / study notes:** Behavior differences are compile-time, not runtime toggles.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/pod_exit_policy.go`
- **Purpose:** Pod exit policy type and parser.
- **Important symbols/config:** `PodExitPolicy` (`continue`, `stop`, `invalid`), `ParsePodExitPolicy`, `PodExitPolicies`.
- **Dependencies:** `fmt`.
- **Integration role:** Validates and normalizes policy from config/CLI into typed value.
- **Risks / study notes:** Empty string defaults to `continue`; callers must not treat empty as “unset” after parse.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/pull_policy.go`
- **Purpose:** Pull policy type, conversion, validation, parsing aliases.
- **Important symbols/config:** `PullPolicy` enum (`always`, `missing`, `newer`, `never`), `ParsePullPolicy`.
- **Dependencies:** `fmt`, `strings`.
- **Integration role:** Engine config validation path (`Engine.Validate`) and CLI policy handling.
- **Risks / study notes:** Alias handling (`ifnotpresent`, `ifnewer`) preserves compatibility; unsupported values return explicit errors.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/config/systemd.go`
- **Purpose:** systemd+cgo-specific runtime defaults and journald detection.
- **Important symbols/config:** `defaultCgroupManager`, `defaultEventsLogger`, `defaultLogDriver`, `useSystemd`, `useJournald` (with `sync.Once` caching).
- **Dependencies:** `go.podman.io/common/pkg/systemd`, stdlib `os/path/filepath`.
- **Integration role:** Compile-time alternative to `nosystemd.go`; auto-selects journald when usable.
- **Risks / study notes:** Journald detection uses filesystem probing under `/run/log/journal` and `/var/log/journal`; containerized/limited environments may alter outcomes.

