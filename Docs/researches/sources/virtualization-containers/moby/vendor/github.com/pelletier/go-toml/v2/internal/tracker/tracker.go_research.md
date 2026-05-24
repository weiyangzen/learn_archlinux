# Research: sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/internal/tracker/tracker.go

Source group: `group-033879-d490f0b1c1ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/internal/tracker/key.go`
- **Purpose**: Maintains the current TOML key path (`[]string`) while walking AST nodes.
- **Important symbols**:
  - `KeyTracker.k`: stack of key segments.
  - `UpdateTable` / `UpdateArrayTable`: reset stack, then load full table/array-table key.
  - `Push` / `Pop`: add/remove key segments using `node.Key()` iterator.
  - `Key()`: returns a defensive copy of current path.
  - `reset()`: truncates stack to zero length.
- **Dependencies**: `github.com/pelletier/go-toml/v2/unstable` (`Node`, key iterator).
- **Integration role**: Small state helper for parser/validator passes that need current hierarchical key context.
- **Risks / edge cases**:
  - `Pop` assumes pushed depth matches; misuse can underflow slice.
  - Uses `string(it.Node().Data)` conversion, so key bytes are materialized as strings each push.
- **Study notes**:
  - This is intentionally minimal and mutation-oriented; correctness depends on caller maintaining push/pop discipline.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/internal/tracker/seen.go`
- **Purpose**: Enforces TOML key uniqueness/type rules across top-level expressions and nested inline structures.
- **Important symbols/configuration**:
  - `keyKind`: `valueKind`, `tableKind`, `arrayTableKind` for type-state checks.
  - `SeenTracker.entries`: custom tree/adjacency structure with integer links (`child`, `next`) and freelist rooted at `entries[0].next`.
  - `currentIdx`: current table context for relative key-value checks.
  - `checkTable`, `checkArrayTable`, `checkKeyValue`: main rule engines.
  - `setExplicitFlag`: marks implicitly-created table nodes as explicit after table boundary transitions.
  - `clear`: removes descendants for repeated `[[array.table]]` branches.
  - `sync.Pool` for temporary trackers in `checkInlineTable`.
- **Dependencies**:
  - Standard: `bytes` (key compare), `fmt` (errors), `sync` (pooling).
  - External AST: `unstable.Node` kinds/iterators (`KeyValue`, `Table`, `ArrayTable`, `InlineTable`, `Array`).
- **Integration role**:
  - Called per top-level AST expression (`CheckExpression`) during decode/validation.
  - Determines first-seen vs redefined keys and enforces table/value compatibility per TOML semantics.
  - Handles nested inline table/array validation recursively without persisting inline internals globally.
- **Risks / edge cases**:
  - `find` is linear among siblings; worst-case wide tables may degrade.
  - `clear` recursion depth follows nesting depth; very deep structures risk stack pressure.
  - Error message in `checkArrayTable` appears argument-swapped (`key %s already exists as a %s` uses `kind` then `string(k)`), likely confusing diagnostics.
  - `checkInlineTable` rebinds receiver variable `s` from pool; correct but easy to misread/maintain.
- **Study notes**:
  - Key design invariant: descendants are created after parents, enabling linked-sibling traversal with append/freelist reuse.
  - Distinction between `explicit` and `kv` is central: implicit tables created by dotted keys can later become explicit, but explicit redefinition is rejected.

## `sources/virtualization-containers/moby/vendor/github.com/pelletier/go-toml/v2/internal/tracker/tracker.go`
- **Purpose**: Package doc stub for `tracker`.
- **Important symbols**: none beyond package declaration/comment.
- **Dependencies**: none.
- **Integration role**: Declares package-level intent (“keeping track of AST nodes”).
- **Risks**: none in this file.
- **Study notes**:
  - Real behavior lives in `key.go` and `seen.go`; this file is documentation scaffolding only.

