# Research: sources/virtualization-containers/moby/vendor/golang.org/x/mod/semver/semver.go

Source group: `group-034260-549e9bb73e5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/mod/semver/semver.go`

**Purpose**
- Implements Semantic Versioning 2.0.0 comparison/parsing for Go, with package-specific rules:
- Requires a leading `v` (for example `v1.2.3`).
- Accepts shorthand `vMAJOR` and `vMAJOR.MINOR` as `vMAJOR.0.0` / `vMAJOR.MINOR.0`.

**Important symbols / behavior**
- `parse` + `parsed` struct: core tokenizer/validator (`major`, `minor`, `patch`, `prerelease`, `build`, and `short` fill-in suffix).
- Validation and normalization:
- `IsValid(string) bool`
- `Canonical(string) string`: fills missing parts, strips build metadata.
- Selectors:
- `Major`, `MajorMinor`, `Prerelease`, `Build`.
- Ordering:
- `Compare(v,w) int`: invalid versions sort below valid; all invalid versions compare equal.
- `compareInt`: numeric compare by length then lexical (no int conversion).
- `comparePrerelease`: SemVer prerelease precedence (numeric vs non-numeric, dot identifiers, shorter/longer sequence rules).
- Sorting helpers:
- `ByVersion` (`sort.Interface` style)
- `Sort([]string)`: semantic compare, then `strings.Compare` tie-break for deterministic ordering.

**Dependencies**
- Only Go stdlib: `slices` (for `SortFunc`) and `strings`.
- No external runtime dependencies.

**Integration role**
- Vendored utility layer for semantic version handling inside `golang.org/x/mod` consumers.
- Provides consistent parsing/comparison/canonicalization primitives for higher-level module/version logic elsewhere in vendored code.

**Risks / gotchas**
- Strict `v` prefix: plain `1.2.3` is invalid.
- `Canonical` drops `+build`; callers needing build metadata must preserve original string.
- Invalid versions all compare equal (`Compare` returns `0` for invalid/invalid), which can mask malformed inputs if not prevalidated.
- Rejects numeric identifiers with leading zeros in prerelease segments (SemVer-correct but sometimes surprising).
- Uses `slices.SortFunc` (requires modern Go toolchain support in the vendored environment).

**Study notes**
- Key edge cases to remember:
- `v1` and `v1.2` are valid here (expanded internally).
- `v1.0.0-alpha` `<` `v1.0.0`.
- Numeric prerelease identifiers have lower precedence than non-numeric identifiers.
- `Sort` deterministic tie-break can change ordering among semantically equal-but-textually-different versions (for example differing build metadata).

