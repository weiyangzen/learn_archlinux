# Research: sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go/chunk-2c1a6d7b2733-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go/chunk-2c1a6d7b2733-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go/chunk-2c1a6d7b2733-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go/chunk-2c1a6d7b2733-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go/chunk-2c1a6d7b2733-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go/chunk-2c1a6d7b2733-00006-of-00007_research.md` |
| 7 | 1572864-1661100 | `Docs/researches/chunks/sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go/chunk-2c1a6d7b2733-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-2c1a6d7b2733-00001-of-00007`

## `sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go` (chunk 1/7, bytes 0-262144)

### Purpose
Auto-generated protobuf serialization layer (`protoc-gen-gogo`) for Kubernetes `core/v1` API types. This chunk is dominated by `Reset`, `Marshal`, `MarshalTo`, and `MarshalToSizedBuffer` methods for many objects (`Pod*`, `Container*`, `Node*`, `PersistentVolume*`, etc.).

### Important symbols and patterns
- `Reset()` methods: zero each struct to default state.
- `Marshal()` pattern: `size := m.Size()` -> allocate -> `MarshalToSizedBuffer`.
- `MarshalToSizedBuffer`: reverse-write encoder (starts at end of buffer, decrements index), typical gogo/protobuf optimization.
- `encodeVarintGenerated(...)`: core helper used to emit protobuf varints/tags.
- Deterministic map encoding: map keys copied, `sort.Strings(...)`, then serialized in reverse loop.
- Optional fields handled via pointer nil checks; booleans serialized as `0/1`.
- Repeated fields serialized in reverse index order to match reverse-write buffer strategy.
- High field numbers in newer APIs appear as multi-byte tags (for recently added `PodSpec`, `PodStatus`, container restart-policy extensions, etc.).

### Dependencies
- Standard: `fmt`, `io`, `sort`, `math/bits`, `reflect`, `strings`.
- Kubernetes/apimachinery: `resource.Quantity`, `metav1`, `runtime`, `types`.
- Depends on generated helpers/types elsewhere in same file (`Size`, unmarshal helpers, error vars), not fully shown in this chunk.

### Integration role
- This is vendored infrastructure code, not business logic.
- It underpins protobuf wire compatibility for Kubernetes core API objects used through `apimachinery/runtime` serialization paths.
- In this repo context (containerd vendored tree), it supports interoperability with Kubernetes object formats expected by upstream libraries/components.

### Risks and maintenance concerns
- **Do not edit manually**: regeneration will overwrite changes.
- Version drift risk: vendored `core/v1` protobuf code must stay aligned with matching `generated.proto` and related k8s libs.
- Wire-compat risk if mixed with mismatched package versions (field/tag/schema skew).
- Performance tradeoff: deterministic map sorting adds CPU cost but improves stable output.
- Large generated file increases review noise and can hide meaningful upstream diffs.
- Chunk ends mid-function (`ResourceHealth` marshal), so full encode/decode flow is not visible here.

### Study notes
- Learn the gogo pattern once: it repeats across all types.
- For debugging serialization issues, inspect:
  1. `MarshalToSizedBuffer` field order/tags,
  2. map-key sorting blocks,
  3. pointer nil guards for optional fields,
  4. corresponding `Size()` and (in later chunks) unmarshal logic.
- Focus on representative complex structs (`PodSpec`, `PodStatus`, `NodeStatus`, `PersistentVolumeSpec`) to understand newer field evolution and compatibility behavior.

### Chunk 2: `chunk-2c1a6d7b2733-00002-of-00007`

## CHUNK Notes: `sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go` (bytes `262144-524288`)

- **Purpose:** This segment is generated protobuf support code for Kubernetes `core/v1` types, mainly `Marshal*`, `Size()`, and `String()` methods.
- **Scope in this chunk:** Covers many API objects around quotas/resources, secrets, services, storage/volumes, pod/node internals, and related selectors/conditions (`ResourceQuota*`, `Secret*`, `Service*`, `Volume*`, `Pod*`, `Node*`, etc.).

