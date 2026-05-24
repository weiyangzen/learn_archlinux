# Research: sources/virtualization-containers/moby/vendor/github.com/coreos/go-semver/semver/semver.go

Source group: `group-033260-617adec0466b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/coreos/go-semver/semver/semver.go`

- **Purpose**
  - Implements SemVer parsing, formatting, comparison, serialization, and version bump helpers for `Major.Minor.Patch[-pre][+meta]`.

- **Important symbols**
  - `type Version { Major, Minor, Patch int64; PreRelease; Metadata }`: core model.
  - `NewVersion`, `Set`: parse and validate from string.
  - `String`: canonical string rendering.
  - `Compare`, `Equal`, `LessThan`: ordering logic.
  - `recursivePreReleaseCompare`: SemVer prerelease precedence handling (numeric vs non-numeric, segment-by-segment).
  - `MarshalJSON`/`UnmarshalJSON`, `UnmarshalYAML`: wire-format integration.
  - `BumpMajor/Minor/Patch`: mutation helpers that also clear prerelease/metadata.
  - `reIdentifier` + `validateIdentifier`: syntax check for prerelease/metadata tokens.

- **Dependencies**
  - Stdlib only: `bytes`, `errors`, `fmt`, `regexp`, `strconv`, `strings`.

- **Integration role**
  - Vendored utility layer likely used across Moby/vendor codepaths wherever semantic version parsing and ordering is needed (feature gates, compatibility checks, sorting/releases).

- **Risks / edge cases**
  - Core numeric fields can parse negative values (e.g. `1.-1.0`) because no explicit non-negative check.
  - Prerelease numeric identifiers with leading zeros appear accepted (`01`) though SemVer 2.0 disallows them.
  - `UnmarshalJSON` accepts empty string (`""`) as no-op, which may mask invalid/missing input.
  - `Must` panics on parse errors; safe only when caller controls input.
  - Uses recursion for compare; practically fine due to tiny segment counts.

- **Study notes**
  - Parsing order: split metadata (`+`) first, then prerelease (`-`), then parse dotted triple.
  - Build metadata is validated/saved but intentionally ignored in precedence (SemVer-compliant behavior).
  - Prerelease precedence logic matches SemVer’s numeric < alphanumeric rule.

---

### `sources/virtualization-containers/moby/vendor/github.com/coreos/go-semver/semver/sort.go`

- **Purpose**
  - Adapts `[]*Version` to Go’s `sort.Interface` and provides a convenience `Sort` function.

- **Important symbols**
  - `type Versions []*Version` with `Len`, `Swap`, `Less`.
  - `Sort(versions []*Version)` delegates to `sort.Sort`.

- **Dependencies**
  - Stdlib `sort`; relies on `Version.LessThan` from `semver.go`.

- **Integration role**
  - Enables deterministic ordering of semver collections in calling code without repeating comparator glue.

- **Risks / edge cases**
  - Nil elements in `[]*Version` will panic on `Less` (`s[i].LessThan(*s[j])`).
  - Sort is not stable (`sort.Sort`), so equal versions may reorder.

- **Study notes**
  - Ordering semantics are fully inherited from `Version.Compare`; any parser/comparator caveat in `semver.go` applies directly to sort behavior.

