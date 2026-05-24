# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/fulcio/fulcio.go

Source group: `group-037533-51cd03b13c7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/signature/sigstore/fulcio/fulcio.go`

**Purpose**
Implements Fulcio-backed signer setup for sigstore signatures in Podman/Skopeo vendored code. It creates an ephemeral ECDSA key, obtains an OIDC ID token (via multiple flows), requests a Fulcio signing certificate, and stores cert/key material into `internal.SigstoreSigner`.

**Important symbols / configuration**
- `setupSignerWithFulcio(...)`
  - Core path: generate ECDSA P-256 key, build SHA-256 signer, prove key ownership by signing OIDC subject hash, call Fulcio `SigningCert`, store cert/chain on signer.
  - Hardcoded interoperability choices:
    - Key algo: ECDSA P-256.
    - Digest/signature hash: SHA-256.
- `WithFulcioAndPreexistingOIDCIDToken(...)`
  - Uses caller-provided raw ID token via `oauthflow.StaticTokenGetter`.
- `WithFulcioAndDeviceAuthorizationGrantOIDC(...)`
  - RFC 8628 device flow; prints user prompts through `interactiveOutput`.
- `WithFulcioAndInteractiveOIDC(...)`
  - Browser/manual interactive OIDC flow using `InteractiveIDTokenGetter` with provided input/output.
- All option constructors enforce single private-key source by checking `s.PrivateKey != nil`.

**Dependencies**
- Crypto/x509 stdlib: key generation, proof signature, public key marshaling.
- `github.com/sigstore/fulcio/pkg/api`: Fulcio client and certificate request.
- `github.com/sigstore/sigstore/pkg/oauth`, `oauthflow`: OIDC flows and token parsing.
- `github.com/sigstore/sigstore/pkg/signature`: wraps ECDSA signer.
- `go.podman.io/image/v5/signature/sigstore/internal`: signer state + option type.
- `go.podman.io/image/v5/internal/useragent`: Fulcio user-agent tagging.

**Integration role**
This file is the Fulcio/OIDC bridge in signing setup: it plugs into higher-level sigstore option composition, populating signer fields consumed later during actual image signature generation.

**Risks / caveats**
- Security-sensitive note is explicit: ID token (not access token) is sent to Fulcio; relies on strict audience/client-ID isolation per Fulcio server.
- Interactive flows require real-time human I/O; unusable in some headless/containerized contexts.
- Failure surface includes network/OIDC/Fulcio availability and issuer/client misconfiguration.
- Vendor drift risk: behavior depends on pinned sigstore/fulcio APIs and their security assumptions.
- Minor documentation quality issue: comment typo (`WithFulcioAndInterativeOIDC`) could hinder code search.

**Study notes**
- Confirm how `internal.SigstoreSigner` fields (`PrivateKey`, `SigningKeyOrCert`, `FulcioGeneratedCertificate*`) are consumed downstream to ensure cert-chain handling is correct.
- Verify caller config path for `oidcIssuerURL`, `oidcClientID`, `oidcClientSecret`, and Fulcio URL trust model.
- Compare with cosign flow for compatibility expectations (key algo, hashing, proof semantics).

