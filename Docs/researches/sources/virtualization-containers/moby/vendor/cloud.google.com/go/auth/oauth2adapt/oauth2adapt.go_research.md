# Research: sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/oauth2adapt/oauth2adapt.go

Source group: `group-032829-cbd0884a2ae3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/oauth2adapt/CHANGES.md`

**Purpose**
- Release history for vendored `cloud.google.com/go/auth/oauth2adapt`, showing feature introduction and subsequent compatibility/bug-fix cadence.

**Important symbols/configuration**
- Version stream from `0.1.0` (2023-10-19) to `0.2.8` (2025-03-17).
- Key behavior-affecting entries:
  - `0.2.0`: added credential helper conversions.
  - `0.2.1`: token type translation fix.
  - `0.2.5`: token metadata conversion fix.
  - `0.2.6`: map copy in `tokenSourceAdapter.Token` to avoid concurrent map writes.
- Frequent dependency bumps (`golang.org/x/net`, `google.golang.org/api`, protobuf).

**Dependencies**
- Indicates tight coupling to upstream auth/oauth2 ecosystem and transport/API libs via repeated bump fixes.

**Integration role**
- Useful provenance for why vendored adapter code contains metadata translation and map-copy safety logic.
- Helps justify vendored version during audits or regression triage.

**Risks**
- Mostly patch releases; still can change runtime behavior (error wrapping, metadata handling).
- If Moby vendor tree updates this module without aligned tests, subtle auth behavior may shift.

**Study notes**
- Prioritize reading commits/issues linked to `#9800/#9801`, `#11062`, `#11161/#11164` for concrete bug context.
- Treat this changelog as a map to high-risk behavior areas: token metadata, error conversion, and concurrency safety.

---

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/oauth2adapt/LICENSE`

**Purpose**
- Standard Apache License 2.0 text governing this vendored module.

**Important symbols/configuration**
- Core obligations:
  - Include license copy on redistribution.
  - Mark modified files.
  - Preserve copyright/patent/trademark notices.
  - Include `NOTICE` attribution if upstream distribution includes one.
- Includes explicit patent grant with termination on patent litigation.

**Dependencies**
- Legal dependency rather than code dependency; applies to downstream redistribution/compliance workflows.

**Integration role**
- Establishes legal basis for vendoring and modifying `oauth2adapt` inside Moby.

**Risks**
- Compliance risk if redistribution misses required notices or modification markings.
- Patent clause implications for organizations with active IP litigation posture.

**Study notes**
- Confirm repository-level license aggregation includes this Apache-2.0 component.
- Check whether upstream package has a `NOTICE` file in its original distribution path.

---

## `sources/virtualization-containers/moby/vendor/cloud.google.com/go/auth/oauth2adapt/oauth2adapt.go`

**Purpose**
- Bidirectional adapter layer between:
  - `cloud.google.com/go/auth` types (`TokenProvider`, `Credentials`, `auth.Error`)
  - `golang.org/x/oauth2` and `golang.org/x/oauth2/google` types (`TokenSource`, `google.Credentials`, `RetrieveError`).

**Important symbols/configuration**
- Metadata bridge keys:
  - OAuth2-side: `oauth2.google.tokenSource`, `oauth2.google.serviceAccount`
  - Auth-side: `auth.google.tokenSource`, `auth.google.serviceAccount`
- Conversion APIs:
  - `TokenProviderFromTokenSource`
  - `TokenSourceFromTokenProvider`
  - `AuthCredentialsFromOauth2Credentials`
  - `Oauth2CredentialsFromAuthCredentials`
- Error bridge APIs:
  - `AddRetrieveErrorToAuthError` (mutates `auth.Error.Err` with `*oauth2.RetrieveError`)
  - `AuthErrorFromRetrieveError`
- Concurrency hardening:
  - Copies metadata map before augmenting in `tokenSourceAdapter.Token()`.

**Dependencies**
- Stdlib: `context`, `encoding/json`, `errors`.
- External:
  - `cloud.google.com/go/auth`
  - `golang.org/x/oauth2`
  - `golang.org/x/oauth2/google`

**Integration role**
- Enables older/newer Google auth stacks to interoperate without invasive rewrites.
- Preserves token metadata and token type semantics across adapter boundaries.
- Preserves richer HTTP/token endpoint error context through error-chain translation.

**Risks**
- `AddRetrieveErrorToAuthError` mutates the passed `*auth.Error` in place; callers sharing instances may see side effects.
- `TokenSourceFromTokenProvider` uses `context.Background()` (non-request-aware path), which may ignore cancellation/deadline semantics.
- Metadata conversion only handles known string keys; non-string or custom metadata may not round-trip exactly.
- `Oauth2CredentialsFromAuthCredentials` intentionally drops `ProjectID` retrieval errors.

**Study notes**
- High-value test targets:
  - Metadata round-trip across both directions.
  - Concurrent token retrieval to validate map-copy safety.
  - Error-chain assertions (`errors.As` for `*oauth2.RetrieveError` and `*auth.Error`).
  - Nil input behavior for credential conversion helpers.
- This file reflects changelog items directly; behavior changes are likely concentrated here rather than spread across the module.

