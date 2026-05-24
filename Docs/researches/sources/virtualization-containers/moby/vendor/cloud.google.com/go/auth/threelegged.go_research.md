# Research: sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/threelegged.go

Source group: `group-032811-fb84c3b41de9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/CHANGES.md`

**Purpose**
- Upstream release history for `cloud.google.com/go/auth` (v0.1.0 through v0.19.0), documenting API evolution, bug fixes, and behavior changes relevant to vendored code audits.

**Important symbols/configuration**
- Version anchors and dates (not code symbols) are the key “control points” for compatibility tracking.
- Notable compatibility pivot: `v0.2.0` breaking change moved toward `Credentials` as the core abstraction and reorganized packages (`detect` → `credentials`, derivative flows moved under `credentials`).

**Dependencies and integration signals**
- Repeated dependency bumps: `grpc-go`, `golang.org/x/net`, `google.golang.org/api`, protobuf.
- Strong coupling indicated with transport/auth ecosystem: DirectPath, S2A/mTLS, universe domain, OpenTelemetry wrappers.

**Integration role in repo**
- Serves as a vendored provenance log to explain why auth behavior may differ across moby updates, especially for token refresh, transport defaults, and universe-domain handling.

**Risks**
- Silent behavioral drift despite “bug fix” labels (e.g., refresh behavior, transport fallback logic, DirectPath conditions).
- Breaking migration at `v0.2.0` means downstream code assumptions on old token-provider APIs can fail if mixed with newer patterns.

**Study notes**
- If debugging runtime auth regressions, first map current vendored version to this changelog and check recent entries around:
  - token caching/async refresh,
  - DirectPath/S2A/mTLS,
  - universe domain,
  - OpenTelemetry transport wrappers.

---

## FILE: `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/LICENSE`

**Purpose**
- Standard Apache License 2.0 text governing use, modification, and redistribution of this vendored auth library.

**Important symbols/configuration**
- Legal clauses to track operationally:
  - redistribution conditions (include license, mark modified files, preserve notices),
  - patent grant + patent-termination trigger,
  - warranty/liability disclaimers.

**Dependencies and integration signals**
- No code dependencies; this is a legal dependency artifact for third-party compliance.

**Integration role in repo**
- Establishes legal basis for including and distributing Google auth code inside Moby’s vendor tree.

**Risks**
- Compliance risk if redistribution obligations are missed in downstream packaging.
- Patent-litigation clause can matter for corporate legal review.

**Study notes**
- Ensure release/legal workflows preserve this file and any required NOTICE attributions when shipping derived distributions.

---

## FILE: `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/README.md`

**Purpose**
- High-level usage/index doc for the auth module: install path, common transitive use, and links to key subpackages.

**Important symbols/configuration**
- Canonical module path: `cloud.google.com/go/auth`.
- Entry-point package references:
  - `credentials`,
  - `httptransport`,
  - `grpctransport`,
  - `credentials/idtoken`.

**Dependencies and integration signals**
- Explicitly frames library as typically consumed transitively via Google Go client libraries, not always direct app wiring.

**Integration role in repo**
- Orientation artifact for maintainers reading vendored source; clarifies intended auth construction pathways.

**Risks**
- README is intentionally minimal; relying on it alone can hide nuanced runtime behavior (caching, refresh, auth-style edge cases).

**Study notes**
- For implementation details, jump directly from these package links to code (`auth.go`, transport packages, credentials subpackages) rather than treating README as normative spec.

---

## FILE: `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/auth.go`

**Purpose**
- Core auth primitives:
  - token model (`Token`),
  - provider abstraction (`TokenProvider`),
  - credential container (`Credentials`),
  - cached refresh wrapper (`NewCachedTokenProvider`),
  - 2-legged OAuth JWT flow (`New2LOTokenProvider`),
  - structured token-fetch error type (`Error`).

**Important symbols/configuration**
- `defaultExpiryDelta = 225s`: early-refresh threshold used by validity checks and cache state.
- `Token`:
  - `Value`, `Type`, `Expiry`, `Metadata`;
  - `IsValid()` treats near-expiry as invalid.
- `Credentials`:
  - wraps `TokenProvider` + providers for `ProjectID`, `QuotaProjectID`, `UniverseDomain`;
  - `UniverseDomain` defaults to `googleapis.com`.
