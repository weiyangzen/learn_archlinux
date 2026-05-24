# Research: sources/virtualization-containers/moby/daemon/cluster/convert/container_test.go

Source group: `group-032402-63b0638d995c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: group-032402-63b0638d995c

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/config.go`
- **Purpose:** Bidirectional conversion between SwarmKit config types and Docker API config types.
- **Important symbols/config:** `ConfigFromGRPC`, `ConfigSpecToGRPC`, `ConfigReferencesFromGRPC`; handles `Templating` driver and metadata timestamps/version.
- **Dependencies:** `gogo/protobuf/types` for timestamp conversion, `swarmapi` (SwarmKit), `swarmtypes` (Docker API).
- **Integration role:** Used when services/tasks consume configs and the daemon translates between gRPC control-plane objects and API responses/requests.
- **Risks:** Timestamp conversion errors are ignored (`_`), parse failures are silent; reference conversion only handles file target explicitly.
- **Study notes:** Compare with `container.go` config reference conversion, which has richer runtime/file target validation.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/container.go`
- **Purpose:** Core container-spec conversion layer between SwarmKit `ContainerSpec` and Docker swarm/container API structs.
- **Important symbols/config:** `containerSpecFromGRPC`, `containerToGRPC`, `credentialSpecFromGRPC/toGRPC`, `configReferencesToGRPC/fromGRPC`, `secretReferences...`, `IsolationFromGRPC`, `tmpfsOptionsToGRPC/fromGRPC`, `healthConfig...`, `ulimits...`.
- **Dependencies:** SwarmKit API enums/messages, Docker container/mount/swarm types, `netip`, `sliceutil`, `gogo` duration/timestamp helpers, `pkg/errors`, `containerd/log`.
- **Integration role:** Called by service/task conversion paths; enforces API validity for credential specs, config targets, mount enums.
- **Risks:**  
  - Many parse/conversion errors are intentionally ignored (DNS/IP parsing, duration/json unmarshal).  
  - Invalid secret/config targets from gRPC are dropped with warning (potentially lossy).  
  - Enum conversion via string maps may accept/emit defaults unexpectedly if empty/unknown.
- **Study notes:** `tmpfs` options are JSON-encoded string in SwarmKit for compatibility; this is an intentional schema bridge and potential footgun if external actors send malformed data.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/container_test.go`
- **Purpose:** Verifies tmpfs option JSON bridge helpers.
- **Important symbols/config:** `TestTmpfsOptionsToGRPC`, `TestTmpfsOptionsFromGRPC`.
- **Dependencies:** `gotest.tools/assert`.
- **Integration role:** Guards serialization format stability (`[][]string` <-> JSON string).
- **Risks:** Narrow coverage; no malformed JSON or edge-case tests.
- **Study notes:** Confirms exact expected wire format string, useful for backward compatibility checks.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/network.go`
- **Purpose:** Converts network objects/specs/endpoints/IPAM between SwarmKit and Docker API representations.
- **Important symbols/config:** `networkFromGRPC`, `BasicNetworkFromGRPC`, `BasicNetworkCreateToGRPC`, `NetworkInspectFromGRPC`, `ipamFromGRPC`, `endpoint...`, `IsIngressNetwork`, `FilterNetwork`.
- **Dependencies:** `netip`, `maps`, Docker network/swarm types, internal helpers (`netiputil`, `netipstringer`, `iterutil`, `netextra`), swarm scope constants.
- **Integration role:** Used in network list/inspect/create flows and filtering adapter interfaces.
- **Risks:** IP/CIDR parsing is best-effort with ignored errors; bad persisted values degrade silently. Legacy ingress detection by label/name may misclassify edge cases.
- **Study notes:** `ConfigFrom` network inheritance and deprecated ingress labeling are preserved for compatibility.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/network_test.go`
- **Purpose:** Tests created-time conversion on network conversion.
- **Important symbols/config:** `TestNetworkConvertBasicNetworkFromGRPCCreatedAt`.
- **Dependencies:** `gogo` timestamp proto conversion.
- **Integration role:** Ensures timestamp survives conversion.
- **Risks:** Minimal test scope; no IPAM/endpoint/ingress behavior coverage.
- **Study notes:** Good sentinel for time-zone-aware timestamp roundtrip.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/node.go`
- **Purpose:** Node conversion between SwarmKit and Docker API types; includes node spec conversion back to gRPC.
- **Important symbols/config:** `NodeFromGRPC`, `NodeSpecToGRPC`; converts role, availability, status, description resources/plugins/TLS/CSIInfo, manager status.
- **Dependencies:** `strings`, `fmt`, `gogo` timestamp conversions, `GenericResourcesFromGRPC`.
- **Integration role:** Node inspect/list/update translation layer in cluster management APIs.
- **Risks:** Enum conversion relies on string maps; invalid inputs return errors in `NodeSpecToGRPC`. Timestamp conversion errors ignored.
- **Study notes:** CSI topology conversion is explicitly supported and tested.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/node_test.go`
- **Purpose:** Validates CSI info conversion in node description.
- **Important symbols/config:** `TestNodeCSIInfoFromGRPC`.
- **Dependencies:** `gotest.tools/assert`.
- **Integration role:** Prevents regressions in CSI-related scheduling/visibility metadata translation.
- **Risks:** Focused coverage; other node fields not tested.
- **Study notes:** Includes topology segment mapping case.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/pluginadapter.go`
- **Purpose:** Adapter from Docker plugin getter interfaces to SwarmKit plugin interfaces.
- **Important symbols/config:** `SwarmPluginGetter`, internal `pluginGetter`, `swarmPlugin`, `addrPlugin`, `adaptPluginForSwarm`.
- **Dependencies:** `plugingetter` (moby), `swarmkit/node/plugin`.
- **Integration role:** Lets swarm components consume daemon plugin ecosystem via interface adaptation.
- **Risks:** Thin wrapper; capability mismatch or plugin behavior issues pass through unchanged.
- **Study notes:** Preserves address-capable plugin behavior by wrapping `PluginAddr` when available.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/secret.go`
- **Purpose:** Secret type conversion between SwarmKit and Docker API types.
- **Important symbols/config:** `SecretFromGRPC`, `SecretSpecToGRPC`, `SecretReferencesFromGRPC`; supports driver + templating fields.
- **Dependencies:** `gogo` timestamp conversion, shared `driverFromGRPC/driverToGRPC` in package.
- **Integration role:** Used in secret CRUD and service task secret-reference display.
- **Risks:** Timestamp conversion errors ignored; reference conversion only handles file target subtype.
- **Study notes:** Parallels `config.go` structure closely.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/service.go`
- **Purpose:** Main service/spec conversion engine between SwarmKit and Docker API.
- **Important symbols/config:**  
  - Entry points: `ServiceFromGRPC`, `ServiceSpecToGRPC`, `serviceSpecFromGRPC`, `taskSpecFromGRPC`.  
  - Validation/errors: `ErrUnsupportedRuntime`, `ErrMismatchedRuntime`.  
  - Helpers: resources/restart/update/placement/driver/annotation conversions, generic resources, int64 wrapper helpers.
- **Dependencies:** SwarmKit API + genericresource, gogo/proto, internal plugin runtime mapping (`daemon/cluster/internal/runtime`), namesgenerator, `pkg/errors`.
- **Integration role:** Central path for service create/update/inspect, including runtime dispatch (container vs plugin), modes (global/replicated/jobs), and backward-compat handling.
- **Risks:**  
  - Mixed strict and permissive behavior: some invalid enums error, others default.  
  - Legacy/deprecated field fallback (`ServiceSpec.Networks`) can hide old client behavior.  
  - TODO around PIDs location indicates schema mismatch debt.
- **Study notes:** This file is the highest-impact conversion hub; changes here affect most swarm API compatibility guarantees.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/service_test.go`
- **Purpose:** Broad regression tests for service/task conversion logic.
- **Important symbols/config:** Runtime conversion tests, isolation mapping, credential spec validation matrix, config reference file/runtime cases, network-attachment runtime rejection, mismatched runtime checks, mount subpath conversion.
- **Dependencies:** `gotest.tools/assert`, `cmp`, swarm/container/mount types.
- **Integration role:** Captures many correctness contracts for `service.go` and parts of `container.go`.
- **Risks:** Still scenario-based; doesn’t exhaustively cover restart/update/resources corner cases.
- **Study notes:** Error-string assertions document intended user-facing validation text.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/swarm.go`
- **Purpose:** Cluster/swarm-level conversion and spec merge logic.
- **Important symbols/config:** `SwarmFromGRPC`, `SwarmSpecToGRPC`, `MergeSwarmSpecToGRPC`; CA/external CA handling, default address pool parsing, raft/dispatcher/encryption configs.
- **Dependencies:** `netip`, `gogo` durations/timestamps, `ca.IssuerFromAPIRootCA`, `sliceutil`.
- **Integration role:** Drives swarm inspect/init/update spec translation.
- **Risks:** Merge semantics only overwrite with non-zero/non-nil values, which can make explicit “set-to-zero” updates impossible through this path. Parse failures for pools are ignored.
- **Study notes:** Explicitly avoids returning signing cert/key in read path but allows key in write path, matching security expectations.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/task.go`
- **Purpose:** Converts task objects from SwarmKit to Docker API task type.
- **Important symbols/config:** `TaskFromGRPC`; maps task status/container status, desired state, generic resources, network attachments, job iteration, volume attachments, port status.
- **Dependencies:** `taskSpecFromGRPC` from `service.go`, `networkAttachmentFromGRPC` from `network.go`, `gogo` timestamps, string enum mapping.
- **Integration role:** Task list/inspect API translation.
- **Risks:** String-based enum conversions and timestamp parse errors are unchecked; assumes port/runtime fields are structurally valid.
- **Study notes:** Handles attachment runtime via `taskSpecFromGRPC` (network-attachment tasks represented but not service-create supported).

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/volume.go`
- **Purpose:** Converts cluster volume objects/specs between SwarmKit and Docker volume API.
- **Important symbols/config:** `VolumeFromGRPC`, `VolumeCreateToGRPC`, `volumeSpecToGRPC`, plus helpers for access mode, topology requirements, secrets, publish status, capacity, availability.
- **Dependencies:** `gogo` timestamps, Docker volume types, SwarmKit volume structs/enums.
- **Integration role:** Cluster volume inspect/list/create conversion path (CSI-style metadata included).
- **Risks:** Unknown availability defaults to `Drain`; may be conservative but surprising. Enum conversions don’t error on unrecognized values, often fall back to zero/default-like behavior.
- **Study notes:** Constructs both `ClusterVolume` rich object and legacy-ish top-level volume fields (`Driver`, `Options`, `Scope`) for API compatibility.

### FILE: `sources/virtualization-containers/moby/daemon/cluster/convert/volume_test.go`
- **Purpose:** Tests key volume helper conversions and create request conversion.
- **Important symbols/config:** `TestTopologyFromGRPC`, `TestCapacityRangeFromGRPC`, `TestVolumeAvailabilityFromGRPC`, `TestAccessModeFromGRPC`, `TestVolumeCreateToGRPC`.
- **Dependencies:** `gotest.tools/assert`, `cmp`.
- **Integration role:** Regression checks for volume enum/struct mappings and create-spec assembly.
- **Risks:** Doesn’t test `VolumeFromGRPC` end-to-end publish status/info mappings extensively.
- **Study notes:** Covers both block and mount access types and nontrivial topology/secret conversion.

