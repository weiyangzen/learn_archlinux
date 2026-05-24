# Research: sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/internal/externalaccount/programmatic_provider.go

Source group: `group-032813-373442117207`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `aws_provider.go`
**Purpose**
Implements AWS external-account subject token generation for Google STS by creating a SigV4-signed `GetCallerIdentity` request and serializing it into the URL-escaped JSON format expected by GCP STS.

**Important symbols/config**
- `awsSubjectProvider`: main provider; sources region/credentials from programmatic provider, env vars, or AWS metadata.
- `subjectToken(ctx)`: orchestrates IMDSv2 token fetch (optional), AWS credential/region resolution, request signing, and JSON serialization.
- `awsRequestSigner`: performs AWS SigV4 (`AWS4-HMAC-SHA256`) canonical request/signature generation.
- Env vars: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`, `AWS_REGION`, `AWS_DEFAULT_REGION`.
- Metadata controls: `IMDSv2SessionTokenURL`, `RegionURL`, `CredVerificationURL`, `RegionalCredVerificationURL`.
- `shouldUseMetadataServer()`: metadata is used when programmatic provider is absent and env-based region/creds are incomplete.

**Dependencies**
- Internal HTTP helpers: `internal.DoRequest`, `internal.ReadAll`.
- Logging: `internallog.HTTPRequest/HTTPResponse`, `slog`.
- Shared `Now()` function from package for time/signing determinism in tests.

**Integration role**
Selected by `newSubjectTokenProvider` for AWS credential sources or programmatic AWS provider; feeds generated subject token into STS exchange in `tokenProvider.Token`.

**Risks**
- Region parsing strips last char from metadata zone (`us-east-2b` -> `us-east-2`); malformed body could yield wrong/empty region.
- Header canonicalization/signature correctness is sensitive; subtle deviations can break auth.
- Relies on metadata endpoints and configured URLs; outages/misconfig produce auth failures.
- Potential credential exposure risk via debug logs if logging level is too permissive (request/response metadata logging enabled).

**Study notes**
- Understand the exact GCP requirement: subject token is escaped JSON of signed AWS request, not raw AWS creds.
- Trace precedence order: programmatic provider > env vars > metadata endpoints.

---

### `executable_provider.go`
**Purpose**
Implements external subject token retrieval by executing a local command, parsing its JSON response, and optionally using a cached output file.

**Important symbols/config**
- `executableSubjectProvider`: fields `Command`, `Timeout`, `OutputFile`, `opts`, `env`.
- Gate: requires `GOOGLE_EXTERNAL_ACCOUNT_ALLOW_EXECUTABLES=1`.
- Response schema: `executableResponse` (`version`, `success`, `token_type`, `expiration_time`, token fields, error fields).
- Supported token types: JWT, ID token, SAML2.
- Timeout bounds enforced upstream: default 30s; allowed 5s–120s.
- `nonCacheableError`: marks expired token / executable-declared failure so cache is ignored and command is retried.

**Dependencies**
- OS process execution via `os/exec`.
- Internal file reads via `internal.ReadAll`.
- Regex extraction of impersonated SA email from impersonation URL.

**Integration role**
Chosen by `newSubjectTokenProvider` when credential source has `executable`; provides subject token to STS exchange.

**Risks**
- Command execution surface is high risk; env guard mitigates accidental execution but not malicious command config.
- `strings.Fields(command)` is simplistic (quoting/escaping edge cases).
- If executable writes unexpected JSON or stale cache, token acquisition fails.
- Returns trimmed stderr when stdout empty; tooling may accidentally output token to stderr (works but fragile convention).

**Study notes**
- Cache behavior is nuanced: malformed cache is hard error; expired/failure cache is soft-miss.
- Environment contract passed to executable is central for interoperability.

---

### `externalaccount.go`
**Purpose**
Core orchestration for external account credentials: validates options, chooses subject-token provider, exchanges subject token at Google STS, and optionally wraps service-account impersonation.

**Important symbols/config**
- `Options`: full configuration (audience, token type/URL, credential source, providers, impersonation, scopes, workforce project, universe domain, client/logger).
- Validation:
  - `Audience` and `SubjectTokenType` required.
  - Exactly one of `CredentialSource`, `SubjectTokenProvider`, `AwsSecurityCredentialsProvider`.
  - Workforce project only for workforce-pool audiences.
- `resolveTokenURL()`: defaults to `https://sts.<universe>/v1/token`.
- `NewTokenProvider(opts)`: builds provider chain and caching wrappers.
- `tokenProvider.Token(ctx)`: calls subject provider, constructs STS request, validates `expires_in`, returns `auth.Token`.
- `newSubjectTokenProvider`: dispatches to AWS/file/url/executable/x509/programmatic provider types.

**Dependencies**
- `cloud.google.com/go/auth` token interfaces/caching.
- `stsexchange` for OAuth 2.0 token exchange.
- `impersonate` for optional service-account impersonation.
- `credsfile` structures for credential source schema.

