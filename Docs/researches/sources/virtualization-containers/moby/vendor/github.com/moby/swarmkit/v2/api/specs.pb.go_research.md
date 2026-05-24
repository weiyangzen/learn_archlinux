# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/specs.pb.go

Source group: `group-033777-f7961dee1aec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/specs.pb.go`

- **Purpose**
  - Generated Go protobuf bindings for SwarmKit `specs.proto` (`docker.swarmkit.v1` API types).
  - Defines core desired-state spec objects used across swarm control-plane APIs: `NodeSpec`, `ServiceSpec`, `TaskSpec`, `ContainerSpec`, `EndpointSpec`, `NetworkSpec`, `ClusterSpec`, `SecretSpec`, `ConfigSpec`, `VolumeSpec`, plus enums and oneof wrappers.
  - Implements serialization stack (`Marshal/Unmarshal/Size/String`), proto registration, and deep-copy helpers.

- **Important symbols / configuration surface**
  - Enums controlling orchestration behavior:
    - `NodeSpec_Membership` (`PENDING`, `ACCEPTED`)
    - `NodeSpec_Availability` (`ACTIVE`, `PAUSE`, `DRAIN`)
    - `EndpointSpec_ResolutionMode` (`VIP`, `DNSRR`)
    - `ContainerSpec_Isolation` (Windows isolation mode)
    - `VolumeSpec_VolumeAvailability` (`ACTIVE`, `PAUSE`, `DRAIN`)
  - Key oneofs:
    - `ServiceSpec.Mode`: replicated/global + job variants.
    - `TaskSpec.Runtime`: container/attachment/generic runtime.
    - `NetworkSpec.ConfigFrom`: network-based config source.
  - Notable compatibility/deprecation markers in fields:
    - `ServiceSpec.Networks` marked deprecated in favor of `TaskSpec.Networks`.
    - `ClusterSpec.AcceptancePolicy` marked deprecated.
    - `ContainerSpec_PullOptions.RegistryAuth` marked TODO/deprecation path.
  - Compile-time gogo proto compatibility check: `proto.GoGoProtoPackageIsVersion3`.

- **Dependencies**
  - `github.com/gogo/protobuf/proto`, `types`, and `sortkeys`.
  - SwarmKit internal deepcopy package: `github.com/moby/swarmkit/v2/api/deepcopy`.
  - Standard libs: `fmt`, `io`, `math`, `math/bits`, `reflect`, `strings`.
  - Depends on many sibling API types defined elsewhere in the same package (e.g., `Annotations`, `Driver`, `Mount`, `PortConfig`, `HealthConfig`).

- **Integration role**
  - This is the wire-format contract layer between manager/agent/API components for swarm desired state.
  - `init()` registers all types/enums/file descriptor with protobuf runtime; enables message transport and persistence.
  - `Copy/CopyFrom` methods are used to clone spec objects safely when reconcilers/controllers mutate desired state.

- **Risks / gotchas**
  - Generated vendored file: direct edits are fragile and will be overwritten by regen/vendor updates.
  - `CopyFrom(src interface{})` uses unchecked type assertions; wrong caller type panics.
  - Oneof assignment in `Unmarshal` overwrites prior variant if multiple variants appear in payload.
  - Non-deterministic map iteration in custom marshal paths can produce unstable byte output unless deterministic path is used.
  - Some generated `String()` methods dereference optional pointers directly (example: `ServiceSpec.Endpoint.String()`), which can panic when nil.

- **Study notes**
  - Treat this file as generated runtime mechanics; semantic schema is easier to understand in `specs.proto`.
  - For behavior changes, update proto/source generator inputs, not this file.
  - When debugging wire issues, focus on:
    - oneof wire tags,
    - deprecated field fallback (`ServiceSpec.Networks` vs `TaskSpec.Networks`),
    - enum zero-values/default omission behavior in marshal logic.

