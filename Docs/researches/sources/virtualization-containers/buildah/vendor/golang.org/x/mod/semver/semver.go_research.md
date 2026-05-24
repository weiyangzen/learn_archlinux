# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/mod/semver/semver.go

Source group: `group-028089-ea81f1538b1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/golang.org/x/mod/semver/semver.go`

### Purpose
Implements Semantic Versioning (SemVer) parsing, validation, canonicalization, comparison, and sorting for Go modules, with Go-specific constraints:
- Requires leading `v` (for example `v1.2.3`)
- Accepts shorthand `vMAJOR` and `vMAJOR.MINOR` as `vMAJOR.0.0` / `vMAJOR.MINOR.0`

### Important Symbols / Behavior
- `type parsed`: internal parsed representation (`major`, `minor`, `patch`, `short`, `prerelease`, `build`)
- `IsValid(v)`: strict validity check
- `Canonical(v)`: fills missing minor/patch, strips build metadata (`+...`), returns `""` if invalid
- `Major(v)`, `MajorMinor(v)`, `Prerelease(v)`, `Build(v)`: extractors
- `Compare(v,w)`: SemVer precedence compare; invalid versions are ordered below valid ones, and invalid==invalid
- `Max(v,w)`: deprecated helper using canonicalized compare
- `ByVersion` + `Sort(list)`: deterministic sorting by `Compare`, then lexical fallback (`strings.Compare`)
- Parsing helpers:
  - `parse`, `parseInt`, `parsePrerelease`, `parseBuild`
  - identifier/number checks: `isIdentChar`, `isBadNum`, `isNum`
- Comparison helpers:
  - `compareInt`: numeric-string compare without int conversion (length then lexical)
  - `comparePrerelease`: exact SemVer prerelease precedence rules
  - `nextIdent`: dot-segment iterator

### Dependencies
- Standard/library-in-tree only:
  - `slices` (`slices.SortFunc`) for sort implementation
  - `strings` for lexical tiebreak compare
- No external runtime dependencies beyond Go std/x packages vendored in repo.

### Integration Role
Core utility likely used anywhere Buildah/vendor code needs:
- module or toolchain version ordering
- stable selection of max/newest compatible versions
- canonical normalization before storing/comparing versions

Because it is vendored under `golang.org/x/mod/semver`, it provides upstream-consistent behavior for module-style version semantics.

### Risks / Edge Cases
- Leading `v` is mandatory; plain `1.2.3` is invalid here.
- `Canonical` removes build metadata; callers needing `+build` must preserve original separately.
- Invalid inputs collapse in comparison behavior (all invalid compare equal), which may hide malformed-version distinctions.
- Numeric parsing/comparison is string-based; correctness depends on strict no-leading-zero checks (implemented).
- Prerelease comparison is subtle; behavior is spec-driven but easy to mis-assume in downstream code.

### Study Notes
- `parse` is the single source of truth for validity and shorthand expansion signaling (`short`).
- `comparePrerelease` is the key logic to review for SemVer precedence correctness.
- Sorting is intentionally stable in ordering ties via lexical fallback, useful for deterministic outputs when semantic precedence is equal.

