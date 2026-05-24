## `types.pb.go` (chunk `524288-707235`) — Unmarshal layer for SwarmKit API types

### Purpose
This chunk is generated Protobuf decode code (`Unmarshal([]byte) error`) for many SwarmKit API structs in vendored `moby/swarmkit/v2/api`.  
Its job is to parse wire-format bytes into in-memory Go structs for cluster/network/security/scheduling/storage-related objects.

### Important symbols and configuration
- Repeated pattern across all methods:
  - Decode field tag/wire type
  - Type-check (`wrong wireType` errors)
  - Parse scalar/string/bytes/message/map fields
  - Skip unknown fields via `skipTypes`
- Core helpers/constants:
  - `skipTypes(dAtA []byte) (n int, err error)` for forward-compatible unknown-field skipping
  - `ErrInvalidLengthTypes`, `ErrIntOverflowTypes`, `ErrUnexpectedEndOfGroupTypes`
- Notable decoded domains in this chunk:
  - Networking/IPAM: `NetworkAttachmentConfig`, `IPAMConfig`, `PortConfig`, `IPAMOptions`
  - CA/cert lifecycle: `ExternalCA`, `CAConfig`, `RootCA`, `Certificate`, `RootRotation`, `IssuanceStatus`
  - Scheduler/orchestrator: `OrchestrationConfig`, `Placement`, `PlacementPreference`, `SpreadOver`, `RaftConfig`, `DispatcherConfig`
  - Security/privileges: `Privileges` and nested credential/SELinux/seccomp/apparmor variants
  - Secrets/config targets: `SecretReference`, `ConfigReference`, `FileTarget`, `RuntimeTarget`
  - Volumes/CSI-style shapes: `VolumeInfo`, `VolumeAssignment`, `VolumeCapability`, `Topology`, `TopologyRequirement`, etc.
- Oneof handling appears as assignment to wrapper fields (e.g. `m.Target = &ConfigReference_File{...}`, `m.Preference = &PlacementPreference_Spread{...}`).

### Dependencies observed
- Standard library: `fmt`, `io`, `os` (e.g., `os.FileMode` in `FileTarget.Mode`)
- Protobuf time/duration message types via `types.Duration` and `types.Timestamp` (package alias `types` in this file context)
- Internal cross-message recursion between API structs (e.g., `Driver.Unmarshal`, `Topology.Unmarshal`, `VolumeAccessMode.Unmarshal`).

### Integration role
This is the binary compatibility boundary between stored/transmitted protobuf payloads and SwarmKit runtime objects.  
Any API object entering via RPC/store snapshots/logs must survive these decode paths, so this code is central to:
- backward/forward compatibility (unknown field skip),
- correctness of control-plane config state,
- robustness against malformed or truncated payloads.

### Risks and edge cases
- Generated file: manual edits are fragile and likely overwritten on regen.
- Map decode behavior: if duplicate keys appear, last decoded value wins.
- Partial struct mutation before error return: caller can observe partially populated objects on decode failure.
- Allocation pressure from repeated string/bytes appends and map creation on large payloads.
- Strict wire-type checks can fail hard if producer/consumer schema drift is incompatible.
- `skipTypes` depth logic is critical for unknown groups; malformed input can trigger EOF/overflow paths.

### Study notes
- Read alongside the source `.proto` to map field numbers and oneof semantics clearly.
- If debugging wire issues, start from:
  1. field number/wire type mismatch errors,
  2. map-entry inner loops,
  3. `skipTypes` behavior for unknown fields.
- For behavior changes, prefer proto/schema-level change and regeneration over direct edits in this file.
