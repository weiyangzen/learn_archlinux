# Research: sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/versions/features.go

Source group: `group-034367-ecf5e38e6f43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/versions/features.go`

**Purpose**
- Provides feature-gating predicates (`AtLeast`, `Before`) over Go file versions.
- Centralizes release-string constants (`Go1_17` … `Go1_27`) to avoid typos.

**Important symbols / configuration**
- `Future = ""`: sentinel meaning “unknown future version”.
- `AtLeast(v, release)`: true for `Future`, otherwise compares language versions via `Compare(Lang(...), Lang(...))`.
- `Before(v, release)`: false for `Future`, otherwise strict less-than comparison.

**Dependencies**
- Relies on package-local `Lang` and `Compare` from `versions.go`.

**Integration role**
- Used by tooling logic to enable/disable behaviors by effective language level without needing full toolchain version semantics.

**Risks**
- `Future` being empty string is intentionally “invalid” for `Compare`; callers must use these helpers (not raw `Compare`) when unknown versions are possible.
- Release constants require maintenance as new Go versions appear.

**Study notes**
- This file encodes policy: unknown future => treat as “new enough” for enabling features and “not old” for disabling checks.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/versions/gover.go`

**Purpose**
- Implements parser/normalizer/comparator for Go version syntax (forked from Go internal logic for compatibility with older toolchains).

**Important symbols / configuration**
- `type gover`: parsed components (`major`, `minor`, `patch`, prerelease `kind`/`pre`) stored as strings to avoid integer overflow.
- `compare(x, y)`: ordering for toolchain-style versions (expects no `go` prefix).
- `lang(x)`: reduces to language version (`1.21.3` -> `1.21`).
- `parse(x)`: strict grammar with nuanced rules:
  - `1` interpreted as `1.0.0`.
  - Missing patch becomes `.0` only for minors `<21`; from 1.21 onward, `1.21` and `1.21.0` are distinct.
  - Disallows prerelease suffixes on patch releases (`1.21.3rc1` invalid).
- `cutInt`, `cmpInt`: numeric string parsing/comparison with no leading-zero allowance.

**Dependencies**
- Only standard library `strings` plus internal helpers.

**Integration role**
- Core engine behind exported APIs in `versions.go` (`Compare`, `Lang`, `IsValid`).

**Risks**
- Subtle semantics around 1.21 transition can surprise consumers.
- Malformed versions collapse to zero `gover{}` and compare equal to each other; misuse may hide invalid input.
- Prerelease ordering relies on lexical `kind` names (`"" < alpha < beta < rc`).

**Study notes**
- String-based numeric handling is deliberate for correctness across extreme test inputs (very large numeric components).

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/versions/types.go`

**Purpose**
- Derives per-file Go version from type-checker metadata.

**Important symbols / configuration**
- `FileVersion(info *types.Info, file *ast.File) string`:
  - Returns `info.FileVersions[file]` if `IsValid`.
  - Otherwise returns `Future`.

**Dependencies**
- Standard `go/ast`, `go/types`.
- Internal `IsValid` and `Future`.

**Integration role**
- Bridges Go type-checking outputs into version-gating decisions used by analyzers/tools.

**Risks**
- If upstream `types.Info.FileVersions` is unset/invalid, this returns `Future`, which may aggressively enable newer-feature paths.
- Behavior depends on callers supplying proper `types.Config.GoVersion` through tooling pipeline (as noted in comments).

**Study notes**
- The comments document a cascade model from newer Go toolchains; this function intentionally avoids using runtime toolchain version as fallback.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/tools/internal/versions/versions.go`

**Purpose**
- Public-facing wrapper API for Go-version operations in this package; clone of `go/versions` behavior for vendored/toolchain-compat reasons.

**Important symbols / configuration**
- `Lang(x string) string`: accepts `go`-prefixed versions; returns normalized language version with `go` prefix or `""` if invalid.
- `Compare(x, y string) int`: compares `go`-prefixed versions; ignores custom `-suffix` (e.g., `-bigcorp`).
- `IsValid(x string) bool`: validity check.
- `stripGo(v string)`: strips toolchain suffix and requires `go` prefix; otherwise returns invalid `""`.

**Dependencies**
- Standard `strings`.
- Internal `compare`, `lang`, `isValid` from `gover.go`.

**Integration role**
- Main entry points consumed by sibling files (`features.go`, `types.go`) and likely external package callers within vendored `x/tools` code.

**Risks**
- Strict requirement for `go` prefix means plain semver-like inputs (`1.21`) are treated invalid.
- Empty string is both “invalid” and reused as `Future` sentinel in higher-level logic; callers must respect helper APIs and semantics.

**Study notes**
- This file separates API ergonomics (`go` prefix, suffix stripping) from core parser/comparator internals, reducing direct misuse of raw compare rules.

