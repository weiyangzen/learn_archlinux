# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/allocator/networkallocator/networkallocator.go

Source group: `group-033796-130f0f091ef5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `inert.go` (networkallocator inert provider)

- **Purpose**: Provides a “no network support” implementation of both `Provider` and `NetworkAllocator`. It is a safe fallback when networking allocation is unavailable.
- **Important symbols / behavior**:
  - `InertProvider` implements `Provider`.
  - `NewAllocator(*Config)` returns `Inert{}`.
  - `PredefinedNetworks()` returns `nil`; `SetDefaultVXLANUDPPort` is a no-op.
  - Driver validation methods (`ValidateIPAMDriver`, `ValidateIngressNetworkDriver`, `ValidateNetworkDriver`) accept only `nil` driver and otherwise return gRPC `InvalidArgument`.
  - `Inert` implements `NetworkAllocator`.
  - `errUnavailable = "network support is unavailable"` is the core failure signal.
  - Allocation rules:
    - `Allocate(network)` succeeds only for ingress networks (`n.Spec.Ingress == true`), fails otherwise.
    - `AllocateService`/`AllocateTask` succeed only when no network attachments are requested.
    - `AllocateAttachment` always fails.
    - All `Deallocate*` methods are successful no-ops.
    - `Is*Allocated` methods are defined by replaying corresponding `Allocate*` logic (except attachments always `false`).
- **Dependencies**:
  - SwarmKit API types: `api.Network`, `api.Service`, `api.Task`, `api.Node`, `api.NetworkAttachment`, `api.Driver`.
  - gRPC status/codes for structured validation errors.
- **Integration role**:
  - Allows manager/allocator code to run with a valid allocator object even when real network backends are disabled or absent.
  - Encodes policy that ingress may be tolerated while general network resource allocation is rejected.
- **Risks / edge cases**:
  - `ValidateNetworkDriver` error text says “ingress network drivers are unavailable” (likely copy/paste mismatch).
  - `Allocate` checks only `Spec.Ingress`; legacy-ingress detection (`IsIngressNetwork`) is not used here, so behavior may differ for legacy-labeled ingress networks.
  - `Is*Allocated` depends on current allocation predicates, so any future side effects in `Allocate*` would make this pattern unsafe.
- **Study notes**:
  - Treat this file as the semantic baseline for “networking off” mode.
  - Compare caller expectations around ingress and legacy ingress handling with `networkallocator.go` helpers.

---

### `networkallocator.go` (interfaces, config, and ingress helpers)

- **Purpose**: Defines the core network allocation contracts, provider contracts, config shape, and utility predicates used by Swarm manager allocation logic.
- **Important symbols / configuration**:
  - `PredefinedLabel = "com.docker.swarm.predefined"` marks internally managed predefined swarm networks.
  - `PredefinedNetworkData` carries minimal info (`Name`, `Driver`) for store creation.
  - `ServiceAllocationOpts` + `OnInit` functional option support initialization-specific behavior in `IsServiceAllocated`.
  - `NetworkAllocator` interface defines full lifecycle checks/ops for networks, services, tasks, and node attachments.
  - `OnGetNetworker` optional extension point to mutate `GetNetwork/ListNetworks` API response objects at read time (non-persistent, concurrency-safe requirement documented).
  - `Config` contains cluster networking settings:
    - `DefaultAddrPool []string`
    - `SubnetSize uint32`
    - `VXLANUDPPort uint32`
  - `DriverValidator` and `Provider` define pluggable backend capabilities.
  - `IsIngressNetwork` supports both modern ingress flag and legacy label+name fallback.
  - `IsIngressNetworkNeeded` infers routing-mesh requirement from service published ports with `PublishModeIngress`.
- **Dependencies**:
  - `context.Context` for API response hook.
  - SwarmKit `api` package for all model types and publish mode constants.
- **Integration role**:
  - Central abstraction boundary between allocator orchestrator and concrete network backends.
  - Enables multiple provider implementations (including inert mode) while preserving uniform manager behavior.
  - Helper predicates encode ingress compatibility and implicit ingress attachment triggers.
- **Risks / edge cases**:
  - `OnGetNetwork` may run concurrently; implementations must avoid unsafe shared mutable state.
  - `IsIngressNetwork` relies on exact legacy label/name values; mismatched metadata could bypass legacy detection.
  - `IsIngressNetworkNeeded` checks only endpoint ports publish mode; services with unusual/indirect ingress requirements are outside this heuristic.
- **Study notes**:
  - This file is the contract reference; validate any allocator implementation against every interface method and documented semantics.
  - Pair with provider implementations (like `inert.go`) to understand real behavior under each backend mode.

