# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/constraint/constraint.go

Source group: `group-033797-df8e2e8a6e55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/constraint/constraint.go`

### Purpose
Implements parsing and evaluation of Swarm node placement constraints (e.g., `node.role==manager`, `node.labels.zone!=us-east`) and checks whether a given `api.Node` satisfies all constraints.

### Important symbols and configuration
- `Constraint` struct:
  - `key` (constraint field), `operator` (`eq`/`noteq`), `exp` (expected value).
- Constants:
  - `NodeLabelPrefix = "node.labels."`
  - `EngineLabelPrefix = "engine.labels."`
- Operators:
  - Only `==` and `!=` are accepted (`operators = []string{"==", "!="}`).
- Validation regex:
  - `alphaNumeric` validates keys.
  - `valuePattern` validates values; intentionally blocks operator-like chars (`>`, `<`, `~`) while allowing many punctuation chars.
- Core funcs:
  - `Parse([]string) ([]Constraint, error)`: parse and validate textual expressions.
  - `(*Constraint).Match(...string) bool`: case-insensitive equality/inequality against one or more candidates.
  - `NodeMatches([]Constraint, *api.Node) bool`: evaluates all constraints against node fields, labels, engine labels, role, platform, and IP/CIDR membership.

### Dependencies
- Stdlib: `fmt`, `net`, `regexp`, `strings`.
- SwarmKit API: `github.com/moby/swarmkit/v2/api` (`api.Node` and nested fields).

### Integration role
This is a scheduler/manager-side filtering primitive: it converts user/service constraint strings into typed predicates and enforces them against node metadata during placement decisions.

### Risks / edge cases
- Unknown keys cause hard failure (`NodeMatches` returns `false`), which is strict but may surprise users.
- Missing node metadata is treated as empty string; `!=` constraints may pass unintentionally for absent fields.
- Key matching is case-insensitive for prefixes/known keys, but label lookup key itself is case-sensitive; mixed-case label names can be tricky.
- IP handling is special-cased:
  - supports exact IP and CIDR.
  - malformed IP/CIDR expression makes the whole node non-matching.
- `Parse` accepts only first detected operator occurrence; malformed strings with extra operators may parse unexpectedly depending on placement.

### Study notes
- Constraint semantics are AND across all entries.
- Matching is exact string equality (case-insensitive), not glob/regex (explicit TODO mentions potential future revisit).
- Placement behavior for labels depends on map lookup defaults (`missing key -> ""`) combined with inequality logic.

