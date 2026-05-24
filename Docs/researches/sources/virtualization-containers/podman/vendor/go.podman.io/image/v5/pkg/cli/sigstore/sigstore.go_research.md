# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/cli/sigstore/sigstore.go

Source group: `group-035709-762a5ff6eda6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/cli/sigstore/sigstore.go`

### Purpose
Builds a `sigstore`-backed image signer from signing parameter-file data for Podman/image CLI flows. It translates parsed config into `sigstore.Option` values and validates required fields for private-key, Fulcio, and Rekor setup.

### Important symbols / configuration
- `type Options`
- `PrivateKeyPassphrasePrompt func(keyFile string) (string, error)`: callback for interactive passphrase retrieval.
- `Stdin io.Reader`, `Stdout io.Writer`: required by interactive/device OIDC flows.
- `NewSignerFromParameterFile(path, options)`: entrypoint that parses parameter file (`params.ParseFile`) then delegates.
- `newSignerFromParameterData(params, options)`: core option assembly and validation logic.
- `fulcioOption(f, options)`: validates Fulcio/OIDC config and returns mode-specific Fulcio option.
- Key config branches:
- Private key: `PrivateKeyFile` + either `PrivateKeyPassphraseFile` or prompt callback.
- Fulcio: requires `FulcioURL`; OIDC mode decides required fields (`OIDCIDToken` or issuer/client fields).
- Rekor: optional `RekorURL` parsed and attached via `rekor.WithRekor`.

### Dependencies
- Internal packages:
- `pkg/cli` for `ReadPassphraseFile`.
- `pkg/cli/sigstore/params` for parameter schema + parse.
- `signature/signer` return type.
- `signature/sigstore`, `.../fulcio`, `.../rekor` for signer option construction.
- Stdlib:
- `errors`, `fmt`, `io`, `net/url` for validation/parsing and wrapping errors.

### Integration role
Acts as the CLI-to-signing bridge:
- Consumes user/config-file signing parameters.
- Produces a configured `*signer.Signer` (`sigstore.NewSigner(opts...)`).
- Encodes policy for how config fields map to sigstore signing backends (key-based, Fulcio OIDC, Rekor transparency log).

### Risks / edge cases
- `options` is dereferenced without nil checks in several branches; nil caller options can panic.
- For interactive/device modes, missing `options.Stdin`/`options.Stdout` may break runtime behavior (not validated here).
- Passphrase is handled as `string` then converted to `[]byte`; string lifetime can increase secret exposure in memory.
- Error from passphrase retrieval is returned directly (not wrapped with path/context), reducing diagnosability.
- URL parsing only checks syntax; no validation of scheme/host policy.

### Study notes
- Control flow is intentionally strict: most missing config returns explicit user-facing errors (`missing fulcioURL`, `missing oidcMode`, etc.).
- `OIDCModeStaticToken` is handled early; repeated handling in `switch` is a guard for internal inconsistency.
- Caller contract matters: returned signer must be closed, and caller is expected to provide passphrase prompt when needed.

