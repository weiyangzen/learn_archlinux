# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/equality/equality.go

Source group: `group-033781-e7138462d24e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/api/equality/equality.go`

**Purpose**
- Provides “stable equality” helpers for SwarmKit API structs where some fields are intentionally ignored (ephemeral/random/metadata fields).
- Used to decide whether state changes are meaningful enough to propagate (e.g., task/controller update decisions).

**Important symbols / behavior**
- `TasksEqualStable(a, b *api.Task) bool`
  - Shallow-copies both tasks, zeroes `Status` and `Meta`, then `reflect.DeepEqual`.
  - Treats tasks as equal if only status/metadata changed.
- `TaskStatusesEqualStable(a, b *api.TaskStatus) bool`
  - Ignores `Timestamp` by setting to `nil`, then deep-equality check.
- `RootCAEqualStable(a, b *api.RootCA) bool`
  - Handles nil symmetry first.
  - Compares `CAKey` and optional `RootRotation.CAKey` with `crypto/subtle.ConstantTimeCompare`.
  - Then zeroes `JoinTokens` and deep-compares remaining struct.
- `ExternalCAsEqualStable(a, b []*api.ExternalCA) bool`
  - Explicitly normalizes empty-vs-empty (`len==0`) to equal before `DeepEqual`.
  - Leaves protobuf-deserialized map semantics untouched (nil map vs empty map not normalized).

**Dependencies**
- Standard library:
  - `reflect` for structural equality.
  - `crypto/subtle` for constant-time key byte comparisons.
- SwarmKit API types:
  - `api.Task`, `api.TaskStatus`, `api.RootCA`, `api.ExternalCA`, `api.Meta`, `api.JoinTokens`.

**Integration role**
- Acts as normalization boundary before change detection in orchestration/control-plane flows.
- Prevents unnecessary updates/churn from volatile fields (timestamps, tokens, status metadata).

**Risks / edge cases**
- Functions dereference pointers (`*a`, `*b`) without nil guards in task/status comparators; callers must guarantee non-nil.
- Reliance on `reflect.DeepEqual` means future struct field additions may silently affect equality semantics.
- `ExternalCAsEqualStable` intentionally does not normalize nil/empty maps; could cause equality surprises if producer behavior changes.

**Study notes**
- Key pattern: copy → zero/normalize unstable fields → compare.
- Security-conscious detail: key material checked with constant-time compare before full struct compare.
- If extending API types, re-evaluate which fields should be “stable” vs ignored to avoid regression in reconciliation behavior.

