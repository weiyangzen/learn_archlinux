# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/fulcio/fulcio.go

Source group: `group-035725-6a9fd03f9416`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/signature/sigstore/fulcio/fulcio.go`

**Purpose**
- Implements Fulcio-backed signer setup for Podman’s vendored sigstore path.
- Generates an ephemeral signing key, obtains a Fulcio-issued cert using an OIDC **ID token**, and wires both into `internal.SigstoreSigner`.
- Exposes three option constructors for different OIDC token acquisition modes: preexisting token, device flow, interactive flow.

**Important symbols / configuration**
- `setupSignerWithFulcio(...)`:
  - Generates ECDSA P-256 key (`ecdsa.GenerateKey(elliptic.P256(), ...)`) per sigstore/cosign interoperability comment.
  - Wraps key with `sigstore/pkg/signature` using `crypto.SHA256`.
  - Builds Fulcio client: `api.NewClient(fulcioURL, api.WithUserAgent(useragent.DefaultUserAgent))`.
  - Creates ownership proof by signing `sha256(subject)` where subject is `oidcIDToken.Subject`.
  - Sends `api.CertificateRequest{PublicKey, SignedEmailAddress}` to `SigningCert(...)` with **raw ID token**.
  - Stores response into signer fields:
    - `PrivateKey`
    - `FulcioGeneratedCertificate`
    - `FulcioGeneratedCertificateChain`
    - `SigningKeyOrCert` (set directly to cert PEM without x509 roundtrip).
- Option factories (`internal.Option` closures):
  - `WithFulcioAndPreexistingOIDCIDToken(...)`
  - `WithFulcioAndDeviceAuthorizationGrantOIDC(...)`
  - `WithFulcioAndInteractiveOIDC(...)`
- Guardrail in all options: fail if `s.PrivateKey != nil` to prevent multiple key sources.

**Dependencies**
- Crypto/x509 stdlib for ephemeral key + ASN.1 marshalling + ASN.1 signature.
- Sigstore libs:
  - `github.com/sigstore/fulcio/pkg/api` (Fulcio API client)
  - `github.com/sigstore/sigstore/pkg/oauth`, `oauthflow` (OIDC token retrieval/parsing flows)
  - `github.com/sigstore/sigstore/pkg/signature` (signer wrapper)
- Podman internal:
  - `go.podman.io/image/v5/signature/sigstore/internal` (signer struct + option type)
  - `go.podman.io/image/v5/internal/useragent` (UA string)
- `golang.org/x/oauth2` only used to parse static token via `GetIDToken`.

**Integration role**
- Acts as the bridge between identity (OIDC), cert issuance (Fulcio), and signing material expected by the higher-level sigstore signing pipeline.
- Designed for pluggable configuration via `internal.Option`, likely combined with other signer setup options elsewhere.

**Risks / caveats**
- Security model depends on Fulcio audience isolation: comment explicitly notes ID token use is safe only if each Fulcio server has distinct client ID reflected in `aud`.
- Interactive/device flows require real-time human I/O; unsuitable for pure non-interactive logging environments.
- Preexisting token path still pulls OIDC parsing dependencies and assumes token validity/parsing succeeds.
- Error messages are wrapped well, but one message style is inconsistent (`"Error ..."` vs lower-case).
- Minor naming/doc quality issue: comment says `WithFulcioAndInterativeOIDC` while function is `WithFulcioAndInteractiveOIDC` (typo only in comment text).

**Study notes**
- This file is a focused “credential bootstrap” module, not full signature production logic.
- Key design decision: always ephemeral key + Fulcio cert, never long-lived key import in this path.
- Useful follow-up files for full flow understanding: `internal.SigstoreSigner` definition and where `SigningKeyOrCert`/`FulcioGeneratedCertificateChain` are consumed during actual signing/attachment.