- **Important symbols/patterns:**
- `Marshal()`, `MarshalTo()`, `MarshalToSizedBuffer()` pattern per type.
- `MarshalToSizedBuffer` writes fields in reverse order from the end of a preallocated buffer.
- `encodeVarintGenerated`, `sovGenerated`, `sozGenerated` are core varint helpers.
- `Size()` mirrors wire layout and drives exact preallocation before marshal.
- Map serialization sorts keys (`sort.Strings`) before emitting entries, giving deterministic map field order.
- Optional fields are pointer-checked (`nil` guards), booleans encoded as single-byte `0/1`.
- High protobuf field numbers appear as multi-byte tags (e.g., in `ServiceSpec`, `VolumeSource`).
- `String()` methods generate debug-style textual dumps and often normalize map/repeated output ordering.

- **Dependencies visible in codegen output:**
- Standard libs: `sort`, `strings`, `fmt`, `math/bits`.
- Cross-type calls to nested generated methods (`ObjectMeta`, `ListMeta`, `LabelSelector`, `resource.Quantity`, `intstr.IntOrString`, etc.) indicate tight coupling to other generated/model files in `k8s.io/api` and `k8s.io/apimachinery`.

- **Integration role:**
- This code is the wire-format backbone for Kubernetes object transport/storage paths in systems that rely on these generated protobuf methods.
- In this repo context (`containerd` vendored Kubernetes API), it supports compatibility and fast serialization for embedded Kubernetes object handling.

- **Risks/maintenance concerns:**
- Generated file: manual edits are brittle and will be overwritten by regeneration.
- Deterministic map encoding incurs per-call key-slice allocations and sort cost.
- Large object graphs (`PodSpec`, `NodeStatus`, `VolumeSource`, `ServiceSpec`) can create CPU/alloc pressure under heavy marshal frequency.
- `String()` methods can expose full object contents in logs; treat carefully for sensitive objects (especially secret-like payloads).
- This chunk begins/ends mid-function boundaries, so full behavior (especially surrounding methods) should be validated against adjacent chunks.

- **Study notes:**
- Learn one representative type deeply (`ServiceSpec` or `PodSpec`) to understand how tags, optionals, repeated fields, and maps map to wire format.
- Compare `Size()` and `MarshalToSizedBuffer()` for the same type; they are intentionally symmetrical.
- Treat this file as generated implementation detail; source-of-truth API shape is in the corresponding Go type definitions / proto schema, not here.

### Chunk 3: `chunk-2c1a6d7b2733-00003-of-00007`

### `sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go` (chunk `2c1a6d7b2733-00003-of-00007`)

**Purpose**
- Generated protobuf support code for Kubernetes `core/v1` API types.
- This chunk is mostly:
  - `String()` formatters for many core objects (Pod/Service/Secret/Volume/Quota/etc.).
  - `Unmarshal([]byte)` implementations for protobuf wire decoding of those objects.

**Important symbols / configuration surfaced in this chunk**
- `valueToStringGenerated(v interface{})`: helper for pointer-value formatting in generated `String()` output.
- Deterministic map formatting in `String()` via `sort.Strings(...)` (for stable debug output).
- Repeated `Unmarshal` decode pattern:
  - varint wire/tag decode loops.
  - strict wire-type checks per field.
  - bounds checks (`ErrInvalidLengthGenerated`, `io.ErrUnexpectedEOF`, `ErrIntOverflowGenerated`).
  - unknown-field skipping via `skipGenerated(...)`.
- Types heavily covered here include:
  - Pod family: `PodSpec`, `PodStatus`, `Container`, `ContainerStatus`, probes, affinity, security contexts.
  - Storage/volume family: `VolumeSource`, CSI, Ceph, Cinder, AzureDisk/AzureFile, projected/config/secret/downward API volumes.
  - Service/account/config family: `ServiceSpec/Status`, `ServiceAccount`, `ConfigMap`, `Secret`.

