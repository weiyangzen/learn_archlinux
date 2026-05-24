# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/purl/image.go

Source group: `group-033685-b8e4264f79a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/purl/image.go`

### Purpose
Utility for round-tripping container image identifiers between:
- OCI/distribution-style image references (`repo[:tag][@digest]`, optionally platform)
- Package URL (purl) strings

It provides two conversion entry points:
- `RefToPURL(...)`
- `PURLToRef(...)`

### Important symbols and behavior
- `RefToPURL(purlType, ref, platform)`
  - Parses and normalizes image refs with `reference.ParseNormalizedNamed`.
  - If ref is canonical (`@digest`), emits `digest` qualifier.
  - If not canonical, forces tag default via `reference.TagNameOnly` (implicit `:latest` path).
  - Uses tag as purl `version`.
  - Splits familiar name into `namespace` + leaf `name`.
  - Normalizes platform via `platforms.Normalize` and emits as `platform` qualifier.
  - Builds purl via `packageurl.NewPackageURL(...).ToString()`.

- `PURLToRef(purl)`
  - Parses purl via `packageurl.FromString`.
  - Enforces `p.Type == "docker"` (hard constraint).
  - Rebuilds reference from `namespace/name`.
  - Interprets `version` as digest if parseable, else as tag.
  - Reads qualifiers:
    - `platform`: parsed via `platforms.Parse`, then explicitly clears `OSVersion` / `OSFeatures` to undo host-injected defaults.
    - `digest`: validated/parsed and merged with ref; conflicts with digest-in-version cause error.
  - If neither version nor digest exists, defaults to `:latest`.
  - Final canonical normalization via `reference.ParseNormalizedNamed(...).String()`.

### Dependencies
- `github.com/distribution/reference`: image-reference parsing/normalization.
- `github.com/package-url/packageurl-go`: purl parse/serialize.
- `github.com/containerd/platforms`: platform parse/normalize/format.
- `github.com/opencontainers/go-digest`: digest validation.
- `github.com/opencontainers/image-spec/specs-go/v1`: `Platform` struct.
- `github.com/pkg/errors`: wrapped/contextual errors.

### Integration role
Acts as a compatibility layer between container image naming semantics and package-url semantics, including platform metadata. Likely used where BuildKit needs stable package identifiers and reverse resolution back to pullable image refs.

### Risks / edge cases
- Asymmetry: `RefToPURL` accepts arbitrary `purlType`; `PURLToRef` only accepts `"docker"`.
- Dual digest sources (`version` and `digest` qualifier) can conflict; code errors on mismatch.
- Platform parsing depends on containerd behavior; code mitigates host-derived `OSVersion`/`OSFeatures`, but other inferred fields may still be subtle.
- Namespace/name split uses last `/`; correctness relies on familiar-name normalization rules.
- Qualifier handling is key-based with simple iteration; duplicate qualifiers are not explicitly deduplicated.

### Study notes
- Review distribution `reference` interfaces (`Named`, `Tagged`, `Canonical`) to understand conversion branches.
- Verify purl examples for docker in package-url spec, especially digest/tag representation conventions.
- Pay attention to platform string fidelity and why host leakage needed explicit resets (documented in comments/linked PRs).

