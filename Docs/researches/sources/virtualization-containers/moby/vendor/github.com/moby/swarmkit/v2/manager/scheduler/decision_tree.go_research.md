# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/scheduler/decision_tree.go

Source group: `group-033822-747d75763182`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `decision_tree.go`
- **Purpose:** Defines a placement-preference tree node (`decisionTree`) and leaf-node ordering logic for candidate nodes.
- **Important symbols/config:** `tasks` (service-task count in subtree), `next` (child branches by spread label value), `nodeHeap` (`nodeMaxHeap` of candidates), `orderedNodes(...)`.
- **Dependencies:** Go `container/heap`; `NodeInfo`; heap behavior from `nodeheap.go`.
- **Integration role:** Used by scheduling recursion to split tasks across spread branches, then get best nodes at leaves.
- **Risks:** `orderedNodes` mutates tree state in-place (prunes/reheapifies/collapses heap); second comparator arg is currently unused; correctness depends on non-obvious max-heap pop-to-sort behavior.
- **Study notes:** Verify leaf re-evaluation path when node resources change between scheduling rounds.

### `filter.go`
- **Purpose:** Declares scheduling `Filter` interface and built-in filters for readiness, resources, plugins, constraints, platform, host ports, per-node replica cap, and CSI volumes.
- **Important symbols/config:** `Filter{SetTask,Check,Explain}`; concrete filters (`ReadyFilter`, `ResourceFilter`, `PluginFilter`, `ConstraintFilter`, `PlatformFilter`, `HostPortFilter`, `MaxReplicasFilter`, `VolumesFilter`).
- **Dependencies:** `api`, `genericresource`, `constraint`, `strings`, `fmt`; `NodeInfo`; `volumeSet`.
- **Integration role:** `Pipeline` enables/disables filters per task via `SetTask`, then applies `Check` per node during candidate selection.
- **Risks:** `VolumesFilter.Check` appears to accept if **any** requested CSI mount is satisfiable (not all); plugin matching tolerates missing engine/plugin-type data by design; platform normalization only handles specific arch aliases.
- **Study notes:** Compare `VolumesFilter.Check` semantics with `chooseTaskVolumes` (which enforces full mount set) to confirm intended behavior.

### `nodeheap.go`
- **Purpose:** Implements heap adapter for `NodeInfo` candidate ranking as a max-heap.
- **Important symbols/config:** `nodeMaxHeap{nodes,lessFunc,length}`; `Less` reversed for max-heap; custom `Pop` only decrements logical length.
- **Dependencies:** `NodeInfo`; used with `container/heap`.
- **Integration role:** Supports bounded top-N candidate retention and in-place final ordering in `decisionTree`.
- **Risks:** Non-standard `Pop` (returns `nil`, no slice truncation) is correct only with this specific in-place sorting pattern; reuse elsewhere could be error-prone.
- **Study notes:** Keep mental model: `length` is heap frontier, `nodes` is backing array reused as sorted output.

### `nodeinfo.go`
- **Purpose:** Holds per-node scheduler state and resource/failure accounting.
- **Important symbols/config:** `NodeInfo` fields (`Tasks`, `ActiveTasksCount*`, `AvailableResources`, `usedHostPorts`, `recentFailures`), `addTask`, `removeTask`, `taskFailed`, `countRecentFailures`.
- **Dependencies:** `api`, `genericresource`, `log`, `time`, `context`; constants `monitorFailures`/`maxFailures` from scheduler package.
- **Integration role:** Central mutable snapshot used by filters, ranking, and optimistic updates while scheduling.
- **Risks:** Incremental accounting assumes task resource/port identity stability; task update paths that change semantics unexpectedly could desync counters/resources if invariants break.
- **Study notes:** Trace `addTask/removeTask` against scheduler event transitions to validate no double-claim/reclaim paths.

