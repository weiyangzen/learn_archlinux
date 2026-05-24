# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/mod/semver/semver.go

Source group: `group-029118-e79dda5835c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/mod/semver/semver.go`

### Purpose
Implements strict Semantic Versioning (`semver.org`-style) parsing, validation, canonicalization, comparison, and sorting for Go module-style versions.  
Key package-specific rule: versions **must** start with `v` (e.g., `v1.2.3`), and shorthand forms `vMAJOR` / `vMAJOR.MINOR` are accepted.

### Important symbols and behavior
- `type parsed`: internal parse result (`major`, `minor`, `patch`, `short`, `prerelease`, `build`).
- `IsValid(v)`: true only for accepted syntax.
- `Canonical(v)`: normalizes shorthand (`v1` -> `v1.0.0`, `v1.2` -> `v1.2.0`) and removes `+build` metadata.
- `Major(v)`, `MajorMinor(v)`, `Prerelease(v)`, `Build(v)`: extractors with invalid-input empty-string fallback.
- `Compare(v,w)`: semver precedence compare; invalid versions sort below valid ones; two invalid versions compare equal.
- `Sort(list)`: semver sort, then `strings.Compare` tie-break for deterministic ordering of semver-equal strings.
- `Max(v,w)`: deprecated; canonicalizes before picking max.
- Core helpers:
  - Parsing: `parse`, `parseInt`, `parsePrerelease`, `parseBuild`
  - Validation rules: `isIdentChar`, `isBadNum`, `isNum`
  - Ordering: `compareInt`, `comparePrerelease`, `nextIdent`

### Dependencies
- Standard library only:
  - `slices` (for `SortFunc`)
  - `strings` (tie-break compare)

### Integration role
As vendored `golang.org/x/mod/semver`, this is foundational version logic likely used wherever module/version precedence decisions are needed in the containerd vendored tree. It provides a shared, deterministic comparator for filtering, selecting, and ordering versions.

### Risks / edge cases
- Strict `v` prefix rejects otherwise valid semver like `1.2.3`.
- `Canonical` drops build metadata (`+meta`), which is intentional semver-wise but lossy.
- `Compare` treating all invalid versions as equal can hide malformed-version differences unless validated first.
- Numeric identifier leading-zero checks are strict in prerelease and numeric components.
- `Sort` tie-break means semver-equal but text-different inputs (e.g., differing build metadata) get stable lexical ordering, not semantic distinction.

### Study notes
- Precedence logic in `comparePrerelease` follows semver 2.0 rules closely (numeric < non-numeric, dot-identifier walk, shorter/longer handling after shared prefix).
- `compareInt` avoids integer parsing/overflow by length+lexicographic comparison on digit strings.
- `parse` encodes shorthand expansion via `parsed.short`, enabling canonical fill-in without reparsing/reformatting.

