# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/pki/pkitypes/types.go

Source group: `group-033943-b241d01be1b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/pki/pkitypes/types.go`

### Purpose
Defines core PKI abstraction interfaces used by Rekor’s vendored Sigstore code:
- `PublicKey`: algorithm/format-agnostic view of public-key identity material.
- `Signature`: algorithm/format-agnostic view of signatures and verification.

This file is a contract layer (types only), not an implementation.

### Important symbols / configuration
- `type PublicKey interface`
  - `CanonicalValue() ([]byte, error)`: normalized serialized form for stable processing/comparison.
  - `EmailAddresses() []string`: legacy identity accessor (explicitly marked deprecated).
  - `Subjects() []string`: replacement identity accessor, intended to include broader subject types.
  - `Identities() ([]identity.Identity, error)`: typed identity extraction.
- `type Signature interface`
  - `CanonicalValue() ([]byte, error)`: normalized serialized signature form.
  - `Verify(r io.Reader, k interface{}, opts ...sigsig.VerifyOption) error`: stream-based verification against key-like input plus sigstore verify options.

No runtime config/constants are declared here.

### Dependencies
- Stdlib: `io` (`io.Reader` for verification input).
- Internal Rekor package: `github.com/sigstore/rekor/pkg/pki/identity` (typed identity return type).
- Sigstore signature API: `github.com/sigstore/sigstore/pkg/signature` (aliased `sigsig`, provides `VerifyOption`).

### Integration role
Acts as a shared boundary so higher-level Rekor logic can consume keys/signatures uniformly across different key formats and crypto algorithms. Implementations elsewhere can plug into these interfaces while callers stay decoupled from concrete key/signature types.

### Risks / caveats
- `Verify` uses `k interface{}`: weak compile-time type safety; misuse/type mismatch is possible without careful validation.
- Dual identity APIs (`EmailAddresses` deprecated vs `Subjects`) can create transition ambiguity/inconsistent caller behavior.
- `CanonicalValue()` semantics must be consistent across implementations; divergence could break deduplication or verification workflows.

### Study notes
- Trace concrete implementers of `PublicKey`/`Signature` to understand canonicalization and supported algorithms.
- Check call sites to see whether code still relies on deprecated `EmailAddresses()` and whether migration to `Subjects()` is complete.
- Review `identity.Identity` variants and `sigsig.VerifyOption` usage patterns to map verification policy handling.

