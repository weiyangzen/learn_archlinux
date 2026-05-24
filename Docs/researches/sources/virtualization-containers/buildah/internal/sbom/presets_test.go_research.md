# Research: sources/virtualization-containers/buildah/internal/sbom/presets_test.go

Source group: `group-027278-7fa725f0837d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/internal/sbom/merge.go`
- **Purpose:** Implements SBOM merge behavior for multiple formats/strategies and emits a derived PURL dependency document.
- **Important symbols/config:**
  - `Merge(...)`: main entry; supports `CycloneDXByComponentNameAndVersion`, `SPDXByPackageNameAndVersionInfo`, and `Cat`.
  - `mergeSlicesWithoutDuplicates(...)`: generic dedupe merge for array fields using caller-provided key extraction.
  - Key extractors: `getComponentNameVersionPurl`, `getPackageNameVersionInfoPurl`, `getLicenseID`.
  - I/O helpers: `decodeJSON`, `encodeJSON`.
  - Always writes `outputPURL` JSON when merge succeeds, with sorted unique `dependencies`.
- **Dependencies:** Go stdlib (`encoding/json`, `os`, `io`, `sort`, `fmt`) and `go.podman.io/buildah/define` for merge-strategy enum.
- **Integration role:** Core internal SBOM post-processing step that consolidates scanner outputs and normalizes package URL output for downstream consumers.
- **Risks:**
  - Uses dynamic `map[string]any` parsing; schema drift or type mismatch surfaces at runtime.
  - Dedupe key is `name@version` (or SPDX variant), which may collapse distinct packages sharing same name/version but different qualifiers.
  - `getLicenseID` returns empty string with no error for non-map inputs, so malformed license entries may silently dedupe to `""`.
  - `Cat` strategy appends raw bytes; not format-aware and can create invalid combined documents.
- **Study notes:** Focus on dedupe semantics and PURL extraction logic (`externalRefs` SPDX filtering for `PACKAGE-MANAGER` + `purl`), since these define merge correctness.

### `sources/virtualization-containers/buildah/internal/sbom/merge_test.go`
- **Purpose:** Unit coverage for JSON helpers, field extractors, and slice-dedupe merge utility.
- **Important symbols/config:**
  - `TestEncodeJSON`/`TestDecodeJSON`: verifies serialization/deserialization behavior and error path on non-JSON input.
  - Extractor tests: `TestGetComponentNameVersionPurl`, `TestGetPackageNameVersionInfoPurl`, `TestGetLicenseID`.
  - Dedupe tests: fixed-key collision, dynamic-key merge, noop with `nil` merge map, missing slice field handling.
- **Dependencies:** `testing`, stdlib fs/path, `stretchr/testify` (`assert`, `require`).
- **Integration role:** Guards low-level merge primitives used by `Merge`, reducing regression risk when schemas/strategies evolve.
- **Risks/gaps:**
  - No end-to-end tests for `Merge` strategy branches or `outputPURL` sorting/content.
  - Error-path coverage for malformed component/package/license types is partial.
  - `Cat` strategy behavior is untested.
- **Study notes:** Good reference for expected keying behavior (`name[@version]`), and for how tolerant `mergeSlicesWithoutDuplicates` is with absent/non-slice fields.

### `sources/virtualization-containers/buildah/internal/sbom/presets.go`
- **Purpose:** Defines built-in SBOM scanner presets and resolves them by user-facing type alias.
- **Important symbols/config:**
  - `Preset(name string)`: returns `*define.SBOMScanOptions` or `nil` if unknown.
  - Presets for `syft` and `trivy`, each with CycloneDX and SPDX variants.
  - Command templates include placeholders `{ROOTFS}`, `{CONTEXT}`, `{OUTPUT}`.
  - Merge strategy is bound per format (`CycloneDX...` vs `SPDX...`).
  - Comment warns docs must stay in sync with preset definitions.
- **Dependencies:** `slices.Contains` (Go stdlib `slices`) and `go.podman.io/buildah/define`.
- **Integration role:** Acts as policy/config lookup linking scanner image + command invocation + merge behavior for higher-level build/commit flows.
- **Risks:**
  - Hardcoded container images/tags and command syntax can drift from scanner upstream behavior.
  - Unknown preset returns `(nil, nil)`; callers must distinguish “not found” from “error”.
  - Preset/doc sync is manual and comment-enforced only.
- **Study notes:** This is the format/strategy switchboard; any new scanner or alias must be added here and tested.

### `sources/virtualization-containers/buildah/internal/sbom/presets_test.go`
- **Purpose:** Validates preset-name lookup contract for known aliases and unknown values.
- **Important symbols/config:**
  - Table-style map of names to expected existence.
  - Asserts known presets return non-nil with non-empty `Commands`; unknown names return `nil`.
- **Dependencies:** `testing`, `stretchr/testify`.
- **Integration role:** Lightweight guard that alias mapping remains stable for CLI/user inputs.
- **Risks/gaps:**
  - Does not validate exact image, command text, or merge strategy per preset.
  - No assertion around doc-sync comment requirements.
- **Study notes:** Useful as a quick safety net for alias additions/removals, but insufficient for deeper preset correctness.

