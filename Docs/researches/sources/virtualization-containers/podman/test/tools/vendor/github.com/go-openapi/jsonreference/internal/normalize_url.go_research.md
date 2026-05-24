# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/jsonreference/internal/normalize_url.go

Source group: `group-034904-4603984121a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/jsonreference/internal/normalize_url.go`

**Purpose**
- Provides in-place URL canonicalization for `*url.URL` values used by `jsonreference` internals.
- Replaces older `purell`-based normalization with a local, minimal normalization pipeline.

**Important symbols / configuration**
- Constants:
  - `defaultHTTPPort = ":80"`
  - `defaultHTTPSPort = ":443"`
- Regexes:
  - `rxPort`: matches trailing `:<digits>` (optionally ending with `/`) for host-port cleanup.
  - `rxDupSlashes`: collapses repeated `/` in paths.
- Main entrypoint:
  - `NormalizeURL(u *url.URL)`:
    1. `lowercaseScheme`
    2. `lowercaseHost`
    3. `removeDefaultPort`
    4. `removeDuplicateSlashes`
    5. clears `u.RawPath` and `u.RawFragment` (forces re-encoded canonical form from structured fields)

**Dependencies**
- Standard library only: `net/url`, `regexp`, `strings`.
- No external runtime dependency (explicitly avoids relying on unmaintained `purell`).

**Integration role**
- Utility layer for URL/reference equivalence handling in vendored `go-openapi/jsonreference`.
- Helps ensure consistent matching/comparison of references by normalizing superficial URL differences (case, default ports, duplicate slashes, raw encoded fields).

**Risks / edge considerations**
- `removeDefaultPort` relies on regex over `u.Host`; unusual host forms (e.g., IPv6 bracketed literals with ports) depend on how regex interacts with those strings.
- Trailing slash handling in `rxPort` may behave unexpectedly if `Host` contains unconventional formatting.
- Clearing `RawPath`/`RawFragment` intentionally discards original raw escaping detail; safe for canonicalization, but lossy if exact raw representation mattered.

**Study notes**
- Behavior mirrors a subset of `purell.FlagsSafe` + duplicate slash removal, as documented in comments.
- Normalization is intentionally narrow and predictable, not a full RFC3986 normalizer.

