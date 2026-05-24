# Research: sources/virtualization-containers/containerd/vendor/tags.cncf.io/container-device-interface/pkg/cdi/container-edits_windows.go

Source group: `group-029434-1f4b5fb732ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `annotations.go`
- Purpose: Encodes/decodes CDI device requests into Kubernetes-style annotations (`cdi.k8s.io/...`).
- Important symbols/configuration: `AnnotationPrefix`; `UpdateAnnotations`; `ParseAnnotations`; `AnnotationKey` (63-char/name-character checks); `AnnotationValue` (comma-joined qualified device names).
- Dependencies: `tags.cncf.io/container-device-interface/pkg/parser` for qualified-name parsing/validation.
- Integration role: Bridge between device plugin allocation outputs and CDI device resolution inputs.
- Risks: Annotation map iteration order is nondeterministic; strict name-length/charset rules can reject plugin/device IDs; parse rejects any non-qualified device and fails whole parse.
- Study notes: Key format is `plugin_deviceID` with `/` in `deviceID` normalized to `_`; function keeps original map intact on error.

## `cache.go`
- Purpose: Core CDI spec/device cache with refresh, conflict resolution, directory watching, and OCI injection entrypoints.
- Important symbols/configuration: `Cache` fields (`specDirs`, `specs`, `devices`, `errors`, `dirErrors`, `autoRefresh`); options `WithAutoRefresh`; refresh path (`Refresh`, `refresh`, `refreshIfRequired`); write/remove API (`WriteSpec`, `RemoveSpec`); watcher helper `watch`.
- Dependencies: `fsnotify` for auto-refresh events; OCI runtime-spec types; internal `Spec`, `Device`, `ContainerEdits`, `scanSpecDirs`.
- Integration role: Main runtime-facing CDI state manager used before/at container creation; resolves devices and applies merged spec+device edits.
- Risks: `InjectDevices` errors if any unresolved device (all-or-error behavior); conflict handling drops conflicting device entirely on equal priority; watch goroutine/event filtering differs on Darwin (`Create` included); returned slices/maps may expose internal pointers (`GetVendorSpecs` returns direct slice).
- Study notes: Priority is directory order index; higher index wins. Refresh collects per-file errors and still keeps usable subset.

## `container-edits.go`
- Purpose: Validates, merges, and applies CDI `ContainerEdits` into OCI specs.
- Important symbols/configuration: Hook constants and `validHookNames`; `ContainerEdits.Apply/Validate/Append`; wrappers (`DeviceNode`, `Hook`, `Mount`, `IntelRdt`, `LinuxNetDevice`); `ValidateEnv`, `ValidateNetDevices`; mount ordering via `orderedMounts`.
- Dependencies: OCI runtime-spec + `runtime-tools/generate`; CDI spec types.
- Integration role: Execution layer translating CDI declarative edits into concrete OCI mutations used by `Spec` and `Device` injection paths.
- Risks: Duplicate env entries not deduplicated; `IntelRdt` and some hook paths bypass full `specgen` helpers via manual struct updates; `isEmpty` returns `false` on nil receiver (intentional but easy to misread).
- Study notes: Applies spec-level edits once per spec, then per-device edits; resource device cgroup rules default to `rwm` when permissions empty.

## `container-edits_unix.go`
- Purpose: Unix implementation for auto-filling device node metadata from host filesystem.
- Important symbols/configuration: `deviceInfoFromPath`; `fillMissingInfo`; constants `blockDevice`, `charDevice`, `fifoDevice`.
- Dependencies: `golang.org/x/sys/unix` (`Lstat`, major/minor extraction).
- Integration role: Ensures CDI device entries are sufficiently concrete for OCI device/cgroup injection, especially when spec omits major/minor/type.
- Risks: If host path missing and spec is not minimally specified, injection fails; fifo special-case skips major/minor updates; type mismatch between spec and host hard-fails.
- Study notes: Even minimally specified devices may get `FileMode` populated for rootless/bind-mount behavior.

## `container-edits_windows.go`
- Purpose: Windows stub for `DeviceNode.fillMissingInfo`.
- Important symbols/configuration: `fillMissingInfo` always returns `"unimplemented"`.
- Dependencies: None beyond `fmt`.
- Integration role: Build-tagged fallback preventing unsupported Unix device-node logic on Windows.
- Risks: Any path requiring host-derived device info on Windows fails immediately.
- Study notes: Signals functional gap rather than partial support.

## `default-cache.go`
- Purpose: Singleton/default-cache facade with package-level convenience APIs.
- Important symbols/configuration: `defaultCache`, `getDefaultOnce`; `GetDefaultCache`, `Configure`, `Refresh`, `InjectDevices`, `GetErrors`.
- Dependencies: `sync.Once`; `Cache` APIs.
- Integration role: Simplifies consumers that do not need explicit cache lifecycle management.
- Risks: First creation options are sticky due to `sync.Once`; later `Configure` only mutates existing cache.
- Study notes: `Configure` no-ops when called first time with options because creation already consumed them.

## `device.go`
- Purpose: CDI device model wrapper with validation and qualified naming.
- Important symbols/configuration: `Device` struct; `newDevice`; `GetQualifiedName`; `ApplyEdits`; `validate`.
- Dependencies: parser validation (`ValidateDeviceName`, `QualifiedName`), annotation validation, OCI types, `ContainerEdits`.
- Integration role: Per-device unit used inside `Spec` and `Cache` maps for lookup/injection.
- Risks: Device rejected if edits empty; annotation validation tied to qualified name context.
- Study notes: Keeps back-reference to parent `Spec` for priority/vendor/class context.

## `doc.go`
- Purpose: Package-level design and usage documentation for CDI API.
- Important symbols/configuration: Conceptual defaults (`/etc/cdi`, `/var/run/cdi`), cache refresh modes, precedence model, spec generation/removal helpers, schema validation behavior.
- Dependencies: Narrative references to cache/spec APIs and schema loader behavior.
- Integration role: Defines intended operational model for runtime implementers and generators.
- Risks: Contains examples and behavior descriptions that may drift from code over time.
- Study notes: Clarifies non-fatal refresh error philosophy and multi-directory conflict precedence.

## `oci.go`
- Purpose: Thin converters from CDI wrapper types to OCI runtime-spec structs.
- Important symbols/configuration: `toOCI()` methods for `Hook`, `Mount`, `DeviceNode`, `IntelRdt`, `LinuxNetDevice`.
- Dependencies: `github.com/opencontainers/runtime-spec/specs-go`.
- Integration role: Serialization boundary used by edit-application code.
- Risks: Pure field mapping; correctness depends on prior validation/fill steps.
- Study notes: `LinuxNetDevice.toOCI` maps only `Name`; host interface mapping is handled elsewhere (`specgenAddLinuxNetDevice`).

## `spec-dirs.go`
- Purpose: Spec directory defaults/configuration and directory scanning.
- Important symbols/configuration: `DefaultStaticDir`, `DefaultDynamicDir`, `DefaultSpecDirs`, `WithSpecDirs`, `ErrStopScan`, `scanSpecDirs`.
- Dependencies: filesystem walk APIs; `ReadSpec`.
- Integration role: Source discovery front-end feeding cache refresh.
- Risks: `filepath.Walk` skips subdirs entirely; only `.json`/`.yaml` considered; non-existent directories are silently tolerated.
- Study notes: Directory index is priority; later directory means higher precedence in conflict handling.

## `spec.go`
- Purpose: CDI spec load/parse/validate/write model and naming helpers.
- Important symbols/configuration: `Spec` struct fields (`vendor`, `class`, `path`, `priority`, `devices`); `ReadSpec`, `newSpec`, `write`, `validate`; parser-based name generation (`GenerateSpecName`, transient variants); external validator hooks (`SetSpecValidator`).
- Dependencies: strict YAML parsing (`sigs.k8s.io/yaml`), ordered YAML marshal, JSON marshal, CDI version checks, parser/validation packages.
- Integration role: Canonical in-memory representation backing cache/device resolution and spec file generation workflows.
- Risks: Strict unmarshal rejects unknown fields; spec invalid if zero devices; external validator is global mutable state guarded by RW lock.
- Study notes: Write path is temp-file + atomic rename helper (`renameIn`), extension defaults to `.yaml`.

## `spec_linux.go`
- Purpose: Linux-specific atomic rename helper with optional no-overwrite semantics.
- Important symbols/configuration: `renameIn` using `unix.Renameat2`; `RENAME_NOREPLACE` when `overwrite=false`.
- Dependencies: `golang.org/x/sys/unix`.
- Integration role: Safe spec file commit path for `Spec.write`.
- Risks: Depends on kernel/filesystem support for `Renameat2`; failures bubble as write errors.
- Study notes: Uses directory FD-relative rename to keep operation scoped and atomic.

## `spec_other.go`
- Purpose: Non-Linux fallback rename helper.
- Important symbols/configuration: `renameIn` via `os.Stat` + `os.Rename`.
- Dependencies: standard `os`, `filepath`.
- Integration role: Cross-platform compatibility for spec write flow.
- Risks: Existence check + rename is not atomic race-free; semantics slightly weaker than Linux path.
- Study notes: Preserves overwrite policy but without `Renameat2` guarantees.

