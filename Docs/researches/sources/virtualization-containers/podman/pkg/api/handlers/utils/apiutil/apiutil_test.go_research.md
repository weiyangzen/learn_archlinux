# Research: sources/virtualization-containers/podman/pkg/api/handlers/utils/apiutil/apiutil_test.go

Source group: `group-034670-5ef1793a8643`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/pkg/api/handlers/utils/apiutil/apiutil.go`

- **Purpose**
  - Central API-version gate for Podman HTTP handlers (`!remote` build): detects libpod routes and validates `{version}` path vars against semver constraints.
- **Important symbols / config**
  - `ErrVersionNotGiven`, `ErrVersionNotSupported`: sentinel errors used by handlers for status mapping.
  - `IsLibpodRequest`, `IsLibpodLocalRequest`: route-shape checks via URL segment positions.
  - `SupportedVersion(r, condition)`: core validator.
    - Reads `mux.Vars(r)["version"]`.
    - `url.PathUnescape` then `semver.ParseTolerant`.
    - Applies `semver.ParseRange(condition)` and returns `ErrVersionNotSupported` if out of range.
  - `SupportedVersionWithDefaults(r)`: builds range from Podman version tables:
    - Tree defaults to `version.Compat`, switches to `version.Libpod` when `IsLibpodRequest(r)`.
    - Condition format: `>=minimal <=current`.
- **Dependencies**
  - External: `github.com/blang/semver/v4`, `github.com/gorilla/mux`.
  - Internal: `go.podman.io/podman/v6/version` for API min/current per tree.
- **Integration role**
  - Shared utility for endpoint handlers to enforce client/server API compatibility consistently and produce stable error classes.
- **Risks / caveats**
  - Route detection uses `r.URL.String()` + `strings.Split`; query strings or unusual URL forms can affect segment assumptions (path-only parsing would be stricter).
  - Requires mux variable injection; missing route var yields `ErrVersionNotGiven`.
  - `ParseTolerant` is permissive by design; acceptable but broader than strict semver.
- **Study notes**
  - This file is the compatibility boundary between HTTP routing and API contract version tables.
  - Good follow-up: inspect all callers to verify error-to-HTTP mapping consistency.

## `sources/virtualization-containers/podman/pkg/api/handlers/utils/apiutil/apiutil_test.go`

- **Purpose**
  - Validates happy-path and rejection behavior for version checks via HTTP-style handler flows.
- **Important tests**
  - `TestSupportedVersion`: current libpod API version passes `SupportedVersionWithDefaults` (`200`, body `"OK"`).
  - `TestUnsupportedVersion`: extreme high version (`999.999.999`) is rejected (`400`, `ErrVersionNotSupported` body).
  - `TestEqualVersion`: explicit exact-match range (`==1.30.0`) passes `SupportedVersion` (`200`, body `http.StatusText(200)` i.e. `"OK"`).
- **Dependencies**
  - `net/http`, `httptest`, `testing`, `gorilla/mux`, internal `version` package.
- **Integration role**
  - Serves as behavioral contract for handler-level status translation from utility errors.
- **Risks / gaps**
  - No coverage for:
    - missing version var (`ErrVersionNotGiven`),
    - malformed/escaped invalid version,
    - invalid semver range expression,
    - compat vs libpod tree selection differences,
    - `IsLibpodLocalRequest`.
  - Each test duplicates handler switch logic; helper extraction could reduce drift.
- **Study notes**
  - Tests confirm sentinel-error semantics are intended for caller-side HTTP status decisions, not direct response writing in utility layer.

