# Research: sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/internal/trustboundary/external_accounts_config_providers.go

Source group: `group-032828-5abf45862b63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/internal/trustboundary/external_accounts_config_providers.go`

**Purpose**
- Parses external account audience strings (workload/workforce pools) and builds a `ConfigProvider` implementation that can produce trust-boundary lookup endpoints and universe domain.

**Important symbols / configuration**
- Endpoint templates:
  - `workloadAllowedLocationsEndpoint`
  - `workforceAllowedLocationsEndpoint`
- Audience regexes:
  - `workloadAudiencePattern`: expects domain + project number + workload pool ID.
  - `workforceAudiencePattern`: expects domain + workforce pool ID.
- Factory:
  - `NewExternalAccountConfigProvider(audience, inputUniverseDomain)`:
    - Detects workload vs workforce audience shape.
    - Validates `inputUniverseDomain` against domain embedded in audience when provided.
    - Returns either `workloadIdentityPoolConfigProvider` or `workforcePoolConfigProvider`.
- Provider methods:
  - `GetTrustBoundaryEndpoint(ctx)` formats endpoint URL.
  - `GetUniverseDomain(ctx)` returns resolved universe domain.

**Dependencies**
- Stdlib only: `context`, `fmt`, `regexp`.
- Relies on `ConfigProvider` interface defined in sibling file (`trust_boundary.go`).

**Integration role**
- Acts as external-account-specific config adapter feeding `DataProvider` logic (in `trust_boundary.go`) with endpoint and universe domain.

**Risks / edge cases**
- Regex-based parsing is strict; any audience format drift fails with `unknown audience format`.
- Universe-domain mismatch hard-fails even if other fields are valid.
- No URL escaping of path segments (`poolID`, `projectNumber`); assumes upstream-safe values.

**Study notes**
- Key behavior is domain resolution precedence: explicit `inputUniverseDomain` wins only if equal to audience domain.
- Workload/workforce selection is entirely derived from audience pattern, not a separate type flag.

---

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/internal/trustboundary/trust_boundary.go`

**Purpose**
- Implements trust-boundary feature toggle, trust-boundary data retrieval, endpoint/config abstractions, caching/fallback behavior, and token metadata injection.

**Important symbols / configuration**
- Feature flag:
  - `GOOGLE_AUTH_TRUST_BOUNDARY_ENABLED` parsed by `isTrustBoundaryEnabled()` (`true/1`, `false/0` only).
  - `IsEnabled()` wraps with `sync.OnceValues` (`isEnabled`) so parsing happens once per process.
- Core interfaces/types:
  - `ConfigProvider`: `GetTrustBoundaryEndpoint`, `GetUniverseDomain`.
  - `AllowedLocationsResponse`: JSON payload with `locations`, `encodedLocations`.
  - `DataProvider`: wraps base `auth.TokenProvider`, fetches and caches trust-boundary data.
- Providers:
  - `serviceAccountConfig` + `NewServiceAccountConfigProvider`.
  - `GCEConfigProvider` + `NewGCEConfigProvider` (lazy metadata fetch + `sync.Once` caches).
- Endpoint template:
  - `serviceAccountAllowedLocationsEndpoint`.

**Dependencies**
- Stdlib: context, net/http, encoding/json, io, sync, slog, env parsing.
- Internal packages:
  - `cloud.google.com/go/auth` (token/provider types),
  - `internal` (`TrustBoundaryData`, defaults/keys/no-op),
  - `internal/retry` (retry/backoff),
  - `internal/transport/headers` (auth header),
  - `gax-go/v2/internallog` (HTTP request/response debug logs).

**Integration role**
- `DataProvider.Token(ctx)` is the integration point: obtains base token, fetches trust-boundary data, stores it in `token.Metadata[internal.TrustBoundaryDataKey]`.
- `ConfigProvider` abstraction allows same fetch/caching logic for SA, GCE, and external-account providers (from sibling file).

**Risks / edge cases**
- `DataProvider` cache (`p.data`) is unsynchronized; concurrent callers may race on reads/writes.
- Retry loop reuses one `http.Request`; safe here (GET, nil body) but notable if behavior changes.
- Non-200 responses include raw body in error (possible sensitive payload exposure in logs/errors).
- Universe domain shortcut: non-default domain always returns no-op trust boundary data; behavior is intentional but could surprise integrators.
- Fetch failure fallback returns stale cached data silently (good availability, weaker freshness).
- `GCEConfigProvider` uses `sync.Once`; transient first-call metadata failure is sticky until process restart.

**Study notes**
- Design prioritizes resilience: retry + stale-cache fallback + no-op path for unsupported universe domains.
- Validation gates are explicit: required client/url/token, required `encodedLocations`, strict env var parsing.
- To understand end-to-end behavior, follow: `Token()` -> `GetTrustBoundaryData()` -> `ConfigProvider` methods -> `fetchTrustBoundaryData()`.