**Dependencies**
- Standard libs: `fmt`, `strings`, `sort`, `reflect`, `io`.
- K8s/apimachinery types referenced in fields and decoding:
  - `v1.ObjectMeta`, `v1.ListMeta`, `v1.LabelSelector`, `resource.Quantity`, `types.UID`, `intstr.IntOrString`, etc.
- Internal generated helpers/constants in this file: `skipGenerated`, `Err*Generated`.

**Integration role**
- Sits in vendored Kubernetes API inside containerd tree; this is the low-level serialization/deserialization layer for `core/v1` objects when protobuf is used.
- Supports transport/storage paths where Kubernetes objects move in compact wire format, and also debugging/logging via generated `String()` methods.

**Risks / caveats**
- Generated file: manual edits are brittle and will be overwritten.
- Large and repetitive decode logic is error-prone to audit; correctness depends on generator + schema alignment.
- Unknown fields are skipped (forward-compat behavior), which can hide semantic mismatches during upgrades.
- `String()` methods may expose sensitive payloads (`Secret` data, annotations) if logged carelessly.
- Performance/alloc overhead from many temporary strings/maps in `String()`; primarily debug-facing but still relevant if overused.

**Study notes**
- Treat as generated artifact; inspect/edit source `.proto` / API type definitions instead.
- For behavior changes, verify corresponding upstream `k8s.io/api/core/v1` version and regeneration pipeline.
- This chunk includes newer API surface (for example `PodCertificateProjection`, `ClusterTrustBundleProjection`, container restart rule structs), useful for identifying Kubernetes feature level in this vendor snapshot.
- Chunk ends mid-`DownwardAPIVolumeSource.Unmarshal`; full function context is in later chunk(s).

### Chunk 4: `chunk-2c1a6d7b2733-00004-of-00007`

## `sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go` (chunk `2c1a6d7b2733-00004-of-00007`)

### Purpose
This chunk is generated protobuf decode logic (`Unmarshal`) for many `core/v1` API structs. It converts wire-format bytes into Go structs used by Kubernetes core resources.

### Important symbols / structure
- Repeated pattern in every decoder:
  - Read tag+wire (`wire`, `fieldNum`, `wireType`)
  - Switch by field number
  - Decode scalar/string/message/map/repeated fields
  - Unknown field fallback via `skipGenerated`
- Safety/error guards used throughout:
  - `ErrIntOverflowGenerated`
  - `ErrInvalidLengthGenerated`
  - `io.ErrUnexpectedEOF`
  - Wire-type mismatch errors (`wrong wireType`)
- Common decode conventions:
  - Optional fields become pointers (`*string`, `*int32`, etc.)
  - Repeated fields use `append(...)`
  - Nested messages allocate when nil then `Unmarshal(...)`
  - Maps decode as entry submessages (`key`/`value` pairs), e.g. `Options`, `ResourceList`-like maps

### Main API areas visible in this chunk
- Pod/container config: `EnvVar`, `EnvFromSource`, `EnvVarSource`, `EphemeralContainer`, `Lifecycle`, probes/actions (`ExecAction`, `HTTPGetAction`, `GRPCAction`)
- Service/networking: `EndpointAddress`, `EndpointPort`, `EndpointSubset`, `Endpoints*`, `LoadBalancer*`, `HostAlias`, `HostIP`
- Storage/volumes: `EmptyDir`, `EphemeralVolumeSource`, `FC`, `Flex*`, `Glusterfs*`, `GCEPersistentDisk`, `HostPath`, `ISCSI*`, `NFS`, `LocalVolumeSource`, `ImageVolume*`, `KeyToPath`, `FileKeySelector`
- Policy/resources: `LimitRange*` with `resource.Quantity` maps
- Cluster objects/status: `Event*`, `Namespace*`, `Node*` (including runtime handler/features, allocatable claim status), generic `List` with `runtime.RawExtension`

### Dependencies and coupling
- Depends on many sibling `core/v1` types’ `Unmarshal` methods.
- External package types decoded here include:
  - `resource.Quantity`
  - `runtime.RawExtension`
