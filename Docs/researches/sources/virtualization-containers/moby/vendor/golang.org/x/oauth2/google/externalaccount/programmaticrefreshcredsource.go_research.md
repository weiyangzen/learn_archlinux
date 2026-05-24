# Research: sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/externalaccount/programmaticrefreshcredsource.go

Source group: `group-034283-adc9b36938de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/externalaccount/aws.go`

- **Purpose**
  - Implements AWS-specific subject token generation for Google external account STS exchange.
  - Builds a SigV4-signed AWS STS `GetCallerIdentity` request, then serializes+URL-escapes it as the `subject_token`.

- **Important symbols / configuration**
  - `AwsSecurityCredentials`, `awsRequestSigner`, `awsCredentialSource`.
  - Env fallbacks: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN`, `AWS_REGION`, `AWS_DEFAULT_REGION`.
  - IMDSv2 support via `imdsv2SessionTokenURL` and header constants.
  - Default regional verify URL: `https://sts.{region}.amazonaws.com?...`.

- **Dependencies**
  - Standard crypto/http/json/time utilities.
  - `golang.org/x/oauth2` for HTTP client construction.
  - Relies on `now` and supplier interfaces defined in `basecredentials.go`.

- **Integration role**
  - Selected by `Config.parse()` for AWS env/provider flows.
  - Returns token through `subjectToken()` consumed by `tokenSource.Token()` for STS exchange.

- **Risks / edge cases**
  - Region parsing strips last byte from metadata response (`us-east-2b` -> `us-east-2`); assumes exact format.
  - Service name inferred from hostname first label; unusual hosts could break signing scope.
  - Credential/region endpoints are configuration-driven; if untrusted config is used, metadata/endpoint abuse risk.
  - Headers included in signature; downstream changes to signed headers invalidate request.

- **Study notes**
  - Follow call chain: `subjectToken()` -> metadata/env/supplier resolution -> `SignRequest()` -> marshal sorted headers.
  - SigV4 helpers (`canonicalHeaders`, `canonicalQuery`, `canonicalRequest`) are core correctness points.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/externalaccount/basecredentials.go`

- **Purpose**
  - Central configuration, validation, credential-source dispatch, and STS token exchange logic for external account auth (workload/workforce federation).

- **Important symbols / configuration**
  - `Config` (audience, token URLs, impersonation URL/lifetime, scopes, source selectors, universe domain).
  - Supplier interfaces: `SubjectTokenSupplier`, `AwsSecurityCredentialsSupplier`.
  - `CredentialSource` variants: file/url/executable/aws environment.
  - `NewTokenSource`, `Config.parse`, `tokenSource.Token`, `getMetricsHeaderValue`.

- **Dependencies**
  - `oauth2` token source machinery.
  - Internal packages: `impersonate`, `stsexchange`.
  - `header.go` (`goVersion`) and source implementations in sibling files.

- **Integration role**
  - Entry point for consumers: `NewTokenSource(ctx, Config)`.
  - Validates mutually exclusive source configuration.
  - Optionally wraps base source with service account impersonation token source.

- **Risks / edge cases**
  - URL validation is explicitly not enforced here; caller must trust/validate config (security-critical).
  - `parse()` AWS check expects lowercase `"aws"` prefix; mismatched casing may fail to parse.
  - Workforce user project only allowed for workforce audience pattern; strict regex gate.
  - Invalid `expires_in` (`<=0`) from STS hard-fails token issuance.

- **Study notes**
  - This file is the orchestrator; source files implement `baseCredentialSource`.
  - Understand precedence: `AwsSecurityCredentialsSupplier` > `SubjectTokenSupplier` > `CredentialSource` subtypes.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/externalaccount/executablecredsource.go`

- **Purpose**
  - Implements executable-sourced subject tokens, with optional output-file cache and strict response schema checks.

- **Important symbols / configuration**
  - `executableCredentialSource`, `ExecutableConfig`, `executableResponse`.
  - Guard env var: `GOOGLE_EXTERNAL_ACCOUNT_ALLOW_EXECUTABLES=1`.
  - Timeout constraints: 5s–120s; default 30s.
  - Extra env injection: audience, token type, non-interactive flag, optional impersonated email/output file path.

