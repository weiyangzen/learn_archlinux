# Research: sources/virtualization-containers/podman/vendor/golang.org/x/mod/semver/semver.go

Source group: `group-035820-189bc605b911`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/mod/semver/semver.go`

### Purpose
Implements Semantic Versioning 2.0.0 parsing, validation, canonicalization, comparison, and sorting for Go modules, with Go-specific rules: versions must start with `v`, and `vMAJOR` / `vMAJOR.MINOR` are accepted shorthands.

### Important Symbols and Configuration
- `type parsed`: internal parsed representation (`major`, `minor`, `patch`, `short`, `prerelease`, `build`).
- `IsValid(v)`: syntactic validity check via `parse`.
- `Canonical(v)`: normalizes shorthand (`.0`/`.0.0`) and strips build metadata (`+...`).
- `Major(v)`, `MajorMinor(v)`, `Prerelease(v)`, `Build(v)`: field extractors with empty-string-on-invalid behavior.
- `Compare(v, w)`: semver precedence comparator; invalid versions sort below valid ones; two invalids compare equal.
- `Max(v, w)`: deprecated helper that canonicalizes then picks greater.
- `ByVersion`, `Sort(list)`, `compareVersion`: stable ordering utilities, using lexical fallback when semantic comparison is equal.
- Parsing helpers: `parse`, `parseInt`, `parsePrerelease`, `parseBuild`.
- Comparison helpers: `compareInt`, `comparePrerelease`, `nextIdent`.
- Validators: `isIdentChar`, `isBadNum`, `isNum`.

### Dependencies
- Standard library only: `slices` (for `SortFunc`) and `strings` (for lexical tie-break).
- No external runtime dependencies in this file.

### Integration Role
- Vendored utility likely used wherever Podman’s Go dependency graph needs version ordering/normalization.
- Critical for deterministic sorting and precedence decisions in module/version handling.
- `Sort` and `Compare` provide consistent behavior for tooling and any version-gated logic.

### Risks and Edge Cases
- Strict `v` prefix requirement may reject otherwise valid SemVer strings from external systems.
- `Canonical` drops build metadata by design; callers must not rely on `+build` for equality/identity.
- `Compare` treats all invalid strings as equal; if callers need distinct invalid handling, they must pre-validate.
- `MajorMinor` may synthesize missing minor text from parsed values, which can differ from original input formatting expectations.
- Pre-release numeric rules are strict (no leading zeros), matching spec and potentially rejecting lax inputs.

### Study Notes
- Comparison order: `major` → `minor` → `patch` → `prerelease`; build metadata never affects precedence.
- Invalid handling is intentional and explicit in comparator semantics.
- `parse` returns both normalized structure and “short-form” suffix info (`short`) used by `Canonical`.
- `comparePrerelease` closely tracks SemVer spec: numeric identifiers < non-numeric; longer identifier sets win after equal prefix.