- `CachedTokenProviderOptions`:
  - `DisableAutoRefresh`,
  - `ExpireEarly`,
  - `DisableAsyncRefresh`.
- `cachedTokenProvider` state machine:
  - `fresh` / `stale` / `invalid`,
  - async refresh in stale window using `context.Background()`,
  - mutex-guarded cache and refresh flags.
- OAuth2 2LO:
  - `Options2LO` validation requires `Email`, `PrivateKey`, `TokenURL`;
  - builds JWT assertion (`grant_type=urn:ietf:params:oauth:grant-type:jwt-bearer`);
  - parses `access_token` / optional `id_token` / `expires_in`;
  - `UseIDToken` can swap returned token value to `id_token`.
- `Error`:
  - carries `Response`, `Body`, parsed OAuth fields (`error`, `error_description`, `error_uri`);
  - `Temporary()` marks 500/503/408/429 as retryable.

**Dependencies**
- Internal packages: `cloud.google.com/go/auth/internal`, `internal/jwt`.
- Logging: `github.com/googleapis/gax-go/v2/internallog`, optional `slog`.
- Standard HTTP/URL/JSON/time/sync primitives.

**Integration role in repo**
- Foundational auth layer likely consumed by higher-level transport and credential packages in vendor tree; central to token lifecycle and credential metadata resolution.

**Risks**
- Async refresh drops refresh errors (`isRefreshErr` gate) until token becomes invalid; may delay surfacing credential issues.
- `tokenBlocking` lock is held while calling underlying `tp.Token(ctx)`; long network calls can serialize callers.
- `Token.Metadata` is `map[string]interface{}` with unchecked JSON decode for optional fields; type assertions must be defensive.
- `NewCredentials` does not validate nil `opts` (caller responsibility).

**Study notes**
- When diagnosing auth latency or stale-token incidents, inspect `cachedTokenProvider` state transitions and option combinations (`DisableAsyncRefresh`, `DisableAutoRefresh`, custom `ExpireEarly`).
- For unexpected token type/content, verify `UseIDToken` and server response fields.

---

## FILE: `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/threelegged.go`

**Purpose**
- Implements 3-legged OAuth2 provider logic:
  - refresh-token flow,
  - optional interactive authorization-code flow via custom handler,
  - PKCE parameter support,
  - token exchange parsing across JSON and form-encoded responses.

**Important symbols/configuration**
- `Options3LO` key fields:
  - required: `ClientID`, `AuthURL`, `TokenURL`, `AuthStyle`,
  - conditional required: `ClientSecret` and `RefreshToken` unless `AuthHandlerOpts` is used.
- `Style` usage:
  - `StyleInParams`: send `client_id/client_secret` in body,
  - `StyleInHeader`: send via Basic auth header.
- `AuthorizationHandlerOptions`:
  - `Handler`, `State`, optional `PKCEOpts`.
- `authCodeURL(...)` builds consent URL with scopes/state and PKCE challenge fields.
- `New3LOTokenProvider(...)` returns cached provider with early-expiry configuration.
- `fetchToken(...)`:
  - sends form POST,
  - parses by response `Content-Type`:
    - form/plain query format or JSON,
  - surfaces OAuth errors even if HTTP 200 and `error` field exists,
  - returns access token + possible rotated refresh token.

**Dependencies**
- Uses same internal request helper: `internal.DoRequest`.
- Logging through `internallog` + optional `slog`.
- Standard net/http/url/mime/json/time libs.

**Integration role in repo**
- Complements `auth.go` with end-user OAuth consent/refresh workflows; intended for scenarios not covered by service-account 2LO and for interactive/user delegated access.

**Risks**
- `authCodeURL` loop appears to do `v.Set(k, v.Get(k))` for incoming `values`; this does not copy provided values (likely no-op/bug-like behavior for custom auth URL params).
- `tokenProvider3LO` is explicitly not concurrency-safe alone; safety depends on wrapping cache provider behavior.
- `StyleUnknown` hard-fails validation; misconfig leads to immediate init errors.
- Refresh-token rotation handling updates in-memory only; persistence is caller concern.

**Study notes**
- For auth failures with nonstandard OAuth servers, `fetchToken`’s dual parser and error-field logic is the critical path to inspect.
- If using interactive flows, verify `State` matching and PKCE verifier/challenge pairing end-to-end.

