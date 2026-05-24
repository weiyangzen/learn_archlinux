# Research: sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/ec2rolecreds/provider.go

Source group: `group-032978-f2202544fd57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/ec2rolecreds/doc.go`

**Purpose**
- Package-level documentation for AWS SDK v2 EC2 Instance Metadata Service (IMDS) role credential provider.
- Explains intended usage patterns and operational constraints (especially caching/concurrency).

**Important symbols / configuration**
- Provider package: `ec2rolecreds`.
- Recommended wrapper: `aws.CredentialsCache` for thread safety and credential caching.
- Shared config trigger: profile key `credential_source = Ec2InstanceMetadata`.
- Direct-construction path references `imds.Options` and configurable `ExpiryWindow` (documented here, implemented in provider behavior/related packages).

**Dependencies**
- Conceptual dependency on `github.com/aws/aws-sdk-go-v2/feature/ec2/imds`.
- Integration dependency on SDK config resolution chain and service client options (`Credentials` injection).

**Integration role**
- Serves as usage contract for consumers of vendored SDK code in Moby.
- Clarifies that IMDS credentials are an implicit fallback in default credential chain and explicit via config profile.

**Risks / caveats**
- Doc/code mismatch risk in examples: snippets use `provider := imds.New(...)` while package is `ec2rolecreds`; readers may misread constructor usage.
- Concurrency warning is critical: using provider directly without cache can cause race-prone or inefficient repeated IMDS calls.

**Study notes**
- Treat this file as behavioral guidance, not executable truth.
- Cross-check with `provider.go` and upstream SDK docs when implementing credential flows or debugging refresh behavior.

---

### `sources/virtualization-containers/moby/vendor/github.com/aws/aws-sdk-go-v2/credentials/ec2rolecreds/provider.go`

**Purpose**
- Concrete implementation of EC2 role credential retrieval via IMDS.
- Provides refresh-time behaviors to tolerate transient metadata service outages.

**Important symbols / configuration**
- `ProviderName = "EC2RoleProvider"`.
- `GetMetadataAPIClient` interface: abstraction over IMDS `GetMetadata`.
- `Options`:
  - `Client GetMetadataAPIClient` (defaults to `imds.New(imds.Options{})`).
  - `CredentialSources []aws.CredentialSource` (reporting/chain provenance).
- Core methods:
  - `New(...) *Provider`
  - `Retrieve(ctx)`:
    - Reads role list from `/iam/security-credentials/`.
    - Uses first role name only.
    - Fetches JSON credentials, validates `Code == "Success"`.
    - Sets `aws.Credentials` with `CanExpire=true`.
    - Caps expiration to `now + 1h`.
  - `HandleFailToRefresh(...)`:
    - If expiring soon (<5m), extends expiry by random `[5,15)` minutes.
    - Logs warning via smithy middleware logger.
  - `AdjustExpiresBy(...)`:
    - Applies duration only if expiry is >15m away.
  - `ProviderSources()` defaults to `[aws.CredentialSourceIMDS]` when unset.
- Internal helpers:
  - `requestCredList(...)` (line-scan metadata response).
  - `requestCred(...)` (JSON decode into `ec2RoleCredRespBody`, wraps API errors).

**Dependencies**
- AWS SDK v2: `aws`, `imds`, internal `sdk` (time source), internal `rand`.
- Smithy: `GenericAPIError`, `logging`, `middleware`.
- Stdlib: `bufio`, `encoding/json`, `path`, `strings`, `time`, etc.

**Integration role**
- Acts as credential provider node in SDK chain, especially when running on EC2 with instance roles.
- Designed to work best behind `aws.CredentialsCache`, which applies concurrency safety and jittered refresh strategy.
- Vendored in Moby, so runtime credential behavior for AWS integrations can inherit this exact logic.

**Risks / caveats**
- Not concurrency-safe on its own; direct concurrent use can misbehave.
- Multi-role IMDS responses are reduced to first entry (`credsList[0]`), which may mask role-selection ambiguity.
- Expiration capping to 1 hour increases refresh frequency; useful for resilience but adds IMDS dependency pressure.
- Refresh-failure extension can temporarily keep stale creds alive; availability improves, but auth failures are still possible if creds are actually invalid.
- Error context from IMDS is wrapped, but downstream logs/handlers must preserve wrapped causes to remain diagnosable.

**Study notes**
- Key behavioral hotspots for debugging are `Retrieve`, `HandleFailToRefresh`, and IMDS path constants.
- For tests/mocks, `GetMetadataAPIClient` is the injection seam.
- Time-dependent logic uses `sdk.NowTime()`; deterministic tests should account for SDK time abstraction.