- Strongly coupled to generated protobuf schema field numbers and types.

### Integration role
This is part of the vendored Kubernetes API serialization layer inside containerd’s source tree; it enables fast protobuf deserialization of core API objects when these types are exchanged in protobuf form.

### Risks / maintenance notes
- Generated file: manual edits are fragile and will be overwritten on regen/vendor updates.
- Schema drift risk: any field-number/type mismatch across versions breaks decode.
- Large attack surface for malformed input, but guarded heavily by bounds/overflow/wire checks.
- Repeated/map decoding can allocate heavily on large inputs (potential memory pressure).

### Study notes
- Learn one `Unmarshal` and you can read most of the file: it is template-generated.
- Focus on advanced cases:
  - packed repeated varints (`LinuxContainerUser.SupplementalGroups`)
  - map entry decode loops (`LimitRangeItem`, `Flex*Options`, `NodeAllocatableResourceClaimStatus.Resources`)
  - optional pointer semantics and nil-initialization behavior.

### Chunk 5: `chunk-2c1a6d7b2733-00005-of-00007`

### CHUNK: `sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go` (bytes `1048576-1310720`)

- **Purpose**
  - Auto-generated protobuf deserialization (`Unmarshal`) code for many Kubernetes Core/V1 API structs in the vendored `k8s.io/api` package.
  - This chunk is focused on decoding `Node*`, `PersistentVolume*`/`PersistentVolumeClaim*`, and large parts of `Pod*` objects from wire-format bytes.

- **Important symbols and patterns**
  - Repeated per-type method shape: `func (m *Type) Unmarshal(dAtA []byte) error`.
  - Core parse machinery: varint wire header decode (`fieldNum`, `wireType`), `switch fieldNum`, strict wire-type checks.
  - Safety/error guards used everywhere: `ErrIntOverflowGenerated`, `ErrInvalidLengthGenerated`, `io.ErrUnexpectedEOF`.
  - Forward-compat handling: unknown fields are skipped via `skipGenerated(...)`.
  - Repeated/map fields decoded manually, including:
  - `ResourceList` maps (`map[ResourceName]resource.Quantity`) in `NodeStatus`, `PersistentVolumeSpec`, `PersistentVolumeClaimStatus`, `PodSpec.Overhead`.
  - string maps in `PodSpec.NodeSelector`, `PodCertificateProjection.UserAnnotations`.
  - packed repeated numeric decoding example: `PodPortForwardOptions.Ports`, `PodSecurityContext.SupplementalGroups`.
  - Optional fields represented as pointers are allocated on demand (`if m.X == nil { m.X = &Type{} }`), e.g. `NodeSpec.ConfigSource`, `PodSpec.Affinity`, `PodStatus.StartTime`.

- **Key types touched in this chunk**
  - Scheduling/placement: `NodeSelector`, `NodeSelectorTerm`, `NodeSelectorRequirement`, `PodAffinity`, `PodAntiAffinity`, `PodAffinityTerm`, `PodSchedulingGate`, `PodSchedulingGroup`.
  - Node surfaces: `NodeSpec`, `NodeStatus`, `NodeSystemInfo`, `NodeSwapStatus`.
  - Storage surfaces: `PersistentVolume*`, `PersistentVolumeClaim*`, `PersistentVolumeSource` (many backend-specific volume sources), `PhotonPersistentDiskVolumeSource`.
  - Pod surfaces: `Pod`, `PodSpec` (large field coverage), `PodStatus` (partial in this chunk), `PodExecOptions`, `PodAttachOptions`, `PodLogOptions`, `PodDNSConfig`, `PodSecurityContext`, resource-claim related structs.

- **Dependencies visible from code**
  - Standard library: `fmt`, `io`.
  - Kubernetes/apimachinery types: `v1.Time`, `v1.LabelSelector`, `v1.OwnerReference`, `k8s_io_apimachinery_pkg_types.UID`.
  - Quantity math/parsing: `resource.Quantity` (from `apimachinery/pkg/api/resource`).
  - Local generated helpers: `skipGenerated`, generated error vars/constants.

