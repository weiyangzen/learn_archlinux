# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/ca_rotation.go

Source group: `group-033798-3a6776414a66`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/apihooks.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/apihooks.go)
- **Purpose:** Defines optional response mutators for `GetNetwork`/`ListNetworks` before responses are returned.
- **Key symbols:** `NetworkViewResponseMutator`, `NoopViewResponseMutator`, `(*Server).networkhooks()`.
- **Dependencies:** `context`, Swarm `api.Network`.
- **Integration role:** `network.go` calls `s.networkhooks().OnGetNetwork/OnListNetworks`; server field is wired via `Server.NetworkHooks`.
- **Risks:** Hook can mutate in-memory objects fetched from store if not careful (object aliasing side effects).
- **Study notes:** Default behavior is safe no-op; this is an extension seam for API-level network view customization.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/ca_rotation.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/ca_rotation.go)
- **Purpose:** Validates CA config changes and orchestrates root CA rotation, including cross-signing.
- **Key symbols/config:** `minRootExpiration`, `hasSigningKey`, `newRootRotationObject`, `validateCAConfig`, external-CA validation helpers.
- **Dependencies:** `ca` package, `cfssl/helpers`, TLS/x509/network dialing, gRPC status codes.
- **Integration role:** Called by `UpdateCluster` to enforce safe CA transitions and update `cluster.RootCA`.
- **Risks:** External CA reachability check is runtime/network dependent; rotation from external->external unsupported; strict same-key rotation block can surprise operators.
- **Study notes:** Logic handles internal signer vs external CA flows, preserves forced-rotation semantics, and verifies cert/key consistency + expiration horizon.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/cluster.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/cluster.go)
- **Purpose:** Cluster CRUD-like control operations (get/update/list), spec validation, redaction, blacklist expiry.
- **Key symbols/config:** `validateClusterSpec`, `UpdateCluster`, `redactClusters`, `expireBlacklistedCerts`, defaults (`inbuiltDefaultAddressPool`, `defaultVXLANPort`).
- **Dependencies:** `store`, `ca`, `encryption`, protobuf duration/timestamp helpers.
- **Integration role:** Central coordinator for cluster-level settings, join token rotation, manager autolock key handling, CA update via `validateCAConfig`.
- **Risks:** Returns redacted copy but mutates cluster during update transaction; spec/name immutability enforced hard; blacklist cleanup timing depends on local clock.
- **Study notes:** Redaction intentionally strips CA key and signing cert/key from spec to prevent accidental destructive updates by clients.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/common.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/common.go)
- **Purpose:** Shared filter and annotation validation helpers.
- **Key symbols/config:** `buildFilters`, `filterContains`, `filterContainsPrefix`, `filterMatchLabels`, regexes for names.
- **Dependencies:** `store.By` combinators, gRPC status.
- **Integration role:** Reused by list/validate paths across services, networks, tasks, volumes, secrets/configs.
- **Risks:** Regex/name constraints are API contract; changing them affects compatibility.
- **Study notes:** `filterMatchLabels` supports key-only matching when candidate value is empty.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/config.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/config.go)
- **Purpose:** Config object lifecycle APIs with strict mutability rules.
- **Key symbols/config:** `MaxConfigSize`, `validateConfigSpec`, `Create/Update/Get/List/RemoveConfig`.
- **Dependencies:** `store`, `identity`, shared annotation/filter helpers.
- **Integration role:** Supplies config references consumed by services (`service.go` checks existence).
- **Risks:** Update only permits labels; callers attempting content rename/data changes receive `InvalidArgument`.
- **Study notes:** Remove blocks deletion when referenced by services and returns human-readable service-name list.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/extension.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/extension.go)
- **Purpose:** CRUD for extension kinds that back generic resources.
- **Key symbols:** `Create/Get/RemoveExtension`.
- **Dependencies:** `store`, `identity`, logging.
- **Integration role:** Extension IDs/names define allowed `Resource.Kind` values (see `resource.go`).
- **Risks:** Remove scans resources by kind and blocks if in use; only first 10 names surfaced for debug.
- **Study notes:** Error mapping includes `AlreadyExists` and explicit usage diagnostics.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/network.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/network.go)
- **Purpose:** Network validation and lifecycle APIs, including ingress-specific behavior.
- **Key symbols/config:** `validateIPAMConfiguration`, `validateNetworkSpec`, `removeNetwork`, `removeIngressNetwork`, list filters + network hooks.
- **Dependencies:** `net`, `allocator`, `networkallocator`, `store`.
- **Integration role:** Enforces driver/IPAM rules, ingress uniqueness, predefined-network protections, and safe deletion checks against services/tasks.
- **Risks:** Deletion checks task state heuristics (`DesiredState`/`Status.State <= Running`); hooks can alter outgoing responses.
- **Study notes:** User-applied `networkallocator.PredefinedLabel` is forbidden; ingress cannot be attachable.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/node.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/node.go)
- **Purpose:** Node get/list/update/remove with raft-manager safety and cert blacklisting.
- **Key symbols:** manager status enrichment from raft memberlist, demotion quorum checks, `orphanNodeTasks`, `RemoveNode`.
- **Dependencies:** raft membership API, `store`, x509/pem parsing, protobuf timestamps.
- **Integration role:** Connects control-plane node admin to raft health and task lifecycle cleanup.
- **Risks:** Removal path depends on cluster object lookup by default name; large task counts can stress single transaction during orphaning.
- **Study notes:** Manager removal requires demotion first (unless already absent from raft); force flag bypasses “node must be down” guard.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/resource.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/resource.go)
- **Purpose:** CRUD/list/update for extension-backed resources.
- **Key symbols:** `Create/Get/Remove/List/UpdateResource`, kind filtering logic (`andKind`).
- **Dependencies:** `store`, `identity`, shared filter helpers.
- **Integration role:** Data plane for custom extension resources; kind must map to registered extension/store kind.
- **Risks:** Kind-filter implementation is intentionally two-pass due to store lacking AND; variable naming/comments are easy to misread.
- **Study notes:** Update forbids renaming resource; payload update is optional and independent from annotation update.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/secret.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/secret.go)
- **Purpose:** Secret lifecycle APIs with strict secrecy guarantees.
- **Key symbols/config:** `validateSecretSpec`, `Create/Update/Get/List/RemoveSecret`; `subtle.ConstantTimeCompare` on update.
- **Dependencies:** secret payload validation package, secret driver provider (`s.dr`), `store`.
- **Integration role:** Service specs reference secret IDs/names; create/update/list/get redact `Spec.Data`.
- **Risks:** Clients may assume data-readable APIs; this layer intentionally never returns secret bytes.
- **Study notes:** Supports either driver-backed secret or inline payload; deletion blocked when referenced by services.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/server.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/server.go)
- **Purpose:** Defines control API server dependencies and constructor.
- **Key symbols:** `Server` fields (`store`, `raft`, `securityConfig`, `netvalidator`, `dr`, `NetworkHooks`), `NewServer`.
- **Dependencies:** raft/store/CA/driver abstractions.
- **Integration role:** Shared state holder used by all control API handlers in this package.
- **Risks:** Nil `netvalidator` is replaced with inert provider, which may relax validation if caller expected strict validator.
- **Study notes:** `errInvalidArgument` is package-wide common error text.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/service.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/service.go)
- **Purpose:** Largest service control surface: validation, create/get/update/remove/list, status aggregation.
- **Key symbols/config:** validators for resources/restart/placement/update/runtime/endpoints/refs; invariants `errRenameNotSupported`, `errModeChangeNotAllowed`; `checkPortConflicts`; `ListServiceStatuses`.
- **Dependencies:** scheduler/orchestrator-related packages (`allocator`, `constraint`, `template`, `naming`, `defaults`, `store`), image reference parser.
- **Integration role:** Gatekeeper between API requests and orchestrator/store state; ensures references (secrets/configs/networks) and ingress requirements are valid.
- **Risks:** `validateResources` appears to swallow `genericresource.ValidateTask` errors (`return nil` on error) which could permit invalid generic resource requests.
- **Study notes:** Update tracks previous spec for rollback, separates `SpecVersion` from `Meta.Version`, and handles job-mode iteration/status semantics.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/task.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/task.go)
- **Purpose:** Task get/remove/list with multi-criteria filtering and “up-to-date” evaluation.
- **Key symbols:** `ListTasks` filter switch + in-memory filter chain; `orchestrator.IsTaskDirty` for `UpToDate`.
- **Dependencies:** `store`, `naming`, `orchestrator`.
- **Integration role:** Read/admin API for orchestrator task objects; supports filtering by service/node/runtime/desired state.
- **Risks:** `UpToDate` filtering triggers extra per-task service/node lookups; can be expensive on large sets.
- **Study notes:** Uses two-stage filtering like other files: coarse store query then strict in-memory predicates.

### [sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/volume.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/controlapi/volume.go)
- **Purpose:** Volume create/update/list/get/remove with immutability rules and deferred delete semantics.
- **Key symbols:** `CreateVolume`, `UpdateVolume`, `ListVolumes`, `RemoveVolume`, `filterVolumes`.
- **Dependencies:** `store`, `identity`, `reflect` deep-equality checks.
- **Integration role:** Manages CSI-like volume spec objects referenced elsewhere in swarm.
- **Risks:** `RemoveVolume` non-force path marks `PendingDelete` instead of deleting; callers must handle async cleanup model.
- **Study notes:** Update permits only label/availability changes; other fields are explicitly immutable and compared field-by-field.

