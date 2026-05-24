# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/attestations/parse.go

Source group: `group-033575-06545c1d26e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/attestations/parse.go`

### Purpose
Parses and validates BuildKit attestation-related input flags into a normalized structure:
- Input: flat `map[string]string` (mixed build options/build args).
- Output: `map[attestationType]map[attrKey]attrValue` for supported attestation types.

It also applies defaults for known attestation types (`sbom`, `provenance`).

### Important Symbols / Configuration
- Constants:
  - `KeyTypeSbom = "sbom"`
  - `KeyTypeProvenance = "provenance"`
  - `defaultSBOMGenerator = "docker/buildkit-syft-scanner:stable-1"`
  - `defaultSLSAVersion = string(provenancetypes.ProvenanceSLSA1)`
- `Filter(v map[string]string) map[string]string`
  - Keeps only keys prefixed with:
    - `attest:`
    - `build-arg:BUILDKIT_ATTEST_`
- `Parse(values map[string]string) (map[string]map[string]string, error)`
  - Normalizes keys to lowercase.
  - Recognizes the two prefixes above via `strings.CutPrefix`.
  - Pre-seeds defaults by type:
    - `sbom` gets `generator`
    - `provenance` gets `version`
  - Parses value as CSV-style fields (`csvvalue.Fields`), then each field as `key=value` (`SplitN(..., 2)`).
  - Bare key (no `=`) becomes `key=""`.
- `Validate(values map[string]map[string]string) (...)`
  - Rejects unknown top-level attestation types.

### Dependencies
- `strings` (prefix/case/splitting operations).
- `github.com/tonistiigi/go-csvvalue` for robust CSV-like option parsing.
- `github.com/pkg/errors` for wrapped/contextual errors.
- `provenancetypes` for default SLSA provenance version constant.

### Integration Role
This file is a boundary parser between user-provided build options and internal attestation configuration:
- Accepts both direct attestation keys and build-arg-style attestation keys.
- Produces a validated, normalized map used by downstream attestation/SBOM/provenance logic.
- Enforces supported attestation types early.

### Risks / Edge Cases
- Unknown type fails hard in `Validate` (strict allowlist).
- Lowercasing type keys is intentional; attribute keys are not lowercased.
- Duplicate fields overwrite earlier values (`attrs[key] = value`).
- Field without `=` silently becomes empty value; may mask user typos.
- Default values can be overridden by parsed user attributes.
- Any CSV parse failure aborts parsing for all attests.

### Study Notes
- Prefix handling supports two UX paths (`attest:` and `BUILDKIT_ATTEST_` build args).
- Validation is done after parsing/defaulting, so unsupported keys are rejected even if syntactically valid.
- `Filter` and `Parse` share prefix logic; behavior should stay aligned if prefixes evolve.

