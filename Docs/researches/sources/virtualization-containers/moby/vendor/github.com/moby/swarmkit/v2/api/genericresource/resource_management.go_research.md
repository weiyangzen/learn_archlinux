# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/genericresource/resource_management.go

Source group: `group-033782-3c5f5a003248`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `helpers.go`
**Purpose:** Constructors and low-level mutation helpers for `api.GenericResource` collections (create resources, filter by kind, consume from node availability).

**Important symbols/configuration:**
- `NewSet(key, vals...)`: builds multiple named resources (`NamedResourceSpec`) under one kind.
- `NewString(key, val)`, `NewDiscrete(key, val)`: typed constructors.
- `GetResource(kind, resources)`: kind-based filter.
- `ConsumeNodeResources(nodeAvailableResources, res)`: in-place compaction/removal after assignment.
- `remove(na, r)`: subtraction/match logic:
  - discrete: decrement value, remove entry if `<= 0`
  - named: remove only exact value match.

**Dependencies:** `github.com/moby/swarmkit/v2/api` protobuf resource types; internal `Kind()` helper.

**Integration role:** Core primitive used by claim/reclaim flows to maintain node resource inventory after scheduling decisions.

**Risks:**
- In-place pointer/slice mutation (`*[]*api.GenericResource`) is side-effect heavy; caller ordering matters.
- Type drift is silently ignored in `remove` (commented as “Type change, ignore”), which can hide inconsistent state.
- Discrete subtraction can go negative before removal; invariant relies on higher-level checks.

**Study notes:** Treat this file as the mutation kernel; `ConsumeNodeResources` + `remove` define depletion semantics.

---

### `parse.go`
**Purpose:** Parse CLI-style generic resource expressions into typed `[]*api.GenericResource`.

**Important symbols/configuration:**
- `ParseCmd(cmd string)`: rejects newline, uses CSV parsing to support comma-separated terms with quoting.
- `Parse(cmds []string)`: parses `key=value` terms, groups repeated keys, then decides kind semantics.
- `isDiscreteResource(values)`: only discrete if exactly one value and parseable `int64`.
- `allNamedResources(values)`: true only if none parse as integer.
- Error prefix standardized by `newParseError(...)`.

**Dependencies:** `encoding/csv`, `strings`, `strconv`, `fmt`; constructors from `helpers.go`.

**Integration role:** Entry point from user-facing resource flags into scheduler-ready generic resource objects.

**Risks:**
- Mixed values under same key (e.g., numeric + string) hard-fail as intended, but easy for users to trigger.
- `tokens` is a map; output order of parsed resources is non-deterministic across keys.
- Negative discrete values are rejected only after type classification.

**Study notes:** Distinction is semantic: one numeric value => discrete count; otherwise all non-numeric => named set.

---

### `resource_management.go`
**Purpose:** Allocation lifecycle: claim resources for tasks, reclaim on completion, and sanitize against current node spec.

**Important symbols/configuration:**
- `Claim(...)`: task reservations must be discrete; resolves concrete node resources via `selectNodeResources`.
- `selectNodeResources(nodeRes, tr)`:
  - discrete node resource: allocates single discrete slice entry if capacity sufficient.
  - named node resources: selects `tr.Value` entries by kind.
- `ClaimResources(...)`: appends to task-assigned and consumes from node-available.
- `Reclaim(...)`: returns task resources then `sanitize(...)` against authoritative `nodeRes`.
- `sanitize` / `sanitizeResource`: reset or drop invalid availability after node resource updates/type changes.

**Dependencies:** `fmt`, `api` types; helpers `Kind`, `GetResource`, `ConsumeNodeResources`.

**Integration role:** Scheduler-state transition logic connecting reservations, runtime assignment, and post-task reconciliation.

**Risks:**
- `selectNodeResources` may return partial named selections when insufficient (`len(nrs)>0` but `<tr.Value`) without error; downstream claim would under-allocate.
- Reclaim path is tolerant to type changes (continues on mismatch), potentially masking drift.
- Multiple mutable slices passed by pointer increases coupling and makes invariants harder to reason about.

**Study notes:** `sanitize` is the key guardrail for node spec churn; review it alongside node update flows.

---

### `string.go`
**Purpose:** String views/accessors for generic resources and env-var formatting.

**Important symbols/configuration:**
- `Kind(res)`, `Value(res)`: unified access over oneof resource variants.
- `EnvFormat(res, prefix)`: groups by kind and emits uppercase `PREFIX_KIND=v1,v2`.

**Dependencies:** `strconv`, `strings`, `api` types.

**Integration role:** Utility layer used across parser/validation/management and for exporting resource info to environment variables.

**Risks:**
- `EnvFormat` uses map aggregation; output variable order is non-deterministic.
- Returns empty string for unknown/unsupported resource variants, which may hide malformed inputs.

**Study notes:** Central abstraction that reduces oneof-switch duplication elsewhere.

---

### `validate.go`
**Purpose:** Validation and capacity-check helpers for task vs node generic resources.

**Important symbols/configuration:**
- `ValidateTask(resources)`: enforces task generic resources are discrete-only.
- `HasEnough(nodeRes, taskRes)`: checks if node can satisfy one task discrete request against node discrete or named representation.
- `HasResource(res, resources)`: existence/sufficiency check for a specific requested resource.

**Dependencies:** `fmt`, `api` types; helper `GetResource`, `Kind`.

**Integration role:** Pre-check layer used before claim/mutation to reject impossible or invalid scheduling requests.

**Risks:**
- `HasEnough` inspects only `nrs[0]` type branch; assumes uniform type per kind.
- `HasResource` returns early on first same-kind discrete mismatch; can miss later same-kind entries if list is non-canonical.
- Error messaging is minimal (`invalid argument for resource %s`) and may be opaque for operators.

**Study notes:** File encodes core policy: tasks request counts, node may represent capacity either as scalar discrete or cardinality of named items.

