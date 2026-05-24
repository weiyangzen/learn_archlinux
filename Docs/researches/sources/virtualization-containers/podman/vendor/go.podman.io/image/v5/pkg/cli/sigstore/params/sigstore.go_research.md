# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/cli/sigstore/params/sigstore.go

Source group: `group-035710-470880bdfcbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/cli/sigstore/params/sigstore.go`

### Purpose
Defines the YAML schema for sigstore signing parameter files and provides a strict parser (`ParseFile`) that loads this config from disk into typed Go structs.

### Important symbols / configuration
- `SigningParameterFile`
  - Top-level config model for signing.
  - Key fields:
    - `PrivateKeyFile`, `PrivateKeyPassphraseFile`: local key-based signing inputs.
    - `Fulcio *SigningParameterFileFulcio`: enables Fulcio flow (short-lived key + cert).
    - `RekorURL`: optional transparency log upload target.
- `SigningParameterFileFulcio`
  - Fulcio-specific settings:
    - `FulcioURL` (required per comment).
    - `OIDCMode` (required per comment) controls token acquisition.
    - `OIDCIDToken` for `staticToken`.
    - `OIDCIssuerURL`, `OIDCClientID`, `OIDCClientSecret` for `deviceGrant`/`interactive`.
- `OIDCMode` + constants
  - `OIDCModeStaticToken = "staticToken"`
  - `OIDCModeDeviceGrant = "deviceGrant"`
  - `OIDCModeInteractive = "interactive"`
- `ParseFile(path string) (*SigningParameterFile, error)`
  - Reads file, YAML-decodes into struct, returns wrapped errors with file path context.
  - Uses `dec.KnownFields(true)` to reject unknown YAML keys.

### Dependencies
- Standard library: `bytes`, `fmt`, `os`.
- External: `gopkg.in/yaml.v3` for decoding with strict field checking.

### Integration role
- Acts as the low-level parameter-file contract for sigstore signing in vendored `go.podman.io/image`.
- Comments explicitly direct most consumers to higher-level `c/image/pkg/cli/sigstore` instead of using this package directly; this package is mainly schema + parse utility and for programmatic file generation use cases.

### Risks / caveats
- Required-ness is documented in comments but not validated here; semantic validation must happen in higher layers.
- Typo in comment (`passprase`) is harmless but indicates docs/code sync needs care.
- Strict YAML mode (`KnownFields`) can break older configs if keys drift; good for safety, risky for compatibility if schema changes.
- Pointer `Fulcio` and mode-specific fields permit structurally valid but semantically incomplete combinations unless validated elsewhere.

### Study notes
- Track sync note: both structs say to keep fields aligned with `docs/containers-sigstore-signing-params.yaml.5.md`.
- To understand runtime behavior, next file to inspect is the higher-level consumer (`pkg/cli/sigstore`) where required field checks and signer construction likely occur.

