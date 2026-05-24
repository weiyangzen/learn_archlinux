# Research: sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/selfsignedjwt.go

Source group: `group-032812-abd9d0addd04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/compute.go`

- **Purpose**: Implements GCE metadata-based access token retrieval and wraps it in a cached token provider for ADC compute environments.
- **Important symbols/config**:
  - `computeTokenProvider(opts, client)` creates cached provider with `ExpireEarly` and optional async-refresh disable from `DetectOptions`.
  - `computeProvider.Token(ctx)` builds metadata token request to `instance/service-accounts/default/token`.
  - `TokenBindingType` handling via query params:
    - `MTLSHardBinding` => `transport=mtls`, `binding-enforcement=on`
    - `ALTSHardBinding` => `transport=alts`
  - `computeTokenMetadata` annotates issued tokens (`tokenSource=compute-metadata`, service account `default`).
- **Dependencies**: `cloud.google.com/go/compute/metadata` for metadata calls, `cloud.google.com/go/auth` for token/cache abstractions, stdlib `url/json/time`.
- **Integration role**: Used by `DetectDefault` when `OnGCE()` is true; becomes primary token source for in-platform workloads.
- **Risks**:
  - Scope/binding query construction is string-based; malformed scope values could cause request failure.
  - Trusts metadata JSON shape; validates only `access_token` and `expires_in`.
  - Uses local `time.Now()` for expiry math, so clock skew can affect refresh behavior.
- **Study notes**: Good entry point for understanding runtime token acquisition versus file-based credentials; compare with trust-boundary wrapper path in `detect.go`.

---

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/detect.go`

- **Purpose**: Core ADC detection/orchestration; resolves credentials source (explicit JSON/file, env var, well-known file, or GCE metadata) and constructs `auth.Credentials`.
- **Important symbols/config**:
  - Credential types: `ServiceAccount`, `AuthorizedUser`, `ExternalAccount`, `ImpersonatedServiceAccount`, `GDCHServiceAccount`, `ExternalAccountAuthorizedUser`.
  - `DetectOptions` centralizes knobs: scopes/audience, token binding, refresh behavior, custom HTTP client, universe domain, logger, and deprecated generic file/JSON inputs.
  - `DetectDefault(opts)` resolution order:
    1. `CredentialsJSON`
    2. `CredentialsFile`
    3. `GOOGLE_APPLICATION_CREDENTIALS`
    4. well-known ADC file
    5. GCE metadata via `OnGCE()`
  - 3LO client-credentials auto-detection in `readCredentialsFileJSON` through `clientCredConfigFromJSON`.
  - Safety checks: `validate()` rejects conflicting scope/audience and file/json dual input.
- **Dependencies**: internal parsers/config (`credsfile`, `internal`, `trustboundary`), `metadata`, `auth` token providers, and `internallog`.
- **Integration role**: Package entry point for “default credentials” behavior expected by higher-level Google Cloud clients.
- **Risks**:
  - Deprecated `CredentialsFile/CredentialsJSON` still permit unvalidated external configs if caller misuses API.
  - `OnGCE()` depends on metadata probe and `allowOnGCECheck` test switch; false negatives/positives impact fallback behavior.
  - 3LO client credentials require auth handler; missing handler errors at runtime.
- **Study notes**: This file defines policy and precedence; pair it with `filetypes.go` for concrete provider construction per credential type.

---

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/doc.go`

- **Purpose**: Package-level documentation describing supported OAuth2/ADC flows and federation use cases.
- **Important symbols/config**: No runtime symbols; communicates intended APIs (`DetectDefault`, `auth.Credentials`) and conceptual scope.
- **Dependencies**: Documentation references external Google auth docs; no code dependencies.
- **Integration role**: Developer-facing contract for package intent and recommended usage model.
- **Risks**: None in runtime; docs can drift from implementation if not maintained.
- **Study notes**: Useful for orientation before tracing flow-specific code paths.

---

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/filetypes.go`

- **Purpose**: Dispatches parsed credential JSON by file type and builds appropriate token providers (service account, user, external account, impersonation, GDCH).
- **Important symbols/config**:
  - `fileCredentials(b, opts)` is the main type switch and credentials constructor.
  - `resolveUniverseDomain(opts, file)` gives explicit option precedence.
  - `handleServiceAccount` chooses JWT 2LO vs self-signed JWT; enforces self-signed JWT for non-default universe domains.
  - `handleImpersonatedServiceAccount` recursively loads source credentials with forced `cloud-platform` scope.
  - Trust-boundary wrapping is conditionally applied in multiple handlers when enabled.
  - `cloudPlatformScope` constant required for IAM Credentials API in impersonation chains.
- **Dependencies**:
  - Internal providers: `externalaccount`, `externalaccountuser`, `impersonate`, `gdch`.
  - Parsing/types from `credsfile`.
  - `trustboundary` for optional policy wrapper.
- **Integration role**: Concrete backend for `DetectDefault`/`NewCredentialsFromJSON`; central place where auth-flow differences become executable providers.
- **Risks**:
  - Recursive credential loading in impersonation can compound misconfiguration/debug complexity.
  - Trust-boundary behavior is feature-flagged; deployment differences may alter runtime semantics.
  - Universe-domain override can force self-signed JWT path, which requires service compatibility.
- **Study notes**: Most important implementation file for flow-by-flow behavior. Track how each handler sets token URL, scopes, and universe domain.

---

### `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/credentials/selfsignedjwt.go`

- **Purpose**: Creates a token provider that emits locally signed JWT bearer tokens from service account key material, avoiding token endpoint network exchange.
- **Important symbols/config**:
  - `configureSelfSignedJWT(f, opts)` validates that at least scopes or audience exist, parses private key, returns `selfSignedTokenProvider`.
  - `selfSignedTokenProvider.Token(ctx)` builds JWT claims/header and signs with `jwt.EncodeJWS`.
  - Token lifetime is fixed at 1 hour (`iat` to `exp`), with clock source through overridable `now` var (test hook).
- **Dependencies**: `internal.ParseKey`, `internal/jwt`, `auth.Token`, stdlib crypto/time/logging.
- **Integration role**: Selected from `handleServiceAccount` either by explicit `UseSelfSignedJWT` or non-default universe domain constraint.
- **Risks**:
  - Logs full token at debug level (`"token", tok`), which is sensitive if debug logs are exposed.
  - Requires RSA private key parse success; malformed keys fail immediately.
  - Fixed 1h expiry may not fit all downstream expectations.
- **Study notes**: Critical for understanding no-network auth path and universe-domain-driven behavior in service account flows.

