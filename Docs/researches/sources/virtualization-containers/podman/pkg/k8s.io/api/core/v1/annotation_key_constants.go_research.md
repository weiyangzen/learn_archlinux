# Research: sources/virtualization-containers/podman/pkg/k8s.io/api/core/v1/annotation_key_constants.go

Source group: `group-034722-59bb00a3c23a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/k8s.io/api/core/v1/annotation_key_constants.go`

- **Purpose**: Centralizes Kubernetes core/v1 annotation key strings and related profile-name tokens so controllers, kubelet, kubectl, and API clients use consistent keys.
- **Important symbols/configuration**:
  - Scheduling/node behavior annotations: `TolerationsAnnotationKey`, `TaintsAnnotationKey`, `PreferAvoidPodsAnnotationKey`, `ObjectTTLAnnotationKey`.
  - Security-profile annotations and tokens: seccomp/app-armor keys and values (`Seccomp*`, `AppArmorBeta*`), many marked deprecated in favor of structured `securityContext.seccompProfile`.
  - Apply/CLI metadata: `LastAppliedConfigAnnotation` (`kubectl.kubernetes.io/last-applied-configuration`).
  - Service/endpoints behavior: `AnnotationLoadBalancerSourceRangesKey`, `AnnotationTopologyAwareHints`, `EndpointsLastChangeTriggerTime`, `EndpointsOverCapacity`.
  - Storage migration and lifecycle: `MigratedPluginsAnnotationKey`, `PodDeletionCost`.
- **Dependencies**: No imports; pure constant definitions in `v1` package. Semantically depends on broader Kubernetes API/controller behavior and feature gates.
- **Integration role**: Acts as shared vocabulary across producers/consumers of object annotations in this vendored Podman Kubernetes API surface; prevents string drift and typo bugs in higher-level logic.
- **Risks**:
  - Many keys are `alpha`/`beta`/deprecated; downstream code relying on them may be legacy-sensitive.
  - Comments indicate cross-file consistency requirement (“should be consistent with pkg/api/annotation_key_constants.go”); divergence risk during vendoring/upgrades.
  - Annotation values are often free-form strings/JSON, so runtime validation happens outside this file.
- **Study notes**:
  - Distinguish key constants from value constants (`runtime/default`, `unconfined`, `localhost/`).
  - Track which annotations are compatibility shims versus actively preferred API fields.
  - Useful map for understanding historical Kubernetes feature transitions from annotations to typed fields.

### `sources/virtualization-containers/podman/pkg/k8s.io/api/core/v1/resource.go`

- **Purpose**: Adds convenience helpers on `ResourceName`/`ResourceList` for common resource lookups with default quantity formats.
- **Important symbols/configuration**:
  - `ResourceName.String()` returns underlying string.
  - Shortcut getters: `Cpu()`, `Memory()`, `Storage()`, `Pods()`, `StorageEphemeral()`.
  - Core helper: `Name(name, defaultFormat)` returns existing quantity or a zero quantity with specified `resource.Format` (`DecimalSI` or `BinarySI`).
- **Dependencies**:
  - Imports `go.podman.io/podman/v6/pkg/k8s.io/apimachinery/pkg/api/resource` for `Quantity` and format enums.
  - Relies on `ResourceList` being a map-like type from Kubernetes core/v1 definitions.
- **Integration role**: Normalizes resource access semantics for callers in scheduling/admission/runtime code paths, reducing repeated map checks and keeping display/serialization format defaults consistent.
- **Risks**:
  - `Name()` returns pointer to a copy (`val`) when key exists; mutating returned quantity does not update the map entry unless caller writes back explicitly.
  - `*ResourceList` nil receiver would panic on `(*rl)[name]`; callers must provide non-nil receiver.
  - Missing key returns zero-valued quantity (not `nil`), which can mask “unset vs explicitly zero” unless caller checks map membership separately.
- **Study notes**:
  - Understand Go map value-copy semantics here; this is a common subtlety.
  - `DecimalSI` vs `BinarySI` defaults encode domain expectations (CPU decimal; memory/storage binary).

