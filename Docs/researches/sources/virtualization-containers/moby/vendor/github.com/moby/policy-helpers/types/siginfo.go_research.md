# Research: sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/types/siginfo.go

Source group: `group-033762-df7b8876f929`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/types/name.go`

**Purpose**
- Implements trust/classification heuristics for a `SignatureInfo` (`DetectKind`) and human-readable labeling (`Name`).
- Encodes policy-like checks for known trusted signing patterns (Docker GitHub builder, Docker Hardened Image, GitHub self-signed, generic self-signed).

**Important symbols / configuration**
- URI/issuer constants are the core policy anchors:
  - `githubBuilderURI`, `githubBuilderURIExperimental`
  - `githubIssuer` (`token.actions.githubusercontent.com`)
  - `sigstoreIssuer` (`CN=sigstore-intermediate,O=sigstore.dev`)
  - user issuers: Google/GitHub OAuth
- `DetectKind()` precedence matters:
  1. `isDHI`
  2. `isGithubBuilder`
  3. `isGithubSelfSigned`
  4. `isSelfSigned`
  5. fallback `KindUntrusted`
- `Name()` formatting depends on `Kind` and signer metadata (repo URI/ref, runner environment, issuer identity type).

**Dependencies**
- Standard library: `strings`.
- Internal types: `SignatureInfo`, `Kind`, `SignatureBundleV03` from same package.
- Implicit dependency on Fulcio summary fields via `s.Signer` (from `sigstore-go` type used in `SignatureInfo`).

**Integration role**
- Central decision point converting raw signature/certificate metadata into:
  - a normalized trust category (`Kind`)
  - user-facing explanation strings
- Likely used by higher-level policy/reporting/UI layers to display trust provenance and gate behavior.

**Risks / edge cases**
- Hardcoded string checks are brittle to upstream issuer/URI format changes.
- Trust classification can be overly permissive/strict depending on missing fields (e.g., timestamps required for GitHub builder but not self-signed).
- `isSelfSigned` is broad (`sigstoreIssuer` only), so many signatures collapse into `KindSelfSigned` unless stricter checks match first.
- Classification precedence can mask nuanced states (first match wins).
- Exact `RunnerEnvironment == "github-hosted"` check may fail if upstream casing/value changes.

**Study notes**
- Verify where `IsDHI` is set; `isDHI` trusts that flag plus non-empty `DockerReference`.
- Compare `isGithubBuilder` vs `isGithubSelfSigned`: builder check is tied to Docker-owned workflow URIs and `SignatureBundleV03`; self-signed GitHub check ties workflow URI to source repo.
- `Name()` branch for `KindSelfSigned` only annotates Google/GitHub user issuers; other issuers get a generic label.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/policy-helpers/types/siginfo.go`

**Purpose**
- Defines the core data model and enums for signature trust evaluation and presentation:
  - signature kind (`Kind`)
  - signature format (`SignatureType`)
  - per-signature metadata container (`SignatureInfo`)

**Important symbols / configuration**
- `Kind` enum:
  - `KindDockerGithubBuilder`, `KindDockerHardenedImage`, `KindSelfSignedGithubRepo`, `KindSelfSigned`, `KindUntrusted`
- `SignatureType` enum:
  - `SignatureBundleV03`, `SignatureSimpleSigningV1`
- `SignatureInfo` fields used by classifier logic:
  - `Signer *certificate.Summary`
  - `Timestamps []TimestampVerificationResult`
  - `DockerReference`, `IsDHI`
  - `TrustRootStatus` for trust root freshness/error state
- `String()` methods provide stable display labels for `Kind` and `SignatureType`.

**Dependencies**
- Standard library: `time`.
- External: `github.com/sigstore/sigstore-go/pkg/fulcio/certificate` (`certificate.Summary`).

**Integration role**
- Shared contract between signature verification/parsing and policy classification (`name.go`).
- JSON tags indicate this struct is likely serialized for CLI/API output and downstream UX/policy engines.

**Risks / edge cases**
- Enum values are numeric constants; adding/reordering kinds/types could affect compatibility if persisted externally.
- `json:"trustRootStatus,omitzero"` is unusual and relies on encoder behavior/version; verify expected omission semantics.
- `Signer` is optional; callers must nil-check (classifier does this).

**Study notes**
- `SignatureInfo.Kind` is stored, but `DetectKind()` computes it from evidence; check call sites for whether computed vs stored kind can diverge.
- `KindUntrusted = 1000` creates a clear non-overlapping sentinel away from trusted classes.

