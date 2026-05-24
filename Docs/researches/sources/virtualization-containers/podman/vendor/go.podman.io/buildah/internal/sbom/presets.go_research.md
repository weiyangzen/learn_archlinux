# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/sbom/presets.go

Source group: `group-035577-ef2d7eb8e427`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/sbom/merge.go`

- **Purpose:** Implements SBOM merge behavior for Buildah across supported strategies (CycloneDX, SPDX, and raw concatenation), and emits a normalized PURL dependency file.
- **Important symbols/configuration:**
  - `Merge(...)`: main entrypoint; switches on `define.SBOMMergeStrategy`.
  - `mergeSlicesWithoutDuplicates(...)`: generic dedupe+append helper for JSON array fields.
  - `getComponentNameVersionPurl`, `getPackageNameVersionInfoPurl`, `getLicenseID`: key extractors for dedupe identity and PURL harvesting.
  - `decodeJSON` / `encodeJSON`: file-to-map JSON I/O helpers.
  - Output PURL schema: `{"image_contents":{"dependencies":[...]}}` via local `purlDocument`.
- **Dependencies:**
  - Stdlib: `encoding/json`, `fmt`, `io`, `os`, `sort`.
  - Internal enum source: `go.podman.io/buildah/define` (merge strategy constants).
- **Integration role:**
  - Called after scanner output generation to merge base SBOM (`inputOutputSBOM`) with new SBOM (`inputSBOM`).
  - Collects unique package URLs during merge and always writes `outputPURL` if merge succeeds.
  - For CycloneDX dedupe key is `name@version`; for SPDX package dedupe key is `name@versionInfo`; SPDX licensing info merged by `licenseId`.
- **Risks/edge cases:**
  - Deduping by `name+version` (or SPDX equivalent) can collapse distinct artifacts sharing same name/version but different supplier/namespace.
  - `getLicenseID` returns `""` without error when record is not an object; malformed entries may all collapse under empty key.
  - `mergeSlicesWithoutDuplicates` treats missing/non-array fields as empty silently, potentially masking schema drift.
  - `SBOMMergeStrategyCat` appends bytes directly with no delimiter/structure validation, so result may be non-JSON if inputs are JSON docs.
  - PURL extraction is format-specific (CycloneDX `purl`, SPDX `externalRefs` with `PACKAGE-MANAGER` + `purl`) and may miss alternative encodings.
- **Study notes:**
  - This file is intentionally schema-light (`map[string]any`) for compatibility across generator variations.
  - Merge is asymmetric: base file is modified in place; only new keys from merge doc are appended.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/internal/sbom/presets.go`

- **Purpose:** Defines built-in SBOM scanner presets and resolves a preset by user-supplied type name.
- **Important symbols/configuration:**
  - `Preset(name string) (*define.SBOMScanOptions, error)`.
  - Preset fields include:
    - `Type` aliases (e.g., `syft`, `syft-cyclonedx`, `trivy-spdx`).
    - Scanner container `Image` (`ghcr.io/anchore/syft`, `ghcr.io/aquasecurity/trivy`).
    - Two `Commands` per preset for `{ROOTFS}` and `{CONTEXT}` scans.
    - `MergeStrategy` mapped to CycloneDX or SPDX merge behavior.
  - Comments note docs must stay synced with manpages (`buildah-commit.1.md`, `buildah-build.1.md`).
- **Dependencies:**
  - Stdlib package `slices` for `slices.Contains`.
  - `go.podman.io/buildah/define` for `SBOMScanOptions` and merge strategy constants.
- **Integration role:**
  - Acts as lookup table from CLI/user preset name to runtime scan configuration.
  - Couples scanner output format (`cyclonedx-json`, `spdx-json`, Trivy formats) to downstream merge logic in `merge.go`.
- **Risks/edge cases:**
  - Returns `(nil, nil)` on unknown preset; callers must explicitly check for `nil` preset.
  - Returned pointer is to loop-local copy of matched preset; safe for reading, but mutations won’t affect a shared preset registry.
  - Hardcoded image references and command flags can drift from upstream scanner behavior over time.
- **Study notes:**
  - Empty string in first Syft preset `Type` implies a default/fallback alias behavior.
  - Placeholder tokens (`{ROOTFS}`, `{CONTEXT}`, `{OUTPUT}`) indicate command templating occurs elsewhere.

