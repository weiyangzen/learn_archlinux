# Research: sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-spec/specs-go/version.go

Source group: `group-033865-a04115065251`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-spec/specs-go/config.go`

**Purpose**
Defines the OCI runtime configuration schema (`Spec`) and nearly all nested config types used to serialize/deserialize `config.json` for containers across Linux/Windows/Solaris/FreeBSD/z/OS/VM targets.

**Important symbols / configuration**
- Root object: `Spec` (`ociVersion`, `process`, `root`, `mounts`, `hooks`, `annotations`, per-OS blocks).
- Process model: `Process`, `User`, `LinuxCapabilities`, `POSIXRlimit`, `Scheduler`, `LinuxIOPriority`, `CPUAffinity`.
- Filesystem/mounting: `Root`, `Mount`, `LinuxIDMapping`.
- Lifecycle hooks: `Hook`, `Hooks` (`Prestart` deprecated; granular create/start hooks preferred).
- Linux-specific runtime model: `Linux`, namespaces, cgroup resources (`LinuxResources`, `LinuxCPU`, `LinuxMemory`, `LinuxBlockIO`, etc.), seccomp (`LinuxSeccomp*`), RDT, NUMA memory policy.
- Other platforms: `Solaris*`, `Windows*`, `VM*`, `ZOS*`, `FreeBSD*`.
- Many string-enum constants encode spec-level legal values (namespace types, seccomp actions/operators/arches, scheduler policy/flags, sharing modes, memory policy enums).

**Dependencies**
- Direct imports: `os` (for `os.FileMode` pointers in Linux/FreeBSD device structs).
- Internal package coupling: references many sibling `specs` types (all defined in this file set/package), no external runtime logic.

**Integration role**
- This is the canonical vendored data contract between Moby and OCI-compliant runtimes.
- Consumers typically unmarshal OCI bundle `config.json` into these structs, validate/apply via runtime implementation.
- JSON tags and optional pointer fields preserve wire compatibility and omission semantics.

**Risks**
- Highly permissive schema types (many `string` fields) shift correctness to validators/runtime; malformed values can pass parsing.
- Deprecated fields (`Hooks.Prestart`, `LinuxMemory.Kernel`) may still appear and require compatibility handling.
- Cross-platform fields are co-located; wrong platform usage can silently persist unless runtime validates `platform` expectations.
- Pointer vs zero-value semantics are easy to mis-handle (`nil` vs `0` meaning “unset” vs explicit setting).

**Study notes**
- Track required vs optional fields by absence of `omitempty` and pointer usage.
- Pay attention to spec evolution markers in comments (kernel/version caveats, deprecations).
- For behavior questions, pair this schema with runtime-side validation/application code, not this file alone.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-spec/specs-go/state.go`

**Purpose**
Defines OCI runtime state payloads returned by runtime commands and process-state handoff structures.

**Important symbols / configuration**
- `ContainerState` enum-like strings: `creating`, `created`, `running`, `stopped`.
- `State`: container runtime snapshot (`ociVersion`, `id`, `status`, `pid`, `bundle`, `annotations`).
- `ContainerProcessState`: process-level handoff container including `fds`, `pid`, `metadata`, and embedded `State`.
- `SeccompFdName = "seccompFd"`: canonical FD name for seccomp notify descriptor passing.

**Dependencies**
- No imports; pure type/constant declarations in `specs` package.

**Integration role**
- Used for runtime status/reporting APIs and for passing process metadata/FD mappings (e.g., via `SCM_RIGHTS`) between runtime components.

**Risks**
- State strings are plain values; non-constant values can still be assigned unless validated externally.
- `Pid` is optional in `State`; code must handle absent PID for non-running states.
- `Fds` index alignment with passed FDs is contract-sensitive and easy to break.

**Study notes**
- Treat this as wire-format contract, not lifecycle logic.
- Verify downstream code enforces legal state transitions and FD naming/index conventions.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/opencontainers/runtime-spec/specs-go/version.go`

**Purpose**
Publishes the OCI spec version supported by this vendored package.

**Important symbols / configuration**
- Version components: `VersionMajor=1`, `VersionMinor=3`, `VersionPatch=0`, `VersionDev=""`.
- Computed `Version` string via `fmt.Sprintf("%d.%d.%d%s", ...)` (currently `1.3.0`).

**Dependencies**
- Imports `fmt` only.

**Integration role**
- Shared source of truth for `ociVersion` values in spec/state payloads and compatibility checks in surrounding code.

**Risks**
- If vendored package version drifts from runtime behavior, reported `ociVersion` can misrepresent actual support.
- `VersionDev` suffix can alter comparison behavior if callers assume strict semver parsing without suffix handling.

**Study notes**
- In vendored trees, always correlate this file with the pinned upstream runtime-spec commit/tag.
- Audit callers for string equality vs semantic version comparison logic.

