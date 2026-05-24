# Research: sources/virtualization-containers/moby/daemon/server/httputils/contenttype/contenttype_test.go

Source group: `group-032641-d12506b782d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/server/httputils/contenttype/contenttype.go`

**Purpose**
- Provides content-type negotiation helpers for HTTP handlers in Moby daemon server utilities.
- Splits behavior into:
  - `MatchAcceptStrict`: exact-match-only selection from `Accept`.
  - `Negotiate`: wildcard-aware negotiation via shared Go helper logic.

**Important symbols / behavior**
- `MatchAcceptStrict(requestHeaders http.Header, offers []string) string`
  - Returns `""` when `Accept` missing.
  - Parses `Accept` via `header.ParseAccept`.
  - Ignores wildcard ranges implicitly by requiring `spec.Value == offer`.
  - Ignores `q=0`.
  - Chooses highest `q`; ties preserve earlier `offers` entry due to outer-loop order and strict `>` update check.
- `Negotiate(requestHeaders, offers, defaultOffer) string`
  - Wraps headers into synthetic `http.Request`.
  - Delegates to `httputil.NegotiateContentType`, including wildcard/specificity/default fallback semantics.

**Dependencies**
- Stdlib: `net/http`.
- External:
  - `github.com/golang/gddo/httputil`
  - `github.com/golang/gddo/httputil/header`

**Integration role**
- Sits in daemon HTTP utility layer as a reusable decision point for response media type selection.
- Likely used where strict API media-type gating is needed (`MatchAcceptStrict`) vs conventional HTTP negotiation (`Negotiate`).

**Risks / edge cases**
- `MatchAcceptStrict` is intentionally non-RFC-flexible for wildcards; callers expecting `*/*` / `type/*` acceptance will get no match.
- Matching is exact string equality; parameterized media types (for example `application/json; charset=utf-8`) will not match plain `application/json` unless parser normalizes to bare value.
- Behavior relies on `header.ParseAccept` details (duplicate entries, q parsing); implementation changes upstream could alter outcomes.

**Study notes**
- This file encodes two distinct policies: strict explicit API contract vs standard content negotiation. Call-site intent must choose correctly.
- Tie-breaking is deterministic and offer-order-driven, which is useful for stable API behavior.

---

## `sources/virtualization-containers/moby/daemon/server/httputils/contenttype/contenttype_test.go`

**Purpose**
- Validates strict matcher semantics and wrapper negotiation behavior.
- Documents expected policy differences between strict matching and wildcard-aware negotiation.

**Important symbols / coverage**
- `TestMatchAcceptStrict`
  - Covers: missing header, no match, wildcard ignored (`*/*`, `application/*`), exact match, `q=0`, highest `q`, tie-break by offer order, duplicate media type entries.
  - Uses `t.Parallel()` per subtest, showing no shared mutable state.
- `negotiateContentTypeTests` + `TestNegotiateContentType`
  - Ported/derived canonical cases (noted Go Authors copyright block).
  - Exercises wildcard, specificity, and offer-order behavior through `contenttype.Negotiate`.

**Dependencies**
- Stdlib: `net/http`, `testing`.
- Internal under test: `github.com/moby/moby/v2/daemon/server/httputils/contenttype`.

**Integration role**
- Acts as executable spec for content negotiation contracts used by daemon HTTP endpoints.
- Guards against regressions when changing helper logic or updating external negotiation packages.

**Risks / gaps**
- No explicit case here for `defaultOffer` fallback in `Negotiate` when no matches (though some tests use empty default and expect empty).
- No explicit parameterized media-type strict-match tests (for example with `charset`) in `MatchAcceptStrict`.
- Since `Negotiate` delegates external code, tests are critical to detect behavior shifts from dependency updates.

**Study notes**
- Test suite clearly separates “strict explicit accept only” from “HTTP-standard negotiation”.
- Offer ordering is intentionally policy-significant in both pathways under certain tie conditions.

