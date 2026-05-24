# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/filters/filters.go

Source group: `group-035622-976df59e4223`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/filters/filters.go`

**Purpose**
Utility layer for parsing and evaluating API filter inputs in Podman’s shared `common` package. It normalizes HTTP `filters` query payloads across Docker-compatible formats and provides reusable match helpers (`labels`, `IDs`, `until` timestamp).

**Important symbols / behavior**
- `ComputeUntilTimestamp(filterValues []string) (time.Time, error)`
  - Requires exactly one value.
  - Uses `timetype.GetTimestamp` and `timetype.ParseTimestamps` to parse flexible timestamp syntax, then returns `time.Unix(...)`.
- `FiltersFromRequest(r *http.Request) ([]string, error)`
  - Reads query key `filters` or legacy `Filters`.
  - Supports two JSON wire formats:
    - Newer: `map[string][]string`
    - Older Docker compat: `map[string]map[string]bool` (only `true` entries retained)
  - Normal output is flattened as `key=value` strings.
- `PrepareFilters(r *http.Request) (map[string][]string, error)`
  - Converts flattened list into `map[key][]values` via `strings.Cut("=")`.
  - Entries missing `=` are dropped.
- `MatchLabelFilters(filterValues, labels) bool`
  - AND semantics across filter entries (all must match).
  - Each filter may be `key` or `key=value`.
  - Supports wildcard matching on key via `matchPattern`.
- `MatchNegatedLabelFilters(filterValues, labels) bool`
  - Inverse logic: returns `false` if any filter matches.
- `matchPattern(pattern, value) bool`
  - Applies only when `pattern` contains `*`.
  - Wraps pattern with leading/trailing `*`, rewrites path separator to `|`, then uses `filepath.Match`.
- `FilterID(id string, filters []string) bool`
  - If filter token is non-hex (`types.NotHexRegex`), treat as regex and test full `id`.
  - If hex-like, use lowercase prefix match (`strings.HasPrefix`).

**Dependencies**
- Stdlib: `encoding/json`, `errors`, `fmt`, `net/http`, `path/filepath`, `regexp`, `strings`, `time`.
- Internal:
  - `go.podman.io/common/libnetwork/types` (`NotHexRegex`)
  - `go.podman.io/common/pkg/timetype` (timestamp parsing)

**Integration role**
- Sits on request boundary for REST/compat APIs.
- Bridges client version differences in filter encoding.
- Feeds downstream resource filtering (containers/images/networks etc.) with normalized structures and predicate helpers.

**Risks / edge cases**
- `FiltersFromRequest` uses `r.Form.Get(...)`; if caller did not parse form/query as expected, behavior depends on upstream request handling.
- In compat map mode, JSON object iteration order is non-deterministic; output slice order is not stable.
- `PrepareFilters` silently ignores malformed filter strings without `=`.
- `FilterID` uses unanchored user regex via `regexp.MatchString`; can be expensive or surprising for broad patterns.
- `matchPattern` separator rewriting (`/` or OS separator to `|`) is non-obvious and could produce unintuitive wildcard outcomes across platforms.

**Study notes**
- This file is mostly normalization + predicate utilities; actual filter key validation appears elsewhere.
- Label matching semantics differ between positive and negated helpers (all-match vs any-hit-fails), important for caller logic.
- ID filtering intentionally supports both short-ID prefix and regex for backward compatibility/user flexibility.

