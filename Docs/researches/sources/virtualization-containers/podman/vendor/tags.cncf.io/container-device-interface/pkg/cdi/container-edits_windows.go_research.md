# Research: sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/container-edits_windows.go

Source group: `group-036040-05085f0c24c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/annotations.go`
- **Purpose:** Build and parse Kubernetes-style CDI annotations used to request device injection.
- **Important symbols/config:** `AnnotationPrefix` (`cdi.k8s.io/`), `UpdateAnnotations`, `ParseAnnotations`, `AnnotationKey`, `AnnotationValue`.
- **Dependencies:** `pkg/parser` for qualified-name checks and name character validation.
- **Integration role:** Bridge between K8s device-plugin allocation metadata and CDI device resolution (`vendor/class=name` style qualified devices).
- **Risks:** `ParseAnnotations` iterates map order non-deterministically; any invalid device string fails the whole parse; key length/charset rules can reject plugin/device IDs unexpectedly.
- **Study notes:** Key format is strict DNS-label-like constraints (max 63 chars for suffix name portion) and intentionally prevents key reuse.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/cache.go`
- **Purpose:** Central in-memory cache for CDI specs/devices, plus refresh, conflict resolution, and optional fs watch auto-refresh.
- **Important symbols/config:** `Cache` fields (`specDirs`, `specs`, `devices`, `errors`, `dirErrors`, `autoRefresh`), options `WithAutoRefresh`, lifecycle (`NewCache`, `Configure`, `Refresh`), injection (`InjectDevices`), spec file ops (`WriteSpec`, `RemoveSpec`), watcher helper `watch`.
- **Dependencies:** `fsnotify`, OCI runtime-spec, local `Spec`/`Device`/`ContainerEdits`, `scanSpecDirs`.
- **Integration role:** Runtime entrypoint for CDI consumption: resolve qualified device names to collected edits and apply to OCI spec.
- **Risks:** Conflict removal can make a device unavailable if equal-priority duplicates exist; refresh errors are often recorded but not immediately surfaced unless queried; watcher behavior differs on macOS (`Create` events included).
- **Study notes:** Directory order defines precedence; higher priority (later dir) wins unless equal-priority conflict, which becomes an error and drops that device.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/container-edits.go`
- **Purpose:** Validate, merge, and apply CDI `ContainerEdits` into OCI specs.
- **Important symbols/config:** Hook constants (`prestart`, `createRuntime`, etc.), `ContainerEdits.Apply`, `Validate`, `Append`, wrappers (`DeviceNode`, `Hook`, `Mount`, `IntelRdt`, `LinuxNetDevice`), `ValidateEnv`, `ValidateNetDevices`, mount sort (`orderedMounts`).
- **Dependencies:** OCI runtime-spec, OCI runtime-tools generator, CDI spec types.
- **Integration role:** Core mutation engine used by `Spec` and `Device` injection paths.
- **Risks:** Unknown hook names hard-fail; duplicate net-device host/name rejected; `isEmpty()` semantics matter (valid for spec-level globals, invalid for device-level).
- **Study notes:** Some fields bypass runtime-tools gaps via direct struct writes (`Linux.NetDevices`, some hook arrays, `IntelRdt` copy-over).

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/container-edits_unix.go`
- **Purpose:** Unix-only enrichment of device nodes by reading host device metadata.
- **Important symbols/config:** `deviceInfoFromPath`, `DeviceNode.fillMissingInfo`, device type constants (`b`,`c`,`p`).
- **Dependencies:** `golang.org/x/sys/unix` (`Lstat`, `Major`, `Minor`), host filesystem.
- **Integration role:** Called during edits apply to ensure OCI LinuxDevice entries are complete/correct.
- **Risks:** Host path stat failures are fatal unless node already minimally specified; type mismatches between CDI and host fail injection.
- **Study notes:** For minimally specified entries, mode may still be filled to help rootless flows where device handling degrades to bind-mount-like behavior.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/container-edits_windows.go`
- **Purpose:** Windows build stub for `DeviceNode.fillMissingInfo`.
- **Important symbols/config:** `fillMissingInfo()` returns `"unimplemented"`.
- **Dependencies:** none beyond stdlib `fmt`.
- **Integration role:** Keeps cross-platform build compiling while signaling missing Windows implementation.
- **Risks:** Device-node based edits on Windows will fail at runtime.
- **Study notes:** Indicates CDI device-node injection path is Unix-centric in this vendored snapshot.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/default-cache.go`
- **Purpose:** Package-level singleton cache convenience API.
- **Important symbols/config:** `defaultCache`, `getDefaultOnce`, `GetDefaultCache`, package-level `Configure`, `Refresh`, `InjectDevices`, `GetErrors`.
- **Dependencies:** `sync.Once`, `Cache`.
- **Integration role:** Simplifies consumers that do not need multiple cache instances.
- **Risks:** First creation locks initial options; later `Configure` only applies if cache already existed and options non-empty.
- **Study notes:** `getOrCreateDefaultCache` returns a `created` flag to avoid redundant reconfiguration on first call.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/device.go`
- **Purpose:** CDI device wrapper tying raw spec device entries to parent `Spec` and validation/apply helpers.
- **Important symbols/config:** `Device`, `newDevice`, `GetQualifiedName`, `ApplyEdits`, `validate`.
- **Dependencies:** parser validation, internal annotation validation, `ContainerEdits`.
- **Integration role:** Unit of runtime resolution in cache (`qualified name -> *Device`) and per-device edit application.
- **Risks:** Device with empty edits is invalid; annotation validation can reject entries even if structural fields look fine.
- **Study notes:** Qualified name is derived from spec vendor/class + device name, not stored independently.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/doc.go`
- **Purpose:** High-level package documentation for CDI usage model and API behavior.
- **Important symbols/config:** Describes default dirs (`/etc/cdi`, `/var/run/cdi`), auto-refresh, precedence, spec generation/removal helpers, validator behavior.
- **Dependencies:** Conceptual references to cache/spec APIs and schema validation setup.
- **Integration role:** Canonical usage guidance for runtime clients and implementers.
- **Risks:** Examples are illustrative; implementation details can drift from docs in vendored copies.
- **Study notes:** Good orientation for lifecycle: discover specs -> refresh/cache -> inject -> optional transient spec management.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/oci.go`
- **Purpose:** Conversion helpers from CDI wrapper structs to OCI runtime-spec structs.
- **Important symbols/config:** `toOCI()` methods for `Hook`, `Mount`, `DeviceNode`, `IntelRdt`, `LinuxNetDevice`.
- **Dependencies:** OCI runtime-spec types.
- **Integration role:** Serialization boundary used by `ContainerEdits.Apply`.
- **Risks:** Field mapping is direct/minimal; any semantic validation must happen before conversion.
- **Study notes:** `LinuxNetDevice.toOCI` maps only `Name`; host interface name remains key in map population logic elsewhere.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/spec-dirs.go`
- **Purpose:** Spec directory defaults, option wiring, and recursive scan logic for spec discovery.
- **Important symbols/config:** `DefaultStaticDir`, `DefaultDynamicDir`, `DefaultSpecDirs`, `WithSpecDirs`, `ErrStopScan`, `scanSpecDirs`.
- **Dependencies:** filesystem walk (`filepath.Walk`), `ReadSpec`.
- **Integration role:** Feeds cache refresh with discovered spec files and priority index.
- **Risks:** Non-existent dirs are silently skipped during walk; only `.json`/`.yaml` files are considered.
- **Study notes:** Priority equals index in configured dirs; scan callback can short-circuit with `ErrStopScan`.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/spec.go`
- **Purpose:** Spec parsing, validation, representation, write path, naming helpers, and pluggable external validator hook.
- **Important symbols/config:** `Spec` struct (`vendor`, `class`, `path`, `priority`, `devices`), `ReadSpec`, `newSpec`, `write`, `ParseSpec`, `SetSpecValidator`, name generators.
- **Dependencies:** YAML/JSON marshal/unmarshal, parser/validation modules, CDI spec-go types, OCI spec for global edits application.
- **Integration role:** Authoritative model loaded by cache; builds validated `Device` map and global edits.
- **Risks:** Strict YAML unmarshal rejects unknown/malformed fields; write path uses temp file + rename semantics that depend on platform helper.
- **Study notes:** Validation is layered: optional external validator -> version/vendor/class/annotations -> global edits -> per-device validation + duplicate-name checks.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/spec_linux.go`
- **Purpose:** Linux-specific atomic rename helper with optional no-overwrite behavior.
- **Important symbols/config:** `renameIn` using `unix.Renameat2` and `RENAME_NOREPLACE`.
- **Dependencies:** `golang.org/x/sys/unix`, directory fd operations.
- **Integration role:** Used by `Spec.write` for robust file replacement behavior.
- **Risks:** Requires kernel/syscall support for `Renameat2`; failures surface as spec write errors.
- **Study notes:** Operates relative to open directory fd, which helps avoid some path-race classes.

## `sources/virtualization-containers/podman/vendor/tags.cncf.io/container-device-interface/pkg/cdi/spec_other.go`
- **Purpose:** Non-Linux fallback for `renameIn`.
- **Important symbols/config:** `renameIn` via `os.Stat` + `os.Rename`; enforces no-overwrite by precheck.
- **Dependencies:** stdlib `os`, `filepath`.
- **Integration role:** Maintains equivalent API for `Spec.write` on non-Linux builds.
- **Risks:** Precheck + rename is not fully atomic across concurrent writers; behavior differs from Linux `RENAME_NOREPLACE`.
- **Study notes:** Simpler portability path, but weaker race guarantees than Linux implementation.