**Integration role**
Entry point for this package; all provider implementations plug into this file’s factory and token exchange flow.

**Risks**
- Misconfiguration complexity is high (many mutually exclusive/conditional fields).
- Runtime behavior changes based on `IsDefaultClient` + certificate settings can be non-obvious.
- STS expiry check rejects non-positive `expires_in`; strict but may expose upstream incompatibilities.

**Study notes**
- This file defines control-plane logic; provider files define data-plane token sourcing.
- Important extension seam: `SubjectTokenProvider`/`AwsSecurityCredentialsProvider` interfaces.

---

### `file_provider.go`
**Purpose**
Loads subject tokens from local files, optionally parsing JSON to extract a named field.

**Important symbols/config**
- `fileSubjectProvider{File, Format}`.
- Supports `Format.Type` = `json` or `text`; nil format means raw trimmed file bytes.
- JSON extraction uses `Format.SubjectTokenFieldName`.

**Dependencies**
- File I/O via `os.Open`.
- Internal read helper: `internal.ReadAll`.
- `credsfile.Format`.

**Integration role**
Used when credential source contains `file`; simple source adapter feeding STS exchange.

**Risks**
- Type assertions require JSON field to be string; non-string tokens fail hard.
- Local file security/rotation is external responsibility.

**Study notes**
- Behavior mirrors URL provider’s format handling; useful for consistency checks.

---

### `info.go`
**Purpose**
Normalizes Go runtime version into a whitespace-free semver-like token for telemetry/header use.

**Important symbols/config**
- `goVersion()`: handles `devel +...`, standard `go1...`, prerelease suffixes, fallback `UNKNOWN`.
- `version` var is injectable for tests.

**Dependencies**
- `runtime.Version`, string/unicode utilities.

**Integration role**
Used by `getGoogHeaderValue` in `externalaccount.go` (`x-goog-api-client` metadata).

**Risks**
- Non-standard runtime version strings may collapse to `UNKNOWN`.

**Study notes**
- Pure utility; no auth logic, but impacts observability/analytics headers.

---

### `programmatic_provider.go`
**Purpose**
Adapter from user-supplied `SubjectTokenProvider` interface to internal `subjectTokenProvider`.

**Important symbols/config**
- `programmaticProvider{opts, stp}`.
- `subjectToken(ctx)` delegates to `stp.SubjectToken(ctx, opts)`.
- `providerType()` returns `"programmatic"` for header reporting.

**Dependencies**
- Only `context` and shared interfaces/types.

**Integration role**
Used when caller wants custom token acquisition logic outside built-in file/url/aws/executable/x509 sources.

**Risks**
- No internal caching/validation of returned token format; provider quality is caller-dependent.

**Study notes**
- Clean seam for custom identity systems; recommended place for enterprise integrations.

---

### `url_provider.go`
**Purpose**
Fetches subject tokens from HTTP endpoint credential sources, with optional header injection and JSON/text parsing.

**Important symbols/config**
- `urlSubjectProvider{URL, Headers, Format, Client, Logger}`.
- `subjectToken(ctx)` sends GET request, checks 2xx, parses body.
- Constants shared across package: `fileTypeText`, `fileTypeJSON`, provider type constants.

**Dependencies**
- HTTP via `net/http`.
- Internal request helper `internal.DoRequest`.
- Logging via `internallog` and `slog`.
- `credsfile.Format`.

**Integration role**
Selected when credential source has `url`; network-based token acquisition path.

**Risks**
- Trust boundary is remote endpoint; SSRF/misconfigured URL concerns are upstream config concerns.
- Header injection from config may include sensitive values; logging may expose metadata depending on logger setup.
- No retry/backoff logic in provider itself.

**Study notes**
- Parsing/error strings closely parallel file provider; useful for unified troubleshooting.

---

### `x509_provider.go`
**Purpose**
Implements x509 workload identity subject token generation (JSON array of base64 DER certificates) and helper to create mTLS HTTP client from certificate config.

**Important symbols/config**
- `x509Provider{TrustChainPath, ConfigFilePath}`.
- `subjectToken(ctx)`:
  - loads leaf cert path from config (`cert.GetCertificatePath`)
  - parses leaf/trust-chain PEM certs
  - outputs JSON array `[leaf, intermediates...]` as base64 strings.
- `createX509Client(certificateConfigLocation)`: clones default transport and sets `TLSClientConfig.GetClientCertificate`.

**Dependencies**
- Crypto/tls/x509/pem/base64/json.
- Internal cert provider package: `cloud.google.com/go/auth/internal/transport/cert`.

**Integration role**
Used when credential source includes certificate settings; also affects `Options.client()` behavior for mTLS-capable HTTP client creation.

**Risks**
- Trust chain parsing via string split on PEM header is brittle for unusual formatting.
- Enforces leaf-at-top rule; bad chain ordering causes failures.
- Incorrect certificate config path or unreadable files block auth.

**Study notes**
- Two related concerns live here: subject-token materialization and client mTLS transport setup.
- Important to verify cert rotation and file-permission operational paths in deployments.

