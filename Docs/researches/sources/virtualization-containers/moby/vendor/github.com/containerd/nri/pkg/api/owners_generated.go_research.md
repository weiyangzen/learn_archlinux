# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/owners_generated.go

Source group: `group-033226-30771efbeb71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/adjustment.go`
- **Purpose:** Fluent mutators for `ContainerAdjustment` (create-time container edits) with lazy init helpers for nested fields.
- **Important symbols/config:** `Add*`/`Remove*` methods, `SetArgs` vs `UpdateArgs` (leading `""` marker for non-conflicting override), `SetLinux*` resource setters, `MarkForRemoval` usage for compound-field deletes.
- **Dependencies/integration:** Depends on protobuf model types (`ContainerAdjustment`, `Linux*` messages) and optional constructors (`Int64`, `UInt64`, `Bool`, etc.); feeds ownership/conflict logic in `owners*.go` and runtime application logic.
- **Risks/study notes:** Removal semantics assume add-after-delete ordering per key; several methods append raw pointers (`TODO should we dup`) so caller-side aliasing/mutation can leak into stored adjustments.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/api.proto`
- **Purpose:** Canonical NRI API contract (services, messages, enums) for runtime↔plugin lifecycle, adjustments, updates, eviction, validation, and ownership metadata.
- **Important symbols/config:** Services `Runtime`, `Plugin`, `HostFunctions`; event enum bitmask model; `ContainerAdjustment`/`ContainerUpdate`; ownership graph (`OwningPlugins`, `FieldOwners`, `CompoundFieldOwners`); `go_package = "github.com/containerd/nri/pkg/api;api"`.
- **Dependencies/integration:** Source for generated Go interfaces/stubs (`api_service.pb.go`, `api_ttrpc.pb.go`, wasm bridge files); maps closely to OCI concepts via conversion helpers in handwritten files.
- **Risks/study notes:** v1alpha1 schema with compatibility burden; many optional wrapper messages increase marshaling complexity; field ownership model is central for multi-plugin conflict handling.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/api_host.pb.go`
- **Purpose:** Generated non-WASI host-side wasm loader/invoker for `Plugin` API plus host export wiring for `HostFunctions.Log`.
- **Important symbols/config:** Build tag `!wasip1`; `PluginPluginAPIVersion = 1`; `PluginPlugin.Load()` checks exported wasm functions and API version; per-RPC wrapper marshals VT protobuf, writes/reads wasm memory, decodes error via high bit in returned size.
- **Dependencies/integration:** Uses `wazero`, `go-plugin/wasm`, `sys.ExitError`, generated interfaces from `api_service.pb.go`; runtime-side entrypoint for wasm plugin execution.
- **Risks/study notes:** Heavy boilerplate generated code; panic on host callback decode failures; protocol assumes response payload <2 GiB (bit 31 reserved for error marker).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/api_options.pb.go`
- **Purpose:** Config plumbing for wasm runtime instantiation used by host-side plugin loader.
- **Important symbols/config:** `WazeroConfig`, `wazeroConfigOption`, `WazeroRuntime(...)`, `WazeroModuleConfig(...)`, `DefaultWazeroRuntime()` (instantiates WASI preview1).
- **Dependencies/integration:** Used by `NewPluginPlugin` in `api_host.pb.go` to customize runtime/module behavior.
- **Risks/study notes:** Minimal but critical extension seam; invalid custom runtime/module config can break plugin loading globally.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/api_plugin.pb.go`
- **Purpose:** Generated WASI plugin-side exports/imports bridging wasm ABI to `Plugin` Go interface implementation.
- **Important symbols/config:** Build tag `wasip1`; exported `plugin_*` functions; global `var plugin Plugin` set via `RegisterPlugin`; imports host log via `//go:wasmimport env log`.
- **Dependencies/integration:** Counterpart to `api_host.pb.go`; serializes VT protobuf and returns packed ptr/size with same error-bit convention.
- **Risks/study notes:** If `RegisterPlugin` not called, exported handlers dereference nil `plugin`; decode failures return `0` silently (limited error signaling path).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/api_service.pb.go`
- **Purpose:** Generated core Go interfaces (`Plugin`, `HostFunctions`) from proto service definitions.
- **Important symbols/config:** Method set mirrors full lifecycle/event/validation API; uses `context.Context` signatures.
- **Dependencies/integration:** Implemented by plugins/hosts; consumed by wasm and ttrpc generated layers.
- **Risks/study notes:** Interface expansion is a breaking change for implementations; comments are authoritative behavior hints for each RPC.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/api_ttrpc.pb.go`
- **Purpose:** Generated ttrpc transport bindings (service registration + clients) for `Runtime`, `Plugin`, and `HostFunctions`.
- **Important symbols/config:** Build tag `!wasip1`; `Register*Service` functions; `New*Client` implementations calling `client.Call`.
- **Dependencies/integration:** Concrete IPC path for non-wasm plugin/runtime interactions.
- **Risks/study notes:** Pure generated dispatch layer with little validation; request/response type mismatches surface at runtime via unmarshal/call errors.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/container.go`
- **Purpose:** Convenience conversion of nanosecond timestamp fields in `Container` into `time.Time`.
- **Important symbols/config:** `GetCreatedAtTime`, `GetStartedAtTime`, `GetFinishedAtTime`; zero-time fallback on nil receiver.
- **Dependencies/integration:** Uses proto int64 fields (`CreatedAt`, etc.) semantics from `api.proto`.
- **Risks/study notes:** Assumes stored unit is nanoseconds; misuse if upstream changes unit.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/device.go`
- **Purpose:** OCI↔NRI conversion helpers for Linux devices plus removal-marker and access-string utilities.
- **Important symbols/config:** `FromOCILinuxDevices`, `(*LinuxDevice).ToOCI`, `AccessString`, `IsMarkedForRemoval`, `Cmp`.
- **Dependencies/integration:** Depends on OCI runtime-spec and optional wrappers (`FileMode`, `UInt32`); used when translating spec/device adjustments.
- **Risks/study notes:** `Cmp` comment says “equal” but implementation returns `d.Major != v.Major || d.Minor != v.Minor` (inequality-like behavior), so callers must verify intended semantics.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/doc.go`
- **Purpose:** Package doc stub for `api`.
- **Important symbols/config:** No exported logic.
- **Dependencies/integration:** Keeps package-level documentation anchor.
- **Risks/study notes:** No behavioral content.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/env.go`
- **Purpose:** Environment variable conversions and helpers.
- **Important symbols/config:** `(*KeyValue).ToOCI`, `FromOCIEnv`, `(*KeyValue).IsMarkedForRemoval`.
- **Dependencies/integration:** Used by container/spec translation and adjustment processing.
- **Risks/study notes:** `SplitN(..., 2)` makes `default` switch branch unreachable; parsing tolerates malformed entries but may yield empty key/value combinations.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/event.go`
- **Purpose:** Event naming, parsing, and bitmask operations for plugin subscriptions.
- **Important symbols/config:** `EventPrettyNames`, `EventMask`, `ParseEventMask`, `MustParseEventMask`, `ValidEvents`, `Set/Clear/IsSet/PrettyString`.
- **Dependencies/integration:** Directly maps proto `Event` enum and `ConfigureResponse.events` bitset usage.
- **Risks/study notes:** Bit operations assume contiguous enum numbering from `1`; unknown names fail fast in parser.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/helpers.go`
- **Purpose:** Small shared helpers for slice/map duplication and removal-marker encoding.
- **Important symbols/config:** `DupStringSlice`, `DupStringMap`, `IsMarkedForRemoval`, `MarkForRemoval`, `ClearRemovalMarker`.
- **Dependencies/integration:** Widely reused across adjustments, ownership tracking, and OCI adapters.
- **Risks/study notes:** Removal marker uses leading `-`; plain keys starting with `-` are ambiguous by design.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/hooks.go`
- **Purpose:** OCI hook conversion and compositional helpers for NRI hooks.
- **Important symbols/config:** `(*Hooks).Append`, `(*Hooks).Hooks` (nil-if-empty), `(*Hook).ToOCI`, `FromOCIHooks`, `FromOCIHookSlice`.
- **Dependencies/integration:** Bridges proto hook model with OCI runtime-spec hooks during create-time adjustments.
- **Risks/study notes:** Handles deprecated OCI `Prestart` intentionally; mutation methods append in place.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/ioprio.go`
- **Purpose:** Convert Linux I/O priority structures/enums between OCI and NRI.
- **Important symbols/config:** `FromOCILinuxIOPriority`, `(*LinuxIOPriority).ToOCI`, `FromOCIIOPriorityClass`, `(IOPrioClass).ToOCI`.
- **Dependencies/integration:** Uses generated enum name/value maps and OCI `LinuxIOPriority`.
- **Risks/study notes:** Unknown enum strings map to zero value via map lookup; zero maps back to empty OCI class string.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/linux-scheduler.go`
- **Purpose:** OCI↔NRI conversion for Linux scheduler policy/flags and scheduler struct.
- **Important symbols/config:** `FromOCILinuxScheduler`, `(*LinuxScheduler).ToOCI`, policy/flag converter helpers.
- **Dependencies/integration:** Uses generated enum maps and OCI scheduler structs.
- **Risks/study notes:** `SCHED_NONE` returns `nil` scheduler in `ToOCI`, acting as “unset”; unknown enum strings collapse to zero value.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/memorypolicy.go`
- **Purpose:** OCI↔NRI conversion for Linux memory policy (`MPOL_*` mode/flags).
- **Important symbols/config:** `FromOCILinuxMemoryPolicy`, `(*LinuxMemoryPolicy).ToOCI`, mode/flag converter helpers.
- **Dependencies/integration:** Uses enum name/value maps; consumed by container adjustment resource policy path.
- **Risks/study notes:** Same unknown-enum-to-zero behavior; callers should validate policy strings from external sources.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/mount.go`
- **Purpose:** Mount conversion/comparison utilities and SELinux relabel pseudo-option constant.
- **Important symbols/config:** `SELinuxRelabel`, `FromOCIMounts`, `(*Mount).ToOCI`, `(*Mount).Cmp`, `IsMarkedForRemoval`.
- **Dependencies/integration:** Used in create-time mount adjustments and OCI spec translation.
- **Risks/study notes:** `Cmp` allocates option slices but never copies source options before sorting, so option-content comparison is effectively broken (length-only behavior).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/namespace.go`
- **Purpose:** Namespace conversion/removal-marker helper.
- **Important symbols/config:** `FromOCILinuxNamespaces`, `(*LinuxNamespace).IsMarkedForRemoval`.
- **Dependencies/integration:** Used by Linux namespace adjustments and OCI translation.
- **Risks/study notes:** Lightweight; type field string is key for ownership/removal semantics.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/net-device.go`
- **Purpose:** OCI↔NRI conversion for network-device map entries.
- **Important symbols/config:** `FromOCILinuxNetDevice(s)`, `(*LinuxNetDevice).ToOCI`, `ToOCILinuxNetDevices`.
- **Dependencies/integration:** Supports `LinuxContainer.net_devices` mapping in adjustments/container metadata.
- **Risks/study notes:** Conversion is currently name-only; any future OCI net-device fields would require extension.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/optional.go`
- **Purpose:** Constructors/getters for proto “optional wrapper messages” (`OptionalInt64`, `OptionalBool`, etc.).
- **Important symbols/config:** `String`, `RepeatedString`, `Int/Int32/Int64`, `UInt32/UInt64`, `Bool`, `FileMode`, and corresponding `Get` methods.
- **Dependencies/integration:** Heavily used across setters/converters to represent optionality without native proto3 presence.
- **Risks/study notes:** API is type-switch/interface-based and silently returns `nil` on unsupported input types; file includes FIXME noting this design debt.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/owners.go`
- **Purpose:** Core ownership/conflict engine for multi-plugin field mutations.
- **Important symbols/config:** `OwningPlugins`/`FieldOwners` constructors, `IsSimpleConflict`/`IsCompoundConflict`, claim/clear helpers, manual hooks/RDT helpers, `Conflict` message formatting.
- **Dependencies/integration:** Operates on proto ownership messages and `Field` enum keys; consumed by runtime adaptation code before applying adjustments.
- **Risks/study notes:** Explicitly not goroutine-safe; conflict resolution uses removal-marker convention (`-plugin`) to allow “remove then set” ownership transfer patterns.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/owners_generated.go`
- **Purpose:** Generated per-field ownership API (claim/query/clear) for all adjustable fields.
- **Important symbols/config:** Repeated pattern: `ClaimX`, `XOwner`, `ClearX` on both `OwningPlugins` and `FieldOwners`; keyed by `Field_*`.
- **Dependencies/integration:** Builds on primitives in `owners.go`; gives runtime code typed ownership operations instead of raw map key handling.
- **Risks/study notes:** Large generated surface can drift only if proto/field generator is inconsistent; behavior inherits non-thread-safety and marker semantics from base file.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/plugin.go`
- **Purpose:** Plugin identity/socket constants and plugin name/index validation/parsing utilities.
- **Important symbols/config:** `DefaultSocketPath`, `PluginSocketEnvVar`, `PluginNameEnvVar`, `PluginIdxEnvVar`, `ParsePluginName`, `CheckPluginIndex`, `CheckPluginName`.
- **Dependencies/integration:** Used by plugin discovery/launch paths outside this package.
- **Risks/study notes:** Index format is strict 2-digit decimal; name validator intentionally restricts charset to `[a-zA-Z0-9_.+-]`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/resources.go`
- **Purpose:** Main OCI↔NRI Linux resource translation plus deep-copy helpers for resources/RDT.
- **Important symbols/config:** Build tag `!tinygo.wasm`; `FromOCILinuxResources`, `(*LinuxResources).ToOCI`, `(*LinuxResources).Copy`, `(*LinuxRdt).Copy`, `UnlimitedPidsLimit = -1`.
- **Dependencies/integration:** Central bridge for container update/adjustment resource paths and OCI runtime spec.
- **Risks/study notes:** Uses deprecated OCI kernel-memory field intentionally; pointer optional conversions are dense and error-prone if wrappers change.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/seccomp.go`
- **Purpose:** OCI↔NRI seccomp conversion helpers for policy/syscalls/args.
- **Important symbols/config:** `FromOCILinuxSeccomp`, `FromOCILinuxSyscalls`, `FromOCILinuxSeccompArgs`, `ToOCILinuxSyscalls`, `ToOCILinuxSeccompArgs`.
- **Dependencies/integration:** Supports `LinuxContainer.seccomp_policy` and adjustment setters.
- **Risks/study notes:** `FromOCILinuxSeccomp` dereferences `o` without nil guard; callers must ensure non-nil input.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/strip.go`
- **Purpose:** Generated semantic-normalization helpers to strip empty/nil-equivalent fields for reliable comparisons.
- **Important symbols/config:** `Strip()` methods across major messages (`Hooks`, `LinuxResources`, `ContainerAdjustment`, `ContainerUpdate`, etc.).
- **Dependencies/integration:** Used in tests/comparison workflows (not transport) to avoid false diffs due to empty slices/maps/nested structs.
- **Risks/study notes:** Methods mutate receiver in place; callers needing original object must copy first.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/timeouts.go`
- **Purpose:** Default timeout constants for plugin registration and request handling.
- **Important symbols/config:** `DefaultPluginRegistrationTimeout = 5s`, `DefaultPluginRequestTimeout = 2s`.
- **Dependencies/integration:** Baseline config values for runtime/plugin control plane behavior.
- **Risks/study notes:** Hardcoded defaults may be too small for slow plugins/environments unless overridden.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/update.go`
- **Purpose:** Fluent mutators for `ContainerUpdate` (post-create updates to existing containers) plus nested init helpers.
- **Important symbols/config:** `SetContainerId`, many `SetLinux*` resource setters, `AddLinuxHugepageLimit`, `AddLinuxUnified`, `SetIgnoreFailure`.
- **Dependencies/integration:** Mirrors resource subset of `adjustment.go`; used in `UpdateContainer`/`StopContainer` plugin responses and unsolicited runtime updates.
- **Risks/study notes:** Like adjustment setters, relies on optional wrapper constructors and lazy init; limited to update-allowed fields (not full create-time adjustment surface).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/validate.go`
- **Purpose:** Helpers for building and interpreting `ValidateContainerAdjustment` request/response payloads.
- **Important symbols/config:** `AddPlugin`, `AddResponse`, `AddOwners`, `ValidationResult`, `GetPluginMap`.
- **Dependencies/integration:** Used in validation hook flow where plugins can reject pending adjustments.
- **Risks/study notes:** `GetPluginMap` stores two keys per plugin (`name` and `index-name`); name key can overwrite entries when duplicate plugin names exist.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/api/version.go`
- **Purpose:** Infer NRI module version from runtime name/version using static compatibility maps.
- **Important symbols/config:** `InferVersionFromRuntime`, aliases `UnknownVersion`/`DevelVersion`, large `runtimeVersionMap` for `containerd` and `cri-o`.
- **Dependencies/integration:** Uses `github.com/containerd/nri/pkg/version` helper (`FindClosestMatch`) and Go `maps/slices`.
- **Risks/study notes:** Static table can go stale quickly; closest-match behavior may hide unknown exact versions if mapping lags behind runtime releases.

