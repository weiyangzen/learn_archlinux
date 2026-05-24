# Research: sources/virtualization-containers/podman/pkg/k8s.io/api/apps/v1/types.go

Source group: `group-034721-c143d0412a10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/pkg/k8s.io/api/apps/v1/types.go`

- **Purpose:** Defines Kubernetes `apps/v1` API object schemas (data contracts) for `StatefulSet`, `Deployment`, `DaemonSet`, and `ReplicaSet`, including their `Spec`, `Status`, condition types, list types, rollout strategies, and controller label constants. This is primarily type/metadata definition code, not controller logic.

- **Important symbols/configuration:**
  - Controller/label constants: `ControllerRevisionHashLabelKey`, `StatefulSetPodNameLabel`, `DefaultDeploymentUniqueLabelKey`, `DefaultDaemonSetUniqueLabelKey`, plus deprecated keys.
  - Core top-level resources: `StatefulSet`, `Deployment`, `DaemonSet`, `ReplicaSet` and corresponding `*List` types.
  - Strategy enums/config:
    - StatefulSet: `PodManagementPolicyType` (`OrderedReady`, `Parallel`), `StatefulSetUpdateStrategyType` (`RollingUpdate`, `OnDelete`), `RollingUpdateStatefulSetStrategy.Partition`.
    - Deployment: `DeploymentStrategyType` (`Recreate`, `RollingUpdate`), `RollingUpdateDeployment.{MaxUnavailable,MaxSurge}`.
    - DaemonSet: `DaemonSetUpdateStrategyType` (`RollingUpdate`, `OnDelete`), `RollingUpdateDaemonSet.{MaxUnavailable,MaxSurge}`.
  - Status/conditions models: `DeploymentConditionType`, `ReplicaSetConditionType`, plus per-resource `Conditions` arrays with patch merge annotations.
  - API/codegen annotations:
    - `+genclient` and scale subresource methods (`GetScale/UpdateScale/ApplyScale`) on scalable resources.
    - `+k8s:deepcopy-gen` for runtime object generation.
    - Patch hints like `patchStrategy:"merge"`, `patchMergeKey:"type"`, and `retainKeys`.

- **Dependencies:**
  - `core/v1` for pod templates, PVCs, condition status (`v1.PodTemplateSpec`, `v1.PersistentVolumeClaim`, `v1.ConditionStatus`).
  - `metav1` for Kubernetes object metadata/time/label selectors (`TypeMeta`, `ObjectMeta`, `ListMeta`, `LabelSelector`, `Time`).
  - `intstr` for `%` or absolute surge/unavailable values (`IntOrString`).

- **Integration role:**
  - Serves as canonical schema layer used by API serialization/deserialization, validation/defaulting pipelines (elsewhere), generated clients, and controllers.
  - Podman’s Kubernetes compatibility surface depends on these structs matching expected upstream `apps/v1` shapes and tags (`json`, patch annotations, subresource expectations).

- **Risks/edge cases:**
  - Many defaults are documented in comments but not enforced in this file; callers must rely on API server/controller defaulting.
  - Pointer fields (`*int32`, `*IntOrString`) encode “unset vs explicit zero”; misuse can change behavior materially.
  - Feature-gated fields (`MinReadySeconds` notes, StatefulSet/DaemonSet surge-related alpha/beta comments) may differ by cluster version/config.
  - Deprecated constants remain for backward compatibility; accidental new usage can entrench legacy behavior.
  - Patch semantics are annotation-driven; incorrect merge expectations in clients can cause status/spec update conflicts.

- **Study notes:**
  - Read this file as API contract documentation: comments define semantics and default intent.
  - Track each workload by triad: `Spec` desired state, `Status` observed state, `Condition` transitions.
  - For rollout math, focus on `MaxUnavailable`/`MaxSurge` as `IntOrString` and rounding behavior described in comments.
  - Compare label keys and revision fields (`currentRevision`, `updateRevision`, collision counters) to understand controller rollout bookkeeping.

