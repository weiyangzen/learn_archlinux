# Research: sources/virtualization-containers/moby/vendor/tags.cncf.io/container-device-interface/pkg/cdi/container-edits_windows.go

Source group: `group-034549-9caa278f71c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `annotations.go`
**Purpose**
- Encodes/decodes CDI requests in K8s annotations using `cdi.k8s.io/` keys.

**Important symbols/config**
- `AnnotationPrefix = "cdi.k8s.io/"`.
- `UpdateAnnotations(...)`: validates key/value, prevents key reuse, writes atomically (no mutation on error path).
- `ParseAnnotations(...)`: extracts CDI annotation keys and validates each device as fully qualified.
- `AnnotationKey(...)`: builds `plugin_deviceID` key suffix with strict length/charset checks (`maxNameLen=63`).
- `AnnotationValue(...)`: joins devices by `,` after qualified-name parsing.

**Dependencies**
- `tags.cncf.io/container-device-interface/pkg/parser` for qualified-name and character validation.

**Integration role**
- Bridge from device-plugin allocation metadata to CDI device injection requests.

**Risks**
- Duplicate key hard-fails update.
- `ParseAnnotations` returns error on first invalid device and drops all collected output.
- Key length/charset constraints can reject legitimate-looking plugin/device IDs.

**Study notes**
- Annotation format compatibility is explicitly tied to `UpdateAnnotations()` conventions.

---

## `cache.go`
**Purpose**
- Core in-memory CDI spec/device index with optional filesystem watch-based auto-refresh.

**Important symbols/config**
- `Cache` fields: `specDirs`, `specs`, `devices`, error maps, `autoRefresh`, `watch`.
- Options: `WithAutoRefresh`, `WithSpecDirs` (from other file).
- Lifecycle: `NewCache/newCache`, `Configure/configure`, `Refresh/refresh/refreshIfRequired`.
- Device injection: `InjectDevices(...)` resolves devices, merges spec+device edits, applies once.
- Spec file ops: `WriteSpec`, `RemoveSpec` target highest-priority spec dir.
- Query APIs: `GetDevice`, `ListDevices/Vendors/Classes`, `GetVendorSpecs`, error getters.
- `watch` helper wraps `fsnotify` with tracked dirs and OS-specific event mask behavior (`darwin` adds `Create`).

**Dependencies**
- `fsnotify`, OCI spec types, CDI spec-go, standard sync/fs/path packages.
- Internal calls to `scanSpecDirs`, `Spec`/`Device`/`ContainerEdits`.

**Integration role**
- Main orchestration point for loading CDI specs, resolving conflicts by priority, and mutating OCI specs for runtime consumption.

**Risks**
- Refresh errors are often recorded but ignored at call sites (`_ = ...`); callers must inspect `GetErrors()`.
- Conflict resolution removes same-priority conflicting devices entirely.
- Watcher creation failure degrades to forced refresh behavior; may impact performance.
- Background watch goroutine + shared lock means long refresh paths can serialize readers/writers.

**Study notes**
- Priority model: later `specDirs` entry has higher priority.
- In `InjectDevices`, unresolved devices cause error and no `Apply`; resolved set is still computed.

---

## `container-edits.go`
**Purpose**
- Validates, merges, and applies CDI `ContainerEdits` into OCI runtime specs.

**Important symbols/config**
- Hook name constants and `validHookNames`.
- `ContainerEdits.Apply(...)`: applies env, device nodes, net devices, mounts, hooks, Intel RDT, additional GIDs.
- `Validate()`: validates all edit subtypes.
- `Append(...)`: concatenates/overlays edits.
- Validation helpers/types: `ValidateEnv`, `ValidateNetDevices`, wrappers `LinuxNetDevice`, `DeviceNode`, `Hook`, `Mount`, `IntelRdt`.
- `sortMounts` with `orderedMounts`: stable sort by destination path depth.

**Dependencies**
- OCI runtime-spec + runtime-tools generator (`ocigen`), CDI spec-go.

**Integration role**
- Central translation layer from CDI spec semantics to concrete OCI config mutations.

**Risks**
- Hook names outside predefined set fail.
- Device permission/type validation is strict.
- Net device uniqueness enforced by both `HostInterfaceName` and `Name`.
- `isEmpty()` behavior is nuanced (`nil` receiver returns `false`), relevant for validation logic.

**Study notes**
- Some OCI fields are set via direct struct edits because `ocigen` lacks full support (net devices, some hooks, Intel RDT details).

---

## `container-edits_unix.go`
**Purpose**
- Unix implementation for populating missing `DeviceNode` details from host device metadata.

**Important symbols/config**
- Build tag `!windows`.
- `deviceInfoFromPath(...)`: `unix.Lstat`, infers device type, major/minor, file mode.
- `DeviceNode.fillMissingInfo()`: fills `HostPath`, file mode, type/major/minor with minimal-spec shortcuts.

**Dependencies**
- `golang.org/x/sys/unix`, `os`.

**Integration role**
- Ensures CDI device nodes are concretized before OCI injection on Unix-like systems.

**Risks**
- If host path is not stat’able and spec is not minimally complete, injection fails.
- Type mismatch between declared and actual host device is fatal.
- FIFO special-casing skips major/minor update.

**Study notes**
- Rootless-related behavior: file mode is still updated even for minimally specified devices.

---

## `container-edits_windows.go`
**Purpose**
- Windows stub for `DeviceNode.fillMissingInfo()`.

**Important symbols/config**
- Build tag `windows`.
- Returns `fmt.Errorf("unimplemented")`.

**Dependencies**
- `fmt`.

**Integration role**
- Satisfies cross-platform build; indicates missing Windows device-node enrichment support.

**Risks**
- Any path needing `fillMissingInfo()` on Windows will fail at runtime.

**Study notes**
- Clear portability gap versus Unix path.

---

## `default-cache.go`
**Purpose**
- Provides singleton default cache and package-level convenience functions.

**Important symbols/config**
- `defaultCache`, `getDefaultOnce sync.Once`.
- `getOrCreateDefaultCache(options...)` returns `(cache, created)`.
- Package APIs: `GetDefaultCache`, `Configure`, `Refresh`, `InjectDevices`, `GetErrors`.

**Dependencies**
- `sync`, OCI spec type.

**Integration role**
- Simplifies CDI consumption for callers that do not want explicit cache lifecycle management.

**Risks**
- First initialization options are sticky due to `sync.Once`; later `Configure` only mutates existing cache.
- Global singleton may complicate test isolation.

**Study notes**
- `Configure(options...)` is effectively no-op on first creation if options were passed into creation path.

---

## `device.go`
**Purpose**
- Wraps CDI device entries with spec context and validation/application helpers.

**Important symbols/config**
- `Device` struct (`*cdi.Device`, `spec *Spec`).
- `newDevice(...)` validates and associates with parent spec.
- `GetQualifiedName()` via parser (`vendor/class=name` domain).
- `ApplyEdits(...)` delegates to device edits.
- `validate()`: name + annotations + non-empty edits + edit validation.

**Dependencies**
- OCI spec type, internal annotation validation, parser, CDI spec-go.

**Integration role**
- Per-device object used by cache indexing and injection flow.

**Risks**
- Device with empty edits is rejected.
- Validation depends on both parser rules and external annotation constraints.

**Study notes**
- Qualified name construction ties directly to parent spec vendor/class fields.

---

## `doc.go`
**Purpose**
- Package-level conceptual and usage documentation for CDI API.

**Important symbols/config**
- Describes default cache behavior, refresh patterns, injection flow, spec generation/removal helpers, directory precedence, and validation schema behavior.

**Dependencies**
- Documentation only; references package APIs and external schema path `/etc/cdi/schema/schema.json`.

**Integration role**
- Defines expected operational model for integrators (runtime clients/implementations).

**Risks**
- Contains sample-code typos/inconsistencies (e.g., mixed `specs`/`cdi` naming in snippets), so examples should be cross-checked against actual API signatures.

**Study notes**
- Priority and directory strategy (`/etc/cdi` vs `/var/run/cdi`) is explicitly part of intended design.

---

## `oci.go`
**Purpose**
- Converts CDI wrapper structs to OCI runtime-spec structs.

**Important symbols/config**
- `Hook.toOCI`, `Mount.toOCI`, `DeviceNode.toOCI`, `IntelRdt.toOCI`, `LinuxNetDevice.toOCI`.

**Dependencies**
- `github.com/opencontainers/runtime-spec/specs-go`.

**Integration role**
- Low-level adapter used by `ContainerEdits.Apply()`.

**Risks**
- Pure mapping layer; semantic safety relies on prior validation.

**Study notes**
- `LinuxNetDevice.toOCI()` maps only `Name`; host interface keying is handled externally in map insertion logic.

---

## `spec-dirs.go`
**Purpose**
- Defines default CDI spec directories and directory scan behavior.

**Important symbols/config**
- Defaults: `DefaultStaticDir=/etc/cdi`, `DefaultDynamicDir=/var/run/cdi`, `DefaultSpecDirs`.
- `WithSpecDirs(...)` cleans and sets cache dirs.
- `ErrStopScan` sentinel.
- `scanSpecDirs(...)`: walks each directory, loads `.json`/`.yaml` via `ReadSpec`, calls callback with `(path, priority, spec, err)`.

**Dependencies**
- `os`, `filepath`, `io/fs`.

**Integration role**
- Feeds cache refresh pipeline with parsed specs and per-file errors.

**Risks**
- Missing directory is silently skipped during walk.
- Subdirectories are skipped entirely.
- Scan callback controls termination behavior; misuse can abort scanning early.

**Study notes**
- Priority equals index in `dirs`; higher conflict precedence is implemented elsewhere using this value.

---

## `spec.go`
**Purpose**
- CDI spec model: parse/read/validate/write, naming helpers, and metadata for cache conflict handling.

**Important symbols/config**
- `Spec` wraps raw `cdi.Spec` plus `vendor`, `class`, `path`, `priority`, `devices`.
- I/O: `ReadSpec`, `ParseSpec`, `write`.
- Construction/validation: `newSpec`, `validate`, `validateSpec` with optional external validator (`SetSpecValidator` + RW lock).
- Accessors: vendor/class/path/priority/device.
- Edit application: `ApplyEdits`.
- Naming helpers: `GenerateSpecName`, `GenerateTransientSpecName`, and raw-spec variants.

**Dependencies**
- YAML/JSON marshaling (`sigs.k8s.io/yaml`, `gopkg.in/yaml.v3`), OCI spec type, parser, internal validation, CDI spec-go.

**Integration role**
- Canonical boundary for spec correctness and filesystem persistence; upstream of cache/device injection.

**Risks**
- Strict YAML unmarshal can reject loosely formatted specs.
- Spec with no devices is invalid.
- Duplicate device names in one spec are fatal.
- `write()` relies on atomic-ish temp file + `renameIn`, with platform-specific semantics.

**Study notes**
- Extension normalization defaults to `.yaml` when missing/unsupported.

---

## `spec_linux.go`
**Purpose**
- Linux-specific atomic rename helper for spec writes.

**Important symbols/config**
- `renameIn(...)` uses `unix.Renameat2` with optional `RENAME_NOREPLACE`.

**Dependencies**
- `os`, `golang.org/x/sys/unix`.

**Integration role**
- Enables overwrite-controlled finalization of temp-written spec files in `Spec.write()`.

**Risks**
- Requires kernel/filesystem support for `Renameat2`; failure bubbles as write error.

**Study notes**
- Uses directory fd-relative rename to keep operations scoped.

---

## `spec_other.go`
**Purpose**
- Non-Linux fallback rename helper.

**Important symbols/config**
- Build tag `!linux`.
- `renameIn(...)` uses `os.Stat` + `os.Rename`; enforces no-overwrite via explicit existence check.

**Dependencies**
- `os`, `filepath`.

**Integration role**
- Cross-platform counterpart for `Spec.write()` final rename step.

**Risks**
- Check-then-rename is not atomic against races when `overwrite=false`.

**Study notes**
- Behavior matches intent, but with weaker guarantees than Linux `Renameat2`.

