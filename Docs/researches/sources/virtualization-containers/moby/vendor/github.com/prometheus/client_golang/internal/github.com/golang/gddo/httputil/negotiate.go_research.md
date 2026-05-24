# Research: sources/virtualization-containers/moby/vendor/github.com/prometheus/client_golang/internal/github.com/golang/gddo/httputil/negotiate.go

Source group: `group-033892-28d6fbd5ba63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/prometheus/client_golang/internal/github.com/golang/gddo/httputil/negotiate.go`

### Purpose
Implements content-encoding negotiation for HTTP requests by selecting the best encoding offer based on `Accept-Encoding` quality (`q`) values.

### Important symbols / configuration
- `NegotiateContentEncoding(r *http.Request, offers []string) string`
- Defaults:
  - `bestOffer := "identity"` (no compression fallback)
  - `bestQ := -1.0` (ensures first valid match can win)
- Uses parsed header specs from `header.ParseAccept(r.Header, "Accept-Encoding")`.
- Matching rule: offer matches when spec value is `*` or exact offer.
- Tie behavior: only strictly greater `q` (`spec.Q > bestQ`) replaces current best, so earlier `offers` entries win on equal `q`.
- If winning `q` is exactly `0`, returns `""` (nothing acceptable).

### Dependencies
- Standard library: `net/http` for request/header access.
- Internal vendored parser: `github.com/prometheus/client_golang/internal/github.com/golang/gddo/httputil/header` for `Accept-*` parsing and `q` extraction.

### Integration role
This is a low-level helper in vendored HTTP utility code used by upstream client/server components to choose a response `Content-Encoding` compatible with caller preferences.

### Risks / edge cases
- No explicit special-case for `identity;q=0` beyond generic handling; correctness depends on `ParseAccept` output and ordering.
- Only exact token or wildcard matching; no normalization logic is shown here.
- If `offers` is empty, returns `"identity"` unless parsed specs force `bestQ == 0` via a match path (which cannot happen without offers), so caller policy matters.
- Selection quality depends entirely on parsed spec order and `q` parsing accuracy in dependency.

### Study notes
- This function is deterministic and order-sensitive by design (offer list priority on equal `q`).
- Good companion reading: the vendored `header.ParseAccept` implementation to verify how absent headers, malformed values, and implicit `identity` behavior are represented.