- **Integration role**
  - Acts as the wire decode layer between protobuf-encoded Kubernetes API payloads and in-memory Go structs used by higher-level logic.
  - Because this is under containerd’s vendored Kubernetes API tree, it supports compatibility with Kubernetes object transport/serialization paths used by components that import these API definitions.

- **Risks / caveats**
  - Generated file: manual edits are fragile and will be overwritten on regeneration.
  - Correctness depends on exact field numbers/wire types; drift from upstream proto definitions would break decoding.
  - Heavy allocation pressure for large repeated/map fields; malformed or huge inputs can still be expensive despite bounds checks.
  - Chunk ends mid-`PodStatus.Unmarshal` (`QOSClass` case starts), so full behavior for trailing `PodStatus` fields is not visible here.

- **Study notes**
  - Best way to understand schema evolution impact: compare corresponding `.proto`/Go type definitions with these `fieldNum` mappings.
  - Track newly added optional pointer fields in `PodSpec`/PVC status for feature-gate-driven API growth.
  - For debugging decode issues, start from wire-type mismatch errors (`wrong wireType for field X`) and unknown-field skipping behavior.

### Chunk 6: `chunk-2c1a6d7b2733-00006-of-00007`

## `sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go` (chunk `2c1a6d7b2733-00006-of-00007`)

### Purpose
- This chunk is generated protobuf decode code (`Unmarshal`) for many Kubernetes `core/v1` API structs.
- It converts wire-format protobuf bytes into Go structs used by clients/servers (here vendored under containerd).

### Important symbols and configuration
- Repeated decode pattern: read varint tag (`fieldNum`, `wireType`), switch by field, decode primitive/message/map/slice, then advance index.
- Strict wire checks: `wrong wireType` errors per field protect schema correctness.
- Shared guard errors: `ErrIntOverflowGenerated`, `ErrInvalidLengthGenerated`, `io.ErrUnexpectedEOF`.
- Forward compatibility path: unknown tags handled by `skipGenerated`.
- Notable high-impact structs in this chunk:
- `PodStatus` fields include newer scheduling/resource fields (`AllocatedResources`, `Resources`, `NodeAllocatableResourceClaimStatuses`, `ObservedGeneration`).
- `Probe` / `ProbeHandler` decode liveness/readiness/startup actions (`Exec`, `HTTPGet`, `TCPSocket`, `GRPC`).
- `SecurityContext` includes optional pointer fields plus `SeccompProfile`, `AppArmorProfile`, Windows options.
- `Secret` decodes both `Data map[string][]byte` and `StringData map[string]string`, plus `Immutable`.
- `ServiceSpec` includes modern networking knobs (`IPFamilyPolicy`, `ClusterIPs`, `IPFamilies`, `LoadBalancerClass`, `InternalTrafficPolicy`, `TrafficDistribution`).
- Storage source structs covered: Portworx, Quobyte, RBD, ScaleIO, StorageOS.
- Controller/quota structs covered: `ReplicationController*`, `ResourceQuota*`, `ResourceRequirements`, `ScopeSelector`.

### Dependencies
- Standard libs used here: `fmt`, `io`.
- Kubernetes/apimachinery/value types used via nested unmarshals and aliases:
- `resource.Quantity` (resource maps like limits/requests/quota).
- `k8s.io/apimachinery/pkg/types.UID`.
- time/condition/meta objects (`v1.Time`, `v1.Condition`, object/list metadata structs).
- Many sibling `core/v1` structs are recursively decoded (`ObjectMeta`, `PodTemplateSpec`, `ServiceStatus`, etc.).

### Integration role
- This file is part of the vendored API serialization layer; higher-level containerd/Kubernetes integration depends on it for decoding API objects from protobuf streams (list/watch responses, object transport, internal caching paths).
- The chunk shows schema evolution support: optional pointers, map fields, and unknown field skipping allow mixed-version interop.

