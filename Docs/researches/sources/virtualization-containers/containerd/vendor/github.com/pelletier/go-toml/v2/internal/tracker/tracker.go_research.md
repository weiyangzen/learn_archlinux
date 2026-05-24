# Research: sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/internal/tracker/tracker.go

Source group: `group-028948-25a0f32d0a32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/internal/tracker/key.go`
- **Purpose:** Maintains the current TOML key path (`[]string`) while walking AST nodes.
- **Important symbols:**
  - `KeyTracker.k`: stack-like key path storage.
  - `UpdateTable` / `UpdateArrayTable`: reset path then push full table key.
  - `Push` / `Pop`: append/remove one segment per key-part from `unstable.Node.Key()` iterator.
  - `Key()`: returns a defensive copy of current path.
  - `reset()`: truncates stack to zero length.
- **Dependencies:** `github.com/pelletier/go-toml/v2/unstable` for node/key iteration.
- **Integration role:** Lightweight traversal state helper likely used by parser/validator logic that needs current dotted key context.
- **Risks:** `Pop` assumes push/pop symmetry; malformed call order can slice-underflow panic. No internal guardrails.
- **Study notes:** Simple, allocation-conscious state object; copy-on-read in `Key()` avoids accidental external mutation.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/internal/tracker/seen.go`
- **Purpose:** Enforces TOML key uniqueness/type rules across top-level expressions (`key=value`, `[table]`, `[[array-table]]`) and nested inline structures.
- **Important symbols/configuration:**
  - `keyKind` enum: `valueKind`, `tableKind`, `arrayTableKind`.
  - `SeenTracker.entries`: compact tree/adjacency structure of visited keys.
  - `entries[0]`: reserved root plus freelist head via `next`.
  - `currentIdx`: current table scope for relative key-value insertion.
  - `CheckExpression`: dispatcher by node kind.
  - `checkTable`, `checkArrayTable`, `checkKeyValue`: core TOML semantic checks.
  - `clear`: removes descendants for repeated `[[array-table]]` branches.
  - `setExplicitFlag`: converts implicit table paths created by key-values into explicit, blocking later conflicting explicit table definitions.
  - `sync.Pool` usage in `checkInlineTable` for temporary trackers.
- **Dependencies:** `bytes` (key compare), `fmt` (errors), `sync` (pool), `unstable` AST API (`Kind`, `Key`, `Children`, `Value`).
- **Integration role:** Central semantic validator during AST walk in vendored `go-toml` parser pipeline; prevents duplicate keys, type mismatches, and illegal redefinitions per TOML rules.
- **Risks:**
  - Not inherently thread-safe per tracker instance (mutable shared state).
  - Recursive `clear`/`setExplicitFlag` could deepen stack on very deep inputs.
  - Error formatting bug in `checkArrayTable`: placeholder arguments appear swapped in `"key %s already exists as a %s..."`, likely producing confusing diagnostics.
  - Logic relies on AST ordering assumptions documented in comments.
- **Study notes:** Data structure is optimized for parser hot-paths (linked children, freelist reuse, minimal allocations) rather than readability.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/pelletier/go-toml/v2/internal/tracker/tracker.go`
- **Purpose:** Package-level declaration and docstring for `tracker`.
- **Important symbols/configuration:** No runtime symbols beyond package documentation.
- **Dependencies:** None in this file.
- **Integration role:** Defines package boundary for tracker utilities used by TOML AST processing internals.
- **Risks:** None in isolation.
- **Study notes:** Pure organizational file; behavior is entirely in sibling files.

