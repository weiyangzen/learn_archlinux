# Research: sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/internal/gdch/gdch.go

Source group: `group-032815-b0bd3e1de20b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/internal/gdch/gdch.go`

**Purpose**
- Implements a GDCH (Google Distributed Cloud Hosted) service-account token provider for `cloud.google.com/go/auth`.
- Reads GDCH credential material, builds a signed JWT subject token, exchanges it at a token endpoint (STS-style token exchange), and returns an `auth.Token`.

**Important symbols / configuration**
- Constants:
  - `GrantType = "urn:ietf:params:oauth:token-type:token-exchange"`
  - `requestTokenType = "urn:ietf:params:oauth:token-type:access_token"`
  - `subjectTokenType = "urn:k8s:params:oauth:token-type:serviceaccount"`
- `gdchSupportFormatVersions`: currently only supports format version `"1"`.
- `Options`:
  - `STSAudience` (required)
  - `Client` (`*http.Client`, required in practice; code mutates its transport)
  - `Logger` (`*slog.Logger`)
- `NewTokenProvider(...)`:
  - Validates format version and `STSAudience`
  - Parses private key via `internal.ParseKey`
  - Loads CA certs from `f.CertPath`
  - Constructs `gdchProvider`
- `gdchProvider.Token(ctx)`:
  - Injects cert pool into HTTP client transport
  - Creates 1-hour ES256 JWT (`jwt.HeaderAlgES256`) with issuer/subject `system:serviceaccount:<project>:<name>` and audience = token URL
  - Posts JSON token exchange request
  - Parses `access_token`, `token_type`, `expires_in`, stores full response as token metadata

**Dependencies**
- Internal auth libs: `cloud.google.com/go/auth`, `internal`, `internal/credsfile`, `internal/jwt`
- Logging helper: `github.com/googleapis/gax-go/v2/internallog`
- Crypto/TLS/X509, HTTP, JSON, time, filesystem (`os.ReadFile`)

**Integration role**
- Vendor auth component in Moby tree, likely used when GDCH credentials are selected by higher-level credential loading.
- Bridges static GDCH key/cert config to runtime OAuth-style access tokens for outbound API calls.
- Provides debug logging hooks for request/response observability.

**Risks / edge cases**
- `Options.Client` is not nil-checked; `Token()` calls `addCertToTransport(g.client, ...)`, which will panic if client is nil.
- `addCertToTransport` mutates shared `http.Client.Transport`; concurrent users of same client may see side effects/races in behavior.
- `loadCertPool` ignores `AppendCertsFromPEM` return value; invalid PEM may silently yield empty pool.
- TLS config replacement sets only `RootCAs`; may override/lose pre-existing TLS client settings on transport.
- Uses `time.Now()` twice (`iat` and expiry), minor drift possible.
- No validation that token response includes non-empty `access_token`/`token_type`.

**Study notes**
- This is a token-exchange flow using a signed JWT as `subject_token`, not direct OAuth client credentials.
- Audience usage is split:
  - JWT `aud` = token endpoint URL
  - Exchange request `audience` = `Options.STSAudience`
- Good candidate for hardening tests:
  - nil client handling
  - PEM parse failure path
  - transport mutation behavior
  - malformed token response validation.

