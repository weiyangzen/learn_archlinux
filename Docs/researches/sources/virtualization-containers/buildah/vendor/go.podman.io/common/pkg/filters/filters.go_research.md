# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/filters/filters.go

Source group: `group-027915-ba703a419b56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/filters/filters.go`

- **Purpose:** Shared filter utilities for Podman/Buildah-compatible HTTP APIs. It normalizes incoming `filters` query params, parses `until` timestamps, and provides reusable matching helpers for labels and IDs.

- **Important symbols/configuration:**
  - `ComputeUntilTimestamp(filterValues []string)`: requires exactly one `until` value; uses Podman `timetype` parsing and returns `time.Time`.
  - `FiltersFromRequest(r *http.Request)`: accepts both Docker-era JSON shapes:
    - `map[string]map[string]bool` (legacy)
    - `map[string][]string` (current)
    - Supports both query keys `filters` and `Filters`.
  - `PrepareFilters(r *http.Request)`: converts `[]string{"k=v"}` into `map[string][]string`.
  - `MatchLabelFilters` / `MatchNegatedLabelFilters`: positive/negative label filter evaluation with optional wildcard key matching.
  - `FilterID(id, filters)`: if filter token looks non-hex, treat as regex; otherwise do lowercase prefix match for hex-like IDs.
  - `matchPattern`: wildcard matching via `filepath.Match` after separator normalization.

- **Dependencies:**
  - Stdlib: `encoding/json`, `net/http`, `strings`, `regexp`, `path/filepath`, `time`.
  - Podman common libs:
    - `go.podman.io/common/pkg/timetype` for timestamp parsing semantics.
    - `go.podman.io/common/libnetwork/types` for `NotHexRegex` heuristic.

- **Integration role:** Likely called by REST handlers before listing/filtering containers/images/networks. It acts as a compatibility boundary between client-provided Docker-style filter JSON and internal libpod filter evaluation.

- **Risks / edge cases:**
  - `regexp.MatchString` is run on user-supplied patterns; invalid regex is silently ignored (no match), and expensive regex could impact performance.
  - `matchPattern` ignores `filepath.Match` errors.
  - Label matching uses glob-like key behavior only when `*` is present; semantics may be surprising.
  - `r.Form.Get(...)` behavior depends on request form parsing state; relies on Go’s form handling path.
  - `ComputeUntilTimestamp` hard-fails on multiple values, which is strict but can reject ambiguous client input.

- **Study notes:**
  - Verify API parity with Docker filter behavior for both JSON formats and `Filters` vs `filters`.
  - Add/inspect tests for malformed regex, malformed glob patterns, and multi-value `until`.
  - Confirm intended case-sensitivity for label keys/values and ID-prefix matching behavior.

