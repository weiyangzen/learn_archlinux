# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/naming/naming.go

Source group: `group-033783-9cbde7d3b3da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/naming/naming.go`

### Purpose
Centralizes naming logic for SwarmKit task objects and derives a normalized runtime label from `api.TaskSpec`. This is a small utility layer used to keep naming conventions consistent across callers.

### Important symbols / configuration
- `errUnknownRuntime`: sentinel error for unsupported/unknown runtime variants.
- `Task(t *api.Task) string`:
  - Primary path: returns `t.Annotations.Name` when set (orchestrator-provided canonical name).
  - Fallback path: builds `service.slotOrNodeID.taskID` as `"<service>.<slot|nodeID>.<id>"`.
  - Slot behavior:
    - Uses `t.Slot` when non-zero.
    - Uses `t.NodeID` when `Slot == 0` (node-bound task assumption).
- `Runtime(t api.TaskSpec) (string, error)`:
  - Maps oneof runtime variants:
    - `Attachment` -> `"attachment"`
    - `Container` -> `"container"`
    - `Generic` -> `strings.ToLower(r.Generic.Kind)`
  - Unknown variant -> `errUnknownRuntime`.

### Dependencies
- Standard library: `errors`, `fmt`, `strings`.
- SwarmKit API types: `github.com/moby/swarmkit/v2/api` (`Task`, `TaskSpec`, oneof runtime wrappers).

### Integration role
- Likely consumed by orchestrator/allocator/agent paths that need stable task names and runtime classification.
- Because this is vendored (`vendor/.../swarmkit/...`), it mirrors upstream behavior and may be relied on by multiple subsystems expecting exact string formats.

### Risks / edge cases
- `Task` fallback assumes non-empty `ServiceAnnotations.Name`, `NodeID`, and `ID`; missing fields can yield malformed names with empty segments.
- `fmt.Sprint(t.Slot)` check for `== ""` is effectively redundant for numeric slots; `Slot == 0` is the meaningful branch.
- `Runtime` lowercases `Generic.Kind` but does not validate emptiness or allowed values; empty/unknown kinds may silently propagate.
- New runtime variants added upstream will return `errUnknownRuntime` until this switch is updated.

### Study notes
- Naming policy prioritizes orchestrator-assigned names over computed identifiers.
- Node-bound task detection is implicit via `Slot == 0`; this convention is important when tracing task identity.
- Runtime detection relies on protobuf oneof type assertions, so compatibility depends on keeping switch cases aligned with API evolution.