- **Dependencies**
  - `os/exec`, `context` deadlines, JSON parsing.
  - Uses `Config` for injected metadata and impersonation URL parsing.

- **Integration role**
  - Built by `createExecutableCredential()` from `Config.parse()`.
  - Supplies token via `subjectToken()` to core `tokenSource`.

- **Risks / edge cases**
  - Command tokenization uses `strings.Fields`; complex quoting/escaping patterns may misbehave.
  - Cached output-file parse errors can either be ignored (non-cacheable) or surfaced (cache corruption).
  - Expired/failed executable responses are modeled as `nonCacheableError` to force refresh behavior.
  - Command execution is powerful; env-gate mitigates accidental enablement but not malicious command config.

- **Study notes**
  - Error taxonomy matters: cacheable vs non-cacheable controls fallback behavior.
  - Verify expected token types (`jwt/id_token/saml2`) and required fields per type.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/externalaccount/filecredsource.go`

- **Purpose**
  - Reads subject token from local file in `text` or `json` format.

- **Important symbols / configuration**
  - `fileCredentialSource{File, Format}`.
  - `Format.Type` and `Format.SubjectTokenFieldName` drive parsing behavior.

- **Dependencies**
  - Local filesystem I/O and JSON parsing only.

- **Integration role**
  - Selected by `Config.parse()` when `CredentialSource.File` is set.

- **Risks / edge cases**
  - Reads up to 1 MiB only; oversized files truncate/fail read path semantics.
  - JSON mode requires field existence and string type; weakly typed payloads fail.
  - No freshness/expiry validation; external rotator must maintain valid token.

- **Study notes**
  - Default/empty format behaves like plain text.
  - Error strings are user-facing and useful during credential bootstrap debugging.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/externalaccount/header.go`

- **Purpose**
  - Normalizes Go runtime version into header-safe form for telemetry (`x-goog-api-client` construction).

- **Important symbols / configuration**
  - `goVersion()`, `version` function var (test-overridable), `versionUnknown`.

- **Dependencies**
  - `runtime.Version`, string/rune parsing.

- **Integration role**
  - Consumed by `getMetricsHeaderValue()` in `basecredentials.go`.

- **Risks / edge cases**
  - Non-standard runtime version strings collapse to `UNKNOWN`.
  - Pre-release formatting normalization could differ from strict semver expectations.

- **Study notes**
  - Handles `devel +...` and `go1...` forms explicitly; trims whitespace and normalizes missing semver parts.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/externalaccount/programmaticrefreshcredsource.go`

- **Purpose**
  - Minimal adapter for programmatic subject token supplier implementations.

- **Important symbols / configuration**
  - `programmaticRefreshCredentialSource`.
  - Delegation to `SubjectTokenSupplier.SubjectToken(ctx, options)`.

- **Dependencies**
  - `context` and supplier interface from `basecredentials.go`.

- **Integration role**
  - Selected by `Config.parse()` when `SubjectTokenSupplier` is set.
  - Provides pluggable custom token retrieval without file/url/executable backends.

- **Risks / edge cases**
  - No internal caching; supplier implementation must handle caching/throttling if needed.

- **Study notes**
  - Useful extension seam for custom OIDC/SAML fetchers tied to local infra.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/oauth2/google/externalaccount/urlcredsource.go`

- **Purpose**
  - Retrieves subject token from HTTP GET endpoint in `text` or `json` format.

- **Important symbols / configuration**
  - `urlCredentialSource{URL, Headers, Format, ctx}`.
  - Uses custom headers from credential config.

- **Dependencies**
  - `oauth2.NewClient`, `net/http`, JSON parsing.

- **Integration role**
  - Selected by `Config.parse()` when `CredentialSource.URL` is set (non-AWS path).

- **Risks / edge cases**
  - Config-driven URL and headers can be abused if config is untrusted (SSRF/header injection vector at system level).
  - No token expiry semantics in this source; assumes endpoint returns current token.
  - Response body up to 1 MiB; non-2xx responses propagate body in error for diagnostics.

- **Study notes**
  - Parsing/error behavior intentionally mirrors `filecredsource` for format consistency.

