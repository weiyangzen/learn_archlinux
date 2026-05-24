# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/cli/sigstore/sigstore.go

Source group: `group-037518-da0beb4868d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/cli/sigstore/sigstore.go`

### Purpose
Builds a `sigstore`-backed `signer.Signer` from a signing parameter file (or parsed parameter struct), translating CLI/user-provided config into concrete signer options (private key, Fulcio OIDC flow, Rekor URL).

### Important symbols / configuration
- `type Options`
  - `PrivateKeyPassphrasePrompt`: callback for interactive private-key passphrase retrieval.
  - `Stdin`, `Stdout`: I/O channels used by interactive/device OIDC flows.
- `NewSignerFromParameterFile(path, options)`
  - Entry point: parses parameter file via `params.ParseFile`, then delegates.
- `newSignerFromParameterData(params, options)`
  - Core option assembly:
  - Private key flow:
    - `params.PrivateKeyPassphraseFile` -> `cli.ReadPassphraseFile`
    - else prompt callback (`options.PrivateKeyPassphrasePrompt`)
    - injects `sigstore.WithPrivateKeyFile(...)`
  - Fulcio flow: delegates to `fulcioOption(...)`
  - Rekor flow: parses `params.RekorURL`, injects `rekor.WithRekor(...)`
  - final construction via `sigstore.NewSigner(opts...)`
- `fulcioOption(f, options)`
  - Validates and parses `FulcioURL`.
  - OIDC mode handling:
    - `StaticToken`: requires `OIDCIDToken`, uses `WithFulcioAndPreexistingOIDCIDToken`
    - `DeviceGrant`: requires issuer URL, uses `WithFulcioAndDeviceAuthorizationGrantOIDC(..., options.Stdout)`
    - `Interactive`: requires issuer URL, uses `WithFulcioAndInteractiveOIDC(..., options.Stdin, options.Stdout)`
  - Explicit errors for missing/unknown mode and internal inconsistency.

### Dependencies
- Internal packages:
  - `pkg/cli` (passphrase file read)
  - `pkg/cli/sigstore/params` (parameter model + parser)
  - `signature/signer` (returned signer type)
  - `signature/sigstore`, `.../fulcio`, `.../rekor` (option constructors)
- Stdlib:
  - `errors`, `fmt`, `io`, `net/url`

### Integration role
Acts as the CLI-layer adapter between declarative signing config and runtime signer instantiation. It centralizes validation/erroring for required sigstore/Fulcio/Rekor inputs before lower-level signing code is invoked.

### Risks / edge cases
- `options` is assumed non-nil; missing nil checks can panic when accessing `options.*`.
- `options.Stdin/Stdout` may be nil in interactive/device modes, potentially breaking user interaction downstream.
- Passphrase is handled as Go `string` then `[]byte`; sensitive data lifetime is not explicitly scrubbed.
- Errors from private-key passphrase callback are returned directly (no context wrapping), potentially reducing diagnostics consistency.
- URL validation is syntactic (`url.Parse`), not semantic/reachability validation.

### Study notes
- Compare with `params.ParseFile` schema to confirm mandatory vs optional fields and how strict validation is split.
- Trace `sigstore.NewSigner` and Fulcio/Rekor option handlers to see runtime behavior with nil `Stdin/Stdout`.
- Verify how caller lifecycle handles `Signer.Close()` (required by comments) and whether failures can leak resources.

