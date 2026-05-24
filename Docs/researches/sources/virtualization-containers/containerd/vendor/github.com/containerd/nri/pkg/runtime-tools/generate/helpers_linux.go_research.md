# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/runtime-tools/generate/helpers_linux.go

Source group: `group-028783-92405a49e504`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `generate.go`
**Purpose**
- Implements an NRI-aware wrapper around an OCI runtime-spec generator, translating `nri.ContainerAdjustment` into concrete `rspec.Spec` mutations.
- Central entrypoint is `(*Generator).Adjust(...)`, which applies a broad set of container runtime changes in a defined sequence.

**Important symbols / configuration**
- `UnderlyingGenerator` interface: abstraction over upstream runtime-tools generator; exposes base mutators plus `Spec()`.
- `Generator` struct: embeds `UnderlyingGenerator`, holds `Config *rspec.Spec`, and injectable hooks (`filter*`, `resolveBlockIO`, `resolveRdt`, `injectCDIDevices`, `checkResources`).
- `SpecGenerator(...)`: constructor that wires defaults (`nopFilter`) and applies `GeneratorOption`s.
- Option funcs: `WithLabelFilter`, `WithAnnotationFilter`, `WithBlockIOResolver`, `WithRdtResolver`, `WithResourceChecker`, `WithCDIDeviceInjector`.
- `UnlimitedPidsLimit = -1`: compatibility sentinel for runtime-spec PID limit pointer semantics.
- Adjustment methods map NRI fields to OCI: env, args, annotations, hooks, devices, cgroups path, OOM score, IO priority, scheduler, seccomp, namespaces, sysctl, net devices, memory policy, resources, BlockIO class, RDT class/object, mounts, rlimits.
- Local extension methods fill upstream gaps: lifecycle hooks (`AddCreateRuntimeHook`, etc.), Intel RDT setters/clearers, BlockIO setters/clearers, PID limit setter, net-device mutators, memory policy setter.
- `sortMounts()` + `orderedMounts`: deterministic mount ordering (depth first by destination parts, then lexical destination) for stable behavior/testing.
- `initConfig*()` guards lazily instantiate required sub-objects (`Process`, `Linux`, `Resources`, `Hooks`, etc.).

**Dependencies**
- OCI types: `github.com/opencontainers/runtime-spec/specs-go` (`rspec`).
- NRI API and helpers: `github.com/containerd/nri/pkg/api` (`nri`), including removal-mark semantics and OCI conversion helpers.
- Stdlib: `fmt`, `os`, `filepath`, `slices`, `sort`, `strings`.
- Linux propagation check delegated to `ensurePropagation(...)` from helper files.

**Integration role**
- Acts as the adaptation layer between high-level NRI policy/adjustment decisions and low-level OCI spec emitted to runtimes.
- Extensible through injected resolvers/checkers, allowing runtime-specific class resolution (BlockIO/RDT), CDI injection, and final resource validation.
- Preserves compatibility with upstream runtime-tools while adding NRI-required fields not covered there.

**Risks / edge cases**
- `Adjust` ordering is significant; reordering could change behavior (for example resource class resolution vs direct resource fields).
- `AdjustRlimits` appends without deduplication; repeated adjustments can accumulate duplicate entries.
- `SetLinuxResourcesPidsLimit` only sets when `limit > -1`; “unlimited” does not explicitly clear an existing limit pointer.
- `AdjustResources` sets memory swap equal to memory limit when limit is set; may not fit all cgroup policy expectations.
- `AdjustDevices` removes by key first, then re-adds; incorrect key/removal marking could unintentionally drop devices.
- `AdjustSeccompPolicy` writes directly to `g.Config.Linux.Seccomp`; assumes `Linux` already exists via prior init paths or existing config.
- Mount propagation enforcement can fail runtime adjustment if source mount propagation is incompatible.

**Study notes**
- Good file to understand NRI’s mutation model: keyed “remove markers”, optional wrapper fields, and OCI conversion boundaries.
- Focus on how options inject policy/runtime-specific logic without hardcoding containerd internals.
- Mount and propagation handling is a critical correctness area for Kubernetes/shared mount scenarios.

---

### `helpers_linux.go`
**Purpose**
- Linux-only mount propagation introspection and validation used by mount adjustment logic.

**Important symbols / configuration**
- Build tag: `//go:build linux`.
- `getPropagation(path string)`: finds nearest parent mount for `path` and maps mountinfo optional fields to propagation labels.
  - `shared:*` => `rshared`
  - `master:*` => `rslave`
  - otherwise returns `""` (private/unspecified handling by caller).
- `ensurePropagation(path string, accepted ...string)`: validates actual propagation is one of accepted values; returns descriptive error otherwise.

**Dependencies**
- `github.com/moby/sys/mountinfo` for parsing live mount table.
- Stdlib `filepath`, `strings`, `fmt`.

**Integration role**
- Called from `AdjustMounts` to enforce preconditions before enabling `rshared`/`rslave` rootfs propagation in OCI spec.
- Prevents generating mount propagation settings incompatible with host mount topology.

**Risks / edge cases**
- Relies on host mountinfo visibility; failures in mountinfo lookup block mount adjustment.
- Mapping treats only `shared` and `master`; returns empty for others, which may surface as mismatch errors.
- Longest mountpoint selection is correct for parent matching, but unusual mount setups could still be subtle.

**Study notes**
- This is runtime environment validation, not spec-only mutation; it ties OCI generation to host mount state.
- Useful place to inspect when mount propagation-related container startup failures occur.

---

### `helpers_other.go`
**Purpose**
- Non-Linux fallback for propagation checks.

**Important symbols / configuration**
- Build tag: `//go:build !linux`.
- `ensurePropagation(...)` is a no-op returning `nil`.

**Dependencies**
- None beyond stdlib-free function body.

**Integration role**
- Keeps cross-platform builds working by stubbing Linux mount propagation validation where it is not applicable.

**Risks / edge cases**
- On non-Linux platforms, propagation constraints are effectively unvalidated; behavior differs from Linux strictness.

**Study notes**
- Standard pattern for platform-specific behavior split via build tags.
- Confirms mount propagation safety guarantees are Linux-specific in this package.

