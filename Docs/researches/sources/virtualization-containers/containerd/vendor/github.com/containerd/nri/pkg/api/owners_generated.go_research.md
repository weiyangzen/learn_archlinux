# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/owners_generated.go

Source group: `group-028778-bdc7b2bf7479`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/adjustment.go`
- **Purpose:** Fluent mutator API for building `ContainerAdjustment` payloads (annotations, env, mounts, hooks, Linux resources/devices/sysctls/RDT/memory policy, etc.).
- **Important symbols/config:** `Add*`/`Remove*` methods; removal marker protocol via `MarkForRemoval`; `UpdateArgs` uses leading empty-string sentinel (`[]string{""}+args`) to indicate non-conflicting override; many `init*` lazy allocators.
- **Dependencies:** `slices.Clone`, optional wrappers (`Int64`, `UInt64`, `Bool`, `String`, `RepeatedString`), protobuf model types.
- **Integration role:** Primary helper layer plugins/runtime code use to construct create-time container adjustments safely without manual struct initialization.
- **Risks:** Assumes add-after-delete ordering for map-like fields; several `TODO` note shallow pointer reuse (no deep copy of input structs), which can allow aliasing/mutation after append.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api.proto`
- **Purpose:** Canonical NRI API schema: services (`Runtime`, `Plugin`, `HostFunctions`), lifecycle RPCs, container/pod/resource models, ownership tracking, validation, and enums.
- **Important symbols/config:** `ContainerAdjustment`, `ContainerUpdate`, `ValidateContainerAdjustment*`, `OwningPlugins/FieldOwners`, `Field` enum for ownership indexing, `Event` bitmask semantics, `option go_package`.
- **Dependencies:** Proto3; generated into Go + ttrpc + wasm plugin bindings.
- **Integration role:** Single source for wire compatibility between runtime and plugins (native/ttrpc and wasm-hosted flows).
- **Risks:** Schema evolution sensitivity (field numbers/enums); `Field` enum must stay aligned with generated ownership code; semantic conventions (e.g., removal marker behavior) are not encoded directly in proto types.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api_host.pb.go`
- **Purpose:** Generated non-wasm host-side wasm bridge for loading and invoking plugin exports.
- **Important symbols/config:** `PluginPluginAPIVersion=1`; `PluginPlugin.Load`; required exports (`plugin_*`, `malloc`, `free`, `plugin_api_version`); host import `env.log`.
- **Dependencies:** `wazero`, `go-plugin/wasm`, generated `MarshalVT/UnmarshalVT`.
- **Integration role:** Runtime adapter that marshals protobuf requests into wasm memory, calls exported plugin functions, unmarshals responses.
- **Risks:** Heavy panic usage in host function shim (`_Log`); manual memory/pointer-size protocol with high-bit error flag assumes payload < 2 GiB; repetitive generated call paths increase maintenance cost if generator/protocol changes.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api_options.pb.go`
- **Purpose:** Generated config helpers for wasm runtime setup.
- **Important symbols/config:** `WazeroConfig`, option funcs `WazeroRuntime`, `WazeroModuleConfig`, `DefaultWazeroRuntime()` that instantiates WASI.
- **Dependencies:** `wazero`, `wasi_snapshot_preview1`.
- **Integration role:** Pluggable constructor path used by `NewPluginPlugin` for runtime/module configuration.
- **Risks:** Misconfigured runtime/module start functions can break plugin loading; default behavior tightly couples to WASI availability.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api_plugin.pb.go`
- **Purpose:** Generated wasm-side plugin stubs (`wasip1` build) exposing `plugin_*` exports and host import wrappers.
- **Important symbols/config:** Global `plugin Plugin`; `RegisterPlugin`; exported handlers (`//go:wasmexport`); error signaling via packed ptr/size high-bit.
- **Dependencies:** `go-plugin/wasm` pointer helpers, protobuf VT marshal/unmarshal.
- **Integration role:** Entrypoint layer a wasm plugin binary exposes so host can invoke NRI RPC handlers.
- **Risks:** Global plugin must be registered before calls (nil panic risk); uses `context.Background()` (no per-call cancel/deadline propagation); malformed payloads mostly return `0` without rich diagnostics.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api_service.pb.go`
- **Purpose:** Generated Go service interfaces for `Plugin` and `HostFunctions`.
- **Important symbols/config:** Interface method set mirrors proto RPC surface exactly.
- **Dependencies:** `context`, protobuf runtime version guards.
- **Integration role:** Compile-time contracts for implementations and adapters (native and wasm layers).
- **Risks:** Interface churn tracks proto churn directly; implementations must keep full method coverage.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/api_ttrpc.pb.go`
- **Purpose:** Generated ttrpc server/client plumbing for `Runtime`, `Plugin`, and `HostFunctions`.
- **Important symbols/config:** `Register*Service`, `New*Client`, service names (`nri.pkg.api.v1alpha1.*`).
- **Dependencies:** `github.com/containerd/ttrpc`.
- **Integration role:** Native RPC transport path when plugins communicate over ttrpc sockets instead of wasm ABI.
- **Risks:** Service/method string mismatch would break calls; largely boilerplate but high-surface generated code.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/container.go`
- **Purpose:** Convenience timestamp conversion from protobuf int64 fields to `time.Time`.
- **Important symbols/config:** `GetCreatedAtTime`, `GetStartedAtTime`, `GetFinishedAtTime` interpret values as nanoseconds since zero time.
- **Dependencies:** `time`.
- **Integration role:** Readability helper for callers consuming container lifecycle timestamps.
- **Risks:** Assumes wire value unit is nanoseconds; if upstream units differ, conversions are wrong.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/device.go`
- **Purpose:** OCI↔NRI conversion helpers for devices plus comparison/removal-marker helpers.
- **Important symbols/config:** `FromOCILinuxDevices`, `(*LinuxDevice).ToOCI`, `AccessString`, `Cmp`, `IsMarkedForRemoval`.
- **Dependencies:** OCI runtime-spec.
- **Integration role:** Normalizes device data for adjustment/update logic and OCI spec emission.
- **Risks:** `Cmp` implementation contradicts comment (“returns true if equal”) and currently returns inequality on major/minor; review before relying on it.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/doc.go`
- **Purpose:** Package doc placeholder.
- **Important symbols/config:** None beyond `package api`.
- **Dependencies:** None.
- **Integration role:** Minimal Go package documentation anchor.
- **Risks:** No functional risk; just empty doc scaffold.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/env.go`
- **Purpose:** Environment variable conversion/removal helpers.
- **Important symbols/config:** `(*KeyValue).ToOCI`, `FromOCIEnv`, `IsMarkedForRemoval`.
- **Dependencies:** `strings`.
- **Integration role:** Bridges `[]string{"K=V"}` OCI format and structured `KeyValue`.
- **Risks:** Edge parsing behavior depends on `SplitN(...,2)`; keys with empty name/value are preserved as-is.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/event.go`
- **Purpose:** Event naming and bitmask utilities for plugin subscriptions.
- **Important symbols/config:** `EventPrettyNames`, `EventMask`, `ParseEventMask`, `MustParseEventMask`, `ValidEvents`.
- **Dependencies:** `fmt`, `strings`.
- **Integration role:** Human/CLI-friendly event selection and logging around `ConfigureResponse.events`.
- **Risks:** Bitmask math depends on enum ordering (`Event_LAST` sentinel semantics); unknown bits are surfaced but not normalized.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/helpers.go`
- **Purpose:** Generic copy helpers and removal-marker helpers.
- **Important symbols/config:** `DupStringSlice`, `DupStringMap`, `MarkForRemoval`, `IsMarkedForRemoval`, `ClearRemovalMarker`.
- **Dependencies:** None.
- **Integration role:** Shared primitive utilities used across conversion and ownership code.
- **Risks:** Marker scheme overloads leading `-`; real keys beginning with `-` are ambiguous without external escaping rules.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/hooks.go`
- **Purpose:** Hook list composition and OCI conversion helpers.
- **Important symbols/config:** `(*Hooks).Append`, `(*Hooks).Hooks`, `(*Hook).ToOCI`, `FromOCIHooks`, `FromOCIHookSlice`.
- **Dependencies:** OCI runtime-spec.
- **Integration role:** Converts and merges OCI lifecycle hooks for container adjustments.
- **Risks:** `Append` assumes receiver is non-nil; deprecated OCI `Prestart` still carried (explicit lint suppression).

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/ioprio.go`
- **Purpose:** OCI↔NRI conversion for Linux IO priority and class enums.
- **Important symbols/config:** `FromOCILinuxIOPriority`, `(*LinuxIOPriority).ToOCI`, class mappers.
- **Dependencies:** OCI runtime-spec.
- **Integration role:** Enables passing IO scheduler priority through NRI adjustment fields.
- **Risks:** Enum map lookups silently fall back to zero value for unknown strings.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/linux-scheduler.go`
- **Purpose:** OCI↔NRI conversion for Linux scheduler policy/flags/attributes.
- **Important symbols/config:** `FromOCILinuxScheduler`, `(*LinuxScheduler).ToOCI`, policy/flag converters.
- **Dependencies:** OCI runtime-spec.
- **Integration role:** Scheduler tuning propagation in `LinuxContainer{,Adjustment}`.
- **Risks:** Unknown enum token mapping resolves to zero values; `SCHED_NONE` intentionally serializes as nil.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/memorypolicy.go`
- **Purpose:** OCI↔NRI conversion for NUMA/memory policy mode and flags.
- **Important symbols/config:** `FromOCILinuxMemoryPolicy`, `(*LinuxMemoryPolicy).ToOCI`, mode/flag converters.
- **Dependencies:** OCI runtime-spec.
- **Integration role:** Supports memory policy fields used by create-time adjustments.
- **Risks:** Unknown mode/flag strings collapse to default enum zero; no explicit validation.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/mount.go`
- **Purpose:** OCI mount conversion, comparison, and SELinux relabel pseudo-option constant.
- **Important symbols/config:** `SELinuxRelabel`, `FromOCIMounts`, `(*Mount).ToOCI`, `Cmp`, `IsMarkedForRemoval`.
- **Dependencies:** `sort`, OCI runtime-spec.
- **Integration role:** Mount adjustment translation and conflict logic support.
- **Risks:** `Cmp` appears flawed: option slices are allocated but never populated before sorting, so option-content comparison is ineffective.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/namespace.go`
- **Purpose:** OCI namespace conversion and removal-marker check.
- **Important symbols/config:** `FromOCILinuxNamespaces`, `(*LinuxNamespace).IsMarkedForRemoval`.
- **Dependencies:** OCI runtime-spec.
- **Integration role:** Namespace adjustments in create path and ownership tracking by namespace type.
- **Risks:** No reverse converter here; caller must serialize manually elsewhere.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/net-device.go`
- **Purpose:** OCI↔NRI conversion helpers for Linux network device map entries.
- **Important symbols/config:** `FromOCILinuxNetDevice(s)`, `(*LinuxNetDevice).ToOCI`, `ToOCILinuxNetDevices`.
- **Dependencies:** OCI runtime-spec.
- **Integration role:** Bridges network device mapping in `LinuxContainer`/adjustment structs.
- **Risks:** Nil/empty map behavior differs (`len==0` returns nil), which can affect semantic equality checks.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/optional.go`
- **Purpose:** Constructors/getters for proto “optional wrapper” message types.
- **Important symbols/config:** `String/Int/Int64/UInt64/Bool/FileMode/...`, `RepeatedString`, `Get` methods.
- **Dependencies:** `os`, `slices`.
- **Integration role:** Core utility used everywhere to set optional protobuf fields from native values.
- **Risks:** Interface-typed constructors are permissive and silently return nil on unsupported types; signed/unsigned casts can wrap; file itself flags this design as `FIXME`.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/owners.go`
- **Purpose:** Runtime-side ownership/conflict tracking primitives for plugin-adjustable fields.
- **Important symbols/config:** `OwningPlugins`, `FieldOwners`, `CompoundFieldOwners`, conflict checks (`IsSimpleConflict`/`IsCompoundConflict`), clear/claim semantics, `Field.Key()`.
- **Dependencies:** `fmt`, `strings`, generated field-specific methods.
- **Integration role:** Enforces “one plugin owns a field/entry” policy and supports conflict diagnostics/validation flows.
- **Risks:** Explicitly not goroutine-safe; conflict bypass relies on removal marker convention (`MarkForRemoval(plugin)`), so misuse can mask true conflicts.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/owners_generated.go`
- **Purpose:** Generated per-field claim/owner/clear helpers bound to `Field` enum values.
- **Important symbols/config:** `Claim*`, `*Owner`, `Clear*` methods for every adjustable field/compound entry.
- **Dependencies:** `owners.go` generic internals + `Field` enum stability.
- **Integration role:** Eliminates handwritten repetitive ownership logic and keeps call sites typed/self-documenting.
- **Risks:** Tight coupling to enum names/values; regeneration required when proto `Field` evolves.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/plugin.go`
- **Purpose:** Plugin naming/index constants and validators.
- **Important symbols/config:** socket/env constants (`DefaultSocketPath`, `NRI_PLUGIN_*`), `ParsePluginName`, `CheckPluginIndex`, `CheckPluginName`.
- **Dependencies:** `errors`, `fmt`, `strings`.
- **Integration role:** Input validation for external plugin discovery/launch conventions (`NN-name` pattern).
- **Risks:** Strict 2-digit index constraint can limit future naming schemes unless changed consistently.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/resources.go`
- **Purpose:** OCI↔NRI conversion/copy logic for Linux resources and RDT config.
- **Important symbols/config:** `UnlimitedPidsLimit=-1`, `FromOCILinuxResources`, `(*LinuxResources).ToOCI`, `Copy` methods.
- **Dependencies:** OCI runtime-spec, optional wrappers.
- **Integration role:** Central transformer for update/adjust resource payloads.
- **Risks:** `Pids` conversion treats `nil`/`0` specially (0 omitted); deprecated kernel memory field still mapped; copy/conversion semantics must stay aligned with OCI spec changes.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/seccomp.go`
- **Purpose:** OCI↔NRI conversion helpers for seccomp policy, syscalls, and args.
- **Important symbols/config:** `FromOCILinuxSeccomp`, `From/ToOCILinuxSyscalls`, `From/ToOCILinuxSeccompArgs`.
- **Dependencies:** OCI runtime-spec.
- **Integration role:** Enables full seccomp policy transport via `LinuxContainerAdjustment`.
- **Risks:** `FromOCILinuxSeccomp` dereferences input without nil guard; callers must ensure non-nil input.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/strip.go`
- **Purpose:** Generated “semantic strip” methods that nil/clear empty fields for comparison.
- **Important symbols/config:** `Strip()` on many structs (`Hooks`, `LinuxResources`, `ContainerAdjustment`, etc.).
- **Dependencies:** Generated against proto model types.
- **Integration role:** Normalization step before equality checks (e.g., `go-cmp`) to avoid nil-vs-empty noise.
- **Risks:** In-place mutation can surprise callers if originals are reused; “empty” definition may erase meaningful zero values in some contexts.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/timeouts.go`
- **Purpose:** Default timeout constants for plugin lifecycle/request handling.
- **Important symbols/config:** `DefaultPluginRegistrationTimeout=5s`, `DefaultPluginRequestTimeout=2s`.
- **Dependencies:** `time`.
- **Integration role:** Baseline operational configuration for runtime-plugin interactions.
- **Risks:** Static defaults may be too strict/lenient across environments; callers should override where needed.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/update.go`
- **Purpose:** Fluent mutator API for `ContainerUpdate` (post-create resource updates).
- **Important symbols/config:** `SetContainerId`, resource setters (`SetLinux*`, `AddLinuxUnified`, `SetIgnoreFailure`), lazy `init*` helpers.
- **Dependencies:** Optional wrapper constructors and Linux resource model types.
- **Integration role:** Counterpart to `adjustment.go` for runtime updates to existing containers.
- **Risks:** Like adjustment helpers, mutable pointer fields can be shared if caller reuses objects; no conflict checks here (ownership enforced elsewhere).

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/validate.go`
- **Purpose:** Helpers for composing/consuming validation RPC payloads.
- **Important symbols/config:** `AddPlugin`, `AddResponse`, `AddOwners`, `ValidationResult`, `GetPluginMap`.
- **Dependencies:** `fmt`.
- **Integration role:** Supports `ValidateContainerAdjustment` pipeline before final container create acceptance.
- **Risks:** `AddResponse` and owners assignment are shallow (no copy); `GetPluginMap` key collisions can overwrite entries when names repeat.

### `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/api/version.go`
- **Purpose:** Runtime-version→NRI-version inference via static compatibility maps.
- **Important symbols/config:** `InferVersionFromRuntime`, `runtimeVersionMap` for `containerd`/`cri-o`, aliases `UnknownVersion`/`DevelVersion`.
- **Dependencies:** `github.com/containerd/nri/pkg/version`, `maps`, `slices`.
- **Integration role:** Compatibility shim when plugin/runtime must negotiate NRI version from runtime metadata.
- **Risks:** Static map can go stale quickly; closest-match logic may infer unintended versions if runtime tag format diverges.

