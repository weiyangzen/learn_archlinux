# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/stscreds/web_identity_provider.go

Source group: `group-032984-e86991b0e1fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/stscreds/assume_role_provider.go`

**Purpose**
Implements STS AssumeRole credential retrieval for AWS SDK v2. It builds `sts.AssumeRoleInput`, calls STS, and returns expiring `aws.Credentials` for downstream clients.

**Important symbols / configuration**
- `AssumeRoleProvider` + `AssumeRoleOptions`: core provider and its configuration.
- `NewAssumeRoleProvider(...)`: constructor with option mutators.
- `Retrieve(ctx)`: main refresh path.
- `DefaultDuration = 15m`: applied when `Duration` is unset (unlike web identity provider behavior).
- MFA path:
  - `SerialNumber` + `TokenProvider` required together for MFA.
  - `StdinTokenProvider()` supports interactive token input.
- Session/policy controls: `RoleSessionName`, `ExternalID`, `Policy`, `PolicyARNs`, `Tags`, `TransitiveTagKeys`, `SourceIdentity`.
- Provenance: `ProviderSources()` appends `aws.CredentialSourceSTSAssumeRole`.

**Dependencies**
- AWS SDK packages: `aws`, `sts`, `sts/types`.
- Stdlib: `context`, `fmt`, `time`.
- Calls shared helper `getAccountID(...)` (defined in sibling file).

**Integration role**
Acts as a pluggable `aws.CredentialsProvider` used inside `aws.NewCredentialsCache(...)`; this is the bridge from base credentials to temporary role credentials for service clients (e.g., S3).

**Risks / edge cases**
- Concurrency: provider itself is not synchronized; safe sharing is via a single `CredentialsCache` instance.
- Interactive MFA (`StdinTokenProvider`) is not coordinated across multiple providers/clients.
- `Retrieve` mutates provider options (`RoleSessionName`, `Duration`) on first call; can surprise callers reusing provider structs directly.
- Assumes `resp.Credentials` fields are present; malformed/partial STS response could panic via dereference.

**Study notes**
- Clear behavioral split: explicit defaulting of duration here vs STS-default duration in web-identity flow.
- `SourceIdentity` and session tags are included, so this provider supports richer audit/authorization patterns beyond basic role assumption.

---

## `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/stscreds/web_identity_provider.go`

**Purpose**
Implements STS `AssumeRoleWithWebIdentity` credential retrieval using an OIDC/JWT token source (commonly file-based in container/Kubernetes identity flows).

**Important symbols / configuration**
- `WebIdentityRoleProvider` + `WebIdentityRoleOptions`: provider and options.
- `IdentityTokenRetriever` interface: abstraction for JWT source.
- `IdentityTokenFile` + `GetIdentityToken()`: default file-backed token retriever.
- `NewWebIdentityRoleProvider(...)`: constructor.
- `Retrieve(ctx)`: reads token, builds request, calls STS, returns expiring credentials.
- Retry behavior: wraps STS retryer with `InvalidIdentityTokenException` retry code.
- `ProviderSources()`: returns `aws.CredentialSourceSTSAssumeRoleWebID` only when sources unset (does not append like assume-role provider).

**Dependencies**
- AWS SDK: `aws`, `aws/retry`, `internal/sdk` (time source), `sts`, `sts/types`.
- Stdlib: `context`, `fmt`, `os`, `strconv`, `strings`, `time`.

**Integration role**
Provides credential refresh for web-identity-based role assumption, suitable for runtime environments that project OIDC tokens to disk. Supplies `aws.Credentials` for SDK client auth chain.

**Risks / edge cases**
- Error message typo (`"provide source"`) in JWT retrieval path; minor but user-facing.
- Converts JWT bytes to string directly; relies on source cleanliness (trailing newline/whitespace not trimmed).
- Same response-field dereference assumption (`resp.Credentials.*`); potential panic if STS output is unexpectedly incomplete.
- `ProviderSources()` behavior differs from assume-role provider (no append), which may affect provenance chain semantics.

**Study notes**
- Duration semantics differ intentionally: if unset, STS default applies (no local default).
- `getAccountID(...)` parses ARN by `:` and extracts field 5; safe fallback to empty string on malformed/missing ARN.