### Risks
- Generated file risk: manual edits are brittle and will be overwritten by regen.
- Large/untrusted payload risk: repeated appends/map allocations can cause memory pressure despite overflow/EOF checks.
- Semantic risk with duplicate map keys: last decoded value wins silently.
- Optional pointer fields (`*bool`, `*int64`, etc.) preserve “unset vs zero”; misuse in callers can cause behavior bugs.
- Secret payload handling includes raw byte copies into memory; accidental logging in callers is a security risk.

### Study notes
- Treat this as machine-generated codec logic; debug by mapping field numbers back to `.proto`/API struct definitions.
- Focus review on business structs (`ServiceSpec`, `SecurityContext`, `PodStatus`, `ResourceRequirements`) rather than decode boilerplate.
- For compatibility issues, inspect `skipGenerated` behavior and newly added fields in these unmarshals first.

### Chunk 7: `chunk-2c1a6d7b2733-00007-of-00007`

### CHUNK Notes — `sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/generated.pb.go` (chunk-2c1a6d7b2733-00007-of-00007)

**Purpose**
- This chunk is generated protobuf decode logic (`Unmarshal`) for several `core/v1` Kubernetes API types.
- It converts wire-format bytes into Go structs, with strict wire-type checks and bounds/overflow guards.

**Important Symbols / Configuration**
- Repeated decode pattern per type:
  - Read varint tag (`fieldNum`, `wireType`)
  - Validate wire type
  - Decode scalar/string/message
  - Fallback unknown fields via `skipGenerated`
- Key `Unmarshal` methods in this chunk:
  - Scheduling/topology: `TopologySelectorLabelRequirement`, `TopologySelectorTerm`, `TopologySpreadConstraint`, `WeightedPodAffinityTerm`
  - Object refs: `TypedLocalObjectReference`, `TypedObjectReference`
  - Storage/volume: `Volume`, `VolumeSource`, `VolumeProjection`, `VolumeMount`, `VolumeMountStatus`, `VolumeDevice`, `VolumeNodeAffinity`, `VolumeResourceRequirements`, `VolumeStatus`, `VsphereVirtualDiskVolumeSource`
  - Security: `WindowsSecurityContextOptions`
- Shared helpers/errors:
  - `skipGenerated(dAtA []byte)` handles unknown protobuf fields and group depth tracking.
  - `ErrInvalidLengthGenerated`, `ErrIntOverflowGenerated`, `ErrUnexpectedEndOfGroupGenerated`

**Dependencies**
- Cross-type unmarshaling to nested structs (many pointer fields allocated lazily when nil).
- External package types referenced in decoding:
  - `v1.LabelSelector` (meta/v1)
  - `resource.Quantity` (resource list map values)
- Internal enum/string alias conversions (e.g., `NodeInclusionPolicy`, `RecursiveReadOnlyMode`, `UnsatisfiableConstraintAction`).

**Integration Role**
- Acts as the low-level deserialization layer for vendored Kubernetes `core/v1` objects in containerd’s Kubernetes-related integration paths.
- `VolumeSource` decoding is especially central: it maps many possible volume backends (CSI, projected, secret, configMap, cloud/provider disks, ephemeral/image, etc.) into the union-style struct.

**Risks / Maintenance Concerns**
- Generated/vendor file: manual edits are fragile and likely overwritten by regeneration/vendor updates.
- Schema/version drift risk: field numbers/types must match producer side exactly.
- Unknown fields are skipped (forward compatibility) but can hide semantic mismatches.
- Resource/complexity risk from large or deeply nested payloads is partially mitigated by overflow/length checks, but parsing still scales with input size.

**Study Notes**
- This final chunk is useful for understanding:
  - optional-field pointer semantics (`nil` vs set),
  - repeated/map decoding patterns (`ResourceList` map key/value loop),
  - Kubernetes volume model breadth via `VolumeSource` field fan-out,
  - generic protobuf unknown-field handling via `skipGenerated`.