### `nodeset.go`
- **Purpose:** Maintains scheduler’s node index and constructs placement-preference decision trees.
- **Important symbols/config:** `nodeSet.nodes`, `tree(...)`, `nodeInfo(...)`, `addOrUpdateNode/updateNode/remove`.
- **Dependencies:** `container/heap`, `constraint` label prefixes, `api` placement preferences.
- **Integration role:** Converts flat node map into hierarchical spread branches and bounded candidate heaps per leaf.
- **Risks:** Only spread-on-node/engine-label is supported; unsupported descriptors are silently skipped; behavior depends on empty-string bucket for missing labels.
- **Study notes:** Review task-count propagation (`tree.tasks`) carefully, since subtree balancing depends directly on it.

### `pipeline.go`
- **Purpose:** Orchestrates filter execution and failure explanations.
- **Important symbols/config:** `defaultFilters` order, `Pipeline.SetTask`, `Pipeline.Process`, `Pipeline.Explain`, `checklistEntry.failureCount`.
- **Dependencies:** `api`, `sort`, `Filter` implementations.
- **Integration role:** Shared per-task filter executor used in tree-building and per-node reassessment during assignment loops.
- **Risks:** `Process` resets all failure counters on a successful node, so `Explain()` reflects recent failure context, not full historical aggregate.
- **Study notes:** Confirm whether explanation fidelity is intentionally “last-attempt scoped.”

### `scheduler.go`
- **Purpose:** Implements scheduler lifecycle, event loop, task grouping, node selection, and transactional commit of scheduling decisions.
- **Important symbols/config:** `Scheduler` maps (`unassignedTasks`, `pendingPreassignedTasks`, `preassignedTasks`, `allTasks`), `Run`, `tick`, `scheduleTaskGroup`, `scheduleNTasksOnSubtree`, `scheduleNTasksOnNodes`, `applySchedulingDecisions`, `monitorFailures/maxFailures`, debounce timers.
- **Dependencies:** `store` watch/tx APIs, `api`, `state.EventCommit`, `genericresource`, `ptypes`, `Pipeline`, `nodeSet`, `volumeSet`.
- **Integration role:** Coordination hub tying node/resource state, filter pipeline, spread logic, and store persistence.
- **Risks:** High statefulness and many mutable maps increase invariants complexity; volume-attachment selection errors in node loop are logged but task assignment may still proceed; optimistic version checks can force retries under churn.
- **Study notes:** Best read path: `Run` -> event handlers -> `tick` -> `scheduleTaskGroup` -> `applySchedulingDecisions`.

### `topology.go`
- **Purpose:** Tests whether a node topology satisfies any advertised accessible topology for a volume.
- **Important symbols/config:** `IsInTopology(top, accessible)`.
- **Dependencies:** `api.Topology`.
- **Integration role:** Used by volume availability checks to gate node-volume compatibility.
- **Risks:** Nil/empty topology inputs return `true` (permissive default); assumes partial topology matching is valid.
- **Study notes:** Semantics are “accessible entry is subset of node segments,” not exact equality.

### `volumes.go`
- **Purpose:** Scheduler-side volume inventory, reservation tracking, attachment selection, and unpublish cleanup.
- **Important symbols/config:** `volumeSet`, `volumeInfo`, `volumeUsage`, `addOrUpdateVolume`, `chooseTaskVolumes`, `reserveTaskVolumes`, `isVolumeAvailableOnNode`, `checkVolume`, `freeVolumes`.
- **Dependencies:** `api`, `store`, topology helper `IsInTopology`, CSI/node metadata via `NodeInfo`.
- **Integration role:** Extends scheduling from node choice to concrete CSI volume assignment and lifecycle publish/unpublish transitions.
- **Risks:** In `addOrUpdateVolume`, updating an existing entry sets `info.volume = v` without writing back to `vs.volumes` (stale metadata risk); `checkVolume` accesses `info.Description.CSIInfo` without explicit nil guard; algorithm does per-volume transactional scans (`freeVolumes`) with overhead under scale.
- **Study notes:** Cross-check map-value mutation semantics in this file; some fields mutate through referenced maps, others require explicit reassignment to persist.

