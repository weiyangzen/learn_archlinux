# Research: sources/virtualization-containers/containerd/vendor/github.com/prometheus/client_golang/internal/github.com/golang/gddo/httputil/negotiate.go

Source group: `group-028956-c04b67a27ffe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/prometheus/client_golang/internal/github.com/golang/gddo/httputil/negotiate.go`

### Purpose
Implements server-side `Accept-Encoding` negotiation: selects the best encoding from a provided offer list based on request header quality (`q`) values, with stable tie-breaking by offer order.

### Important symbols / behavior
- `NegotiateContentEncoding(r *http.Request, offers []string) string`
- Initializes:
  - `bestOffer := "identity"` (default fallback per HTTP semantics)
  - `bestQ := -1.0` (ensures any valid parsed `q` can win)
- Parses header via:
  - `specs := header.ParseAccept(r.Header, "Accept-Encoding")`
- Selection rule:
  - Accepts match when `spec.Value == "*" || spec.Value == offer`
  - Updates only when `spec.Q > bestQ` (strictly greater), so equal `q` keeps earlier offer (documented preference)
- Final rejection rule:
  - If best quality is exactly `0`, returns `""` (nothing acceptable)

### Dependencies
- Standard library: `net/http` (`*http.Request`, headers)
- Internal vendored parser:
  - `github.com/prometheus/client_golang/internal/github.com/golang/gddo/httputil/header`
  - Specifically `ParseAccept`, which must provide parsed values and `Q`.

### Integration role
This helper is part of vendored HTTP utility logic used by Prometheus client internals. It centralizes content-encoding negotiation so callers can map the chosen encoding to compression handlers or skip compression when `""` is returned.

### Risks / edge cases
- Behavior depends heavily on `ParseAccept` correctness (token parsing, default `q`, malformed input handling).
- Uses strict `>` for comparison, so ordering in `offers` controls ties; changing offer order changes runtime behavior.
- Returns `"identity"` by default even if it was not explicitly in `offers`; this is intentional fallback unless a `q=0` winner forces empty.
- Wildcard `*` can select any offered encoding, potentially preferring a broad match over later specific equal-`q` matches due to strict comparison.

### Study notes
- Tie-breaking is implemented implicitly by loop order plus strict `>`.
- `bestQ == 0` post-check is key: it converts “best match explicitly unacceptable” into no encoding (`""`), overriding `"identity"` fallback.
- Useful to compare with content-type negotiation helpers to see whether they share the same tie and fallback semantics.

