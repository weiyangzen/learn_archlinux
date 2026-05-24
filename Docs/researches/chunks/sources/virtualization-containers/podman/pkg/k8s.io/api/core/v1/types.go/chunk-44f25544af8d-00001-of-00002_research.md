## Chunk Notes: `types.go` (bytes 0-262144)

### Purpose
This chunk defines a very large portion of Podman’s vendored/forked Kubernetes core API model (`v1`) as Go structs, enums, constants, and codegen annotations. It is primarily schema and compatibility surface, not runtime logic.

### Important symbols and configuration
- Volume/storage model: `Volume`, `VolumeSource`, `PersistentVolume*`, `PersistentVolumeClaim*`, `HostPath*`, `EmptyDir*`, `SecretVolumeSource`, `ConfigMapVolumeSource`, `ProjectedVolumeSource`, `DownwardAPIVolumeSource`.
- Pod/container model: `Container`, `Probe`, `Lifecycle`, `SecurityContext`, `PodSpec`, `PodStatus`, `ContainerStatus`, `EphemeralContainer*`.
- Scheduling/placement: `Affinity`, `NodeAffinity`, `PodAffinity`, `TopologySpreadConstraint`, `NodeSelector*`.
- Service/network model: `Service`, `ServiceSpec`, `ServicePort`, `Endpoints`, `EndpointSubset`, `Protocol`, `IPFamily*`.
- Cluster object types: `Secret`, `ConfigMap`, `ServiceAccount`, `Event`, `LimitRange`, `ResourceQuota`, lists for each.
- Workload-controller-like types embedded here: `Deployment*`, `DaemonSet*`, `Job*` (unusual to see in `core/v1`, but present in this fork/file).
- API behavior hints via tags: `+optional`, `+patchStrategy`, `+patchMergeKey`, `+listType`, `+featureGate`, `+genclient`, `+k8s:deepcopy-gen`.
- Podman-specific divergence visible in comments/fields:
  - `VolumeSource.Image *ImageVolumeSource` with pull/mount behavior described for Podman.
  - `HTTPGetAction.Host` comment says Podman defaults host to `localhost` (vs kube pod IP behavior).

### Dependencies
- `resource.Quantity` for resource math and quantity serialization.
- `metav1` (`TypeMeta`, `ObjectMeta`, `ListMeta`, `Time`, `Condition`, selectors).
- `types.UID` for stable object identity references.
- `intstr.IntOrString` for ports/rollout fields that accept either ints or symbolic values.

### Integration role
- This is a foundational contract file: many components (API I/O, validation, conversion, client generation, patch behavior, and compatibility) depend on these exact types/tags/constants.
- Any schema change here has broad ripple effects across serialization, strategic merge patch semantics, and generated clients.

### Risks and sharp edges
- One-of semantics are comment-enforced in many places (`VolumeSource`, `Handler`, `ContainerState`) but not strongly type-enforced.
- Heavy use of feature-gated/alpha/beta fields (`HostUsers`, ephemeral containers, success policies, load balancer controls) increases version/behavior drift risk.
- Multiple deprecated/tombstoned APIs and aliases remain (`ComponentStatus`, `DeprecatedServiceAccount`, old event patterns), so accidental usage of legacy fields is easy.
- Security-sensitive knobs are widely exposed (`privileged`, `allowPrivilegeEscalation`, seccomp, host namespaces, token mounting).
- Patch/merge tags are critical; wrong assumptions in controllers/clients can cause destructive merges.
- Potential typo risk: `DefaultDaemonSetUniqueLabelKey = "pod-template-has"` looks suspicious against common `"pod-template-hash"` naming.

### Study notes for next chunk
- This chunk ends mid-`JobSpec` comment/definition, so remaining job-related fields and later types likely continue in chunk 2.
- When reviewing chunk 2, verify:
  - completion of `JobSpec` and related status/conditions,
  - any additional Podman-specific divergences from upstream Kubernetes,
  - constants/keys that may break interoperability if misspelled or changed.
