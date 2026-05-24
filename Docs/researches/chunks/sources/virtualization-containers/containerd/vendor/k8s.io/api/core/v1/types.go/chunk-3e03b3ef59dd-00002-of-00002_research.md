## CHUNK Research Notes: `sources/virtualization-containers/containerd/vendor/k8s.io/api/core/v1/types.go` (bytes 262144-450028)

### Purpose
This chunk defines a large portion of Kubernetes core/v1 API schema types for:
- Pod security/runtime behavior (`PodSecurityContext`, `SecurityContext`, seccomp/AppArmor/SELinux, Windows options)
- Pod lifecycle/status and debug surfaces (`PodStatus`, `EphemeralContainer`, `PodLogOptions`, exec/attach/portforward/proxy options)
- Core workload/network resources (`Pod`, `Service`, `Endpoints`, `ReplicationController`, `Node`, `Namespace`)
- Policy and config resources (`LimitRange`, `ResourceQuota`, `Secret`, `ConfigMap`)
- Cross-object references and eventing (`ObjectReference`, `Event`)

It is schema/contract code (JSON + protobuf tags, generator annotations), not runtime logic.

### Important symbols and configuration
- Security precedence rules are repeated and critical: container-level `SecurityContext` overrides pod-level `PodSecurityContext`.
- Many fields are OS-gated (`spec.os.name` Linux/Windows restrictions) and feature-gated:
  - `SupplementalGroupsPolicy`
  - `SELinuxChangePolicy` / `SELinuxMount`
  - `InPlacePodVerticalScaling` and pod-level resource scaling variants
  - DRA-related gates (`DynamicResourceAllocation`, `DRAExtendedResource`, `DRANodeAllocatableResources`)
  - `PodLogsQuerySplitStreams`, `NodeDeclaredFeatures`
- Strong API-shape metadata via tags:
  - strategic merge behavior (`patchStrategy`, `patchMergeKey`)
  - list semantics (`listType=atomic|map|set`, `listMapKey`)
  - union discriminators (`SeccompProfile`, `AppArmorProfile`)
- Networking/service constants and enums:
  - service types/policies, traffic distribution hints, dual-stack (`IPFamily`, `IPFamilyPolicy`)
  - LB status (`LoadBalancerIngress`, `PortStatus`, `LoadBalancerIPMode`)
- Deprecation markers are explicit:
  - `Endpoints` API deprecated in v1.33+ (favor `EndpointSlice`)
  - `ComponentStatus` deprecated
  - dynamic kubelet config structs deprecated
  - several compatibility aliases kept.

### Dependencies
- Heavy use of Kubernetes machinery types:
  - `metav1` (`TypeMeta`, `ObjectMeta`, `ListMeta`, `Time`, `Condition`, `OwnerReference`)
  - `types.UID`
  - `resource.Quantity`
  - `intstr.IntOrString`
- Depends on API generation ecosystem (`+genclient`, deepcopy/prerelease annotations, protobuf tags), which downstream clients/servers rely on.

### Integration role
- This file is a foundational API contract vendored into containerd’s Kubernetes integration path.
- It drives:
  - API server validation/defaulting expectations
  - client-go generated clients/subresources
  - patch/merge behavior across controllers/operators
  - kubelet/runtime integration points (security, logs/exec, runtime handlers, node status capabilities)

### Risks
- Misinterpreting tag semantics can cause patch corruption or unexpected replace/merge behavior (notably list/map fields).
- Feature-gated fields may be accepted by type definitions but unsupported in cluster/runtime combinations.
- Deprecated fields/APIs remain present for compatibility; using them in new code risks future breakage.
- Security fields with override precedence and OS constraints are easy to misconfigure.
- Service dual-stack and traffic policy fields have conditional mutability and cross-field invariants (`clusterIP`/`clusterIPs`, `ipFamilies`/`ipFamilyPolicy`).

### Study notes
- Treat this as canonical wire/schema reference, not behavioral implementation.
- When consuming/updating these types, always cross-check:
  - feature gate state
  - API validation rules
  - strategic merge/list semantics
  - deprecation status
- For endpoint integrations, prioritize EndpointSlice-era behavior even though legacy `Endpoints` types exist here.
