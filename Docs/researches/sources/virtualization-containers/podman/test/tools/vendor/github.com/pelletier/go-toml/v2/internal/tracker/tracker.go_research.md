# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/internal/tracker/tracker.go

Source group: `group-034974-247b910af1fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/internal/tracker/key.go`

- **Purpose**
  - Maintains the current TOML key path (`[]string`) while walking AST nodes.
  - Used as lightweight traversal state: reset on table/array-table boundaries, push/pop for nested key segments.

- **Important symbols / behavior**
  - `type KeyTracker struct { k []string }`: internal stack of key parts.
  - `UpdateTable` / `UpdateArrayTable`: clear stack then push full key from the given node.
  - `Push(node)`: appends every segment from `node.Key()` iterator.
  - `Pop(node)`: removes as many segments as present in `node.Key()`.
  - `Key()`: returns a defensive copy (prevents external mutation of internal state).
  - `reset()`: slice truncation (`t.k = t.k[:0]`) for reuse without reallocation.

- **Dependencies**
  - Depends on `unstable.Node` and its key iterator API (`Key()`, `Next()`, `Node().Data`).

- **Integration role**
  - Companion state utility for parser/validator passes that need current logical key path during AST walking.

- **Risks / edge cases**
  - `Pop` assumes enough elements exist; malformed traversal ordering could panic via slice underflow.
  - Converts raw key bytes to `string`, so key representation assumes valid textual data.

- **Study notes**
  - Design favors allocation efficiency and encapsulation.
  - Reset-by-truncate pattern suggests high-frequency reuse in parser internals.

---

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/internal/tracker/seen.go`

- **Purpose**
  - Tracks which TOML keys have been seen and with what semantic kind (value/table/array-table).
  - Enforces duplicate/type-consistency rules per TOML spec across top-level expressions and inline structures.

- **Important symbols / configuration**
  - `keyKind` enum: `invalidKind`, `valueKind`, `tableKind`, `arrayTableKind`.
  - `SeenTracker`:
    - `entries []entry`: compact tree-like store.
    - `currentIdx int`: current table context.
  - `entry` fields:
    - topology: `child`, `next` (sibling linked-list via indices),
    - metadata: `name`, `kind`, `explicit`, `kv`.
  - `pool sync.Pool`: temporary `SeenTracker` reuse for inline-table validation.
  - Core methods:
    - `CheckExpression`: dispatch by node kind (`KeyValue`, `Table`, `ArrayTable`).
    - `checkTable`, `checkArrayTable`, `checkKeyValue`: rule enforcement paths.
    - `checkInlineTable`, `checkArray`: recursive validation for nested inline containers.
    - `clear`: clears descendants when revisiting array-table instances.
    - `setExplicitFlag`: promotes implicit kv-created tables to explicit where required.

- **Dependencies**
  - `unstable.Node` API (`Kind`, `Key`, `Value`, `Children`).
  - `bytes.Equal` for key matching (`[]byte` names).
  - `fmt.Errorf` for user-facing TOML validation errors.
  - `sync.Pool` for object reuse and reduced allocations.

- **Integration role**
  - Central semantic guard in TOML decoding pipeline to reject invalid redefinitions and kind mismatches.
  - Handles top-level sequencing semantics and self-contained inline-table checks without polluting parent tracker state.

- **Risks / edge cases**
  - Internal structure uses manual index-linked trees/free-list; correctness depends on `child/next` invariants.
  - `checkArrayTable` error formatting appears argument-swapped in one message (`%s` placeholders vs args), which can produce confusing diagnostics.
  - `clear` recursion depth follows key-tree depth; deeply nested pathological input could stress stack.
  - `pool` object reuse is safe only if reset discipline is preserved (currently done in `checkInlineTable`).

- **Study notes**
  - Not a map-based tracker: favors predictable append/reuse behavior and parent-before-child invariant.
  - Array-table semantics are modeled by clearing descendants, enabling “rediscovery” of keys per array-table element.
  - `kv` + `explicit` flags encode subtle TOML distinction between implicit tables created by dotted keys and explicitly declared tables.

---

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/pelletier/go-toml/v2/internal/tracker/tracker.go`

- **Purpose**
  - Package anchor file only (`package tracker`), no symbols.

- **Important symbols / configuration**
  - None defined here.

- **Dependencies**
  - None directly.

- **Integration role**
  - Likely retained for package structure or historical organization in vendored source.

- **Risks / edge cases**
  - No runtime behavior.

- **Study notes**
  - All substantive logic for this package is in `key.go` and `seen.go`.

