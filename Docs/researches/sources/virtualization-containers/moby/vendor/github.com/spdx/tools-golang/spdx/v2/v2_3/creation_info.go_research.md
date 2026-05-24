# Research: sources/virtualization-containers/moby/vendor/github.com/spdx/tools-golang/spdx/v2/v2_3/creation_info.go

Source group: `group-033981-20a8b1ca20fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/spdx/tools-golang/spdx/v2/v2_3/annotation.go`
- **Purpose**: Defines SPDX 2.3 `Annotation` model (section 12) for document/package/file-level annotations.
- **Important symbols/config**:
  - `Annotation.Annotator` (`common.Annotator`)
  - `Annotation.AnnotationDate`, `AnnotationType`, `AnnotationComment`
  - `AnnotationSPDXIdentifier` is intentionally excluded from JSON/YAML (`json:"-"`) because hierarchical formats already imply target context.
- **Dependencies**: `github.com/spdx/tools-golang/spdx/v2/common` types.
- **Integration role**: Embedded in `Document`, `Package`, and `File` collections as structured annotation payloads.
- **Risks**:
  - No in-struct validation for date format or allowed type (`REVIEW`/`OTHER`); invalid values can deserialize silently.
- **Study notes**:
  - Field tags reflect wire format expectations; target binding is format-dependent (explicit in tag/value formats, implicit in JSON tree).

### `sources/virtualization-containers/moby/vendor/github.com/spdx/tools-golang/spdx/v2/v2_3/creation_info.go`
- **Purpose**: Models SPDX document creation info (section 6.7–6.10).
- **Important symbols/config**:
  - `LicenseListVersion` optional.
  - `Creators []common.Creator` mandatory list.
  - `Created` timestamp string.
  - `CreatorComment` optional (`json:"comment,omitempty"`).
- **Dependencies**: `common.Creator` from SPDX shared types.
- **Integration role**: Referenced by `Document.CreationInfo` pointer; central metadata block for document provenance.
- **Risks**:
  - Timestamp and cardinality are documented but not enforced here.
- **Study notes**:
  - Minimal DTO-style struct; validation likely expected in higher-level tooling.

### `sources/virtualization-containers/moby/vendor/github.com/spdx/tools-golang/spdx/v2/v2_3/document.go`
- **Purpose**: Core SPDX 2.3 document model + custom JSON unmarshalling logic to normalize relationships.
- **Important symbols/config**:
  - Constants: `Version = "SPDX-2.3"`, `DataLicense = "CC0-1.0"`.
  - `Document` contains creation info, packages, files, licenses, relationships, annotations, snippets.
  - `ConvertFrom` sets `SPDXVersion` during struct conversion.
  - `UnmarshalJSON`:
    - Reads base document and `documentDescribes` extras.
    - Removes `nil` relationships.
    - Deduplicates relationships via serialized key.
    - Normalizes inverse relation types (`CONTAINED_BY`↔`CONTAINS`, `DESCRIBED_BY`↔`DESCRIBES`) during dedupe.
    - Converts package `hasFiles` into explicit `CONTAINS` relationships.
- **Dependencies**:
  - `encoding/json`, `fmt`
  - `github.com/anchore/go-struct-converter`
  - SPDX `common` types/constants.
- **Integration role**:
  - Main ingestion boundary for SPDX JSON in this package version.
  - Bridges alternate JSON representations (`documentDescribes`, `hasFiles`) into canonical relationship graph.
- **Risks**:
  - Relationship uniqueness depends on string serialization format stability.
  - Duplicate comment in source (`build relationships for package hasFiles field`) suggests minor maintenance noise.
  - No strict validation for mandatory document fields.
- **Study notes**:
  - This file is key for behavior, not just schema; relationship synthesis is important for downstream graph consumers.

### `sources/virtualization-containers/moby/vendor/github.com/spdx/tools-golang/spdx/v2/v2_3/file.go`
- **Purpose**: SPDX file-level entity model (section 8), including deprecated compatibility fields.
- **Important symbols/config**:
  - Required anchors: `FileName`, `FileSPDXIdentifier`, `Checksums`, `FileCopyrightText`.
  - License/copyright/comment/notice/contributor/attribution fields.
  - Deprecated fields retained: `ArtifactOfProjects`, `FileDependencies`.
  - Internal-only `Snippets map[common.ElementID]*Snippet` excluded from serialization.
  - `Annotations []Annotation` supported.
- **Dependencies**: SPDX `common` for IDs/checksums.
- **Integration role**:
  - Represents scanned artifacts; links to snippet and annotation metadata.
  - Participates in package/document collections.
- **Risks**:
  - Mixed legacy + current fields may complicate consumer assumptions.
  - `Snippets` map is runtime-only and could be missed if callers expect serialized persistence.
- **Study notes**:
  - JSON schema gap is explicitly documented for deprecated `ArtifactOfProject` object shape.

### `sources/virtualization-containers/moby/vendor/github.com/spdx/tools-golang/spdx/v2/v2_3/other_license.go`
- **Purpose**: Models extracted/non-SPDX-list license entries (section 10).
- **Important symbols/config**:
  - `LicenseIdentifier` (`licenseId`), `ExtractedText`, optional `name`, `seeAlsos`, `comment`.
- **Dependencies**: None beyond std language types.
- **Integration role**: Used by `Document.OtherLicenses` to preserve custom license text references used across file/package expressions.
- **Risks**:
  - No enforcement that `LicenseIdentifier` follows `LicenseRef-*` pattern.
- **Study notes**:
  - Pure data holder; correctness depends on producer-side validation.

### `sources/virtualization-containers/moby/vendor/github.com/spdx/tools-golang/spdx/v2/v2_3/package.go`
- **Purpose**: Defines SPDX package model (section 7) plus custom marshal/unmarshal behavior for compatibility and normalization.
- **Important symbols/config**:
  - Rich package metadata: supplier/originator, download location, checksums, licenses, dates, external refs, files, annotations.
  - Non-spec flags:
    - `IsUnpackaged`
    - `IsFilesAnalyzedTagPresent`
    - private `hasFiles` buffer for decode-time translation.
  - `UnmarshalJSON`:
    - Reads `hasFiles` and optional `filesAnalyzed`.
    - Defaults `FilesAnalyzed` to `true` when absent (spec behavior).
    - Marks explicit presence via `IsFilesAnalyzedTagPresent`.
  - `PackageExternalReference` custom JSON:
    - Rewrites category `_` to `-` on both marshal/unmarshal.
- **Dependencies**:
  - `encoding/json`, `strings`
  - `github.com/spdx/tools-golang/json/marshal`
  - SPDX `common` types.
- **Integration role**:
  - Core package node feeding document-level relationship synthesis (`Document.UnmarshalJSON` consumes `hasFiles`).
  - External reference normalization improves compatibility across producers using underscore variants.
- **Risks**:
  - Silent normalization of category strings may hide invalid producer output.
  - `hasFiles` is transient and only meaningful if document-level unmarshal path is used.
- **Study notes**:
  - Behavior here and in `document.go` must be studied together to understand final relationship graph.

### `sources/virtualization-containers/moby/vendor/github.com/spdx/tools-golang/spdx/v2/v2_3/relationship.go`
- **Purpose**: Minimal model for SPDX relationship entries (section 11).
- **Important symbols/config**:
  - `RefA`, `RefB` as `common.DocElementID`
  - `Relationship` string type and optional comment.
- **Dependencies**: SPDX `common` IDs.
- **Integration role**:
  - Shared graph edge type used by document post-processing and de-dup logic.
- **Risks**:
  - Relationship type is free-form string at struct level; malformed or unsupported values can pass through unless checked elsewhere.
- **Study notes**:
  - Critical primitive for cross-entity linkage; validation likely external.

### `sources/virtualization-containers/moby/vendor/github.com/spdx/tools-golang/spdx/v2/v2_3/review.go`
- **Purpose**: Backward-compat struct for deprecated SPDX review section (pre-2.0 behavior retained).
- **Important symbols/config**:
  - `Reviewer`, `ReviewerType`, `ReviewDate`, `ReviewComment` without JSON tags.
- **Dependencies**: None.
- **Integration role**:
  - Referenced as deprecated `Document.Reviews` with serialization disabled in `document.go`.
- **Risks**:
  - Lacks tags/validation; mainly legacy in-memory compatibility, not wire format.
- **Study notes**:
  - Should not be relied on for modern SPDX 2.3 interchange.

### `sources/virtualization-containers/moby/vendor/github.com/spdx/tools-golang/spdx/v2/v2_3/snippet.go`
- **Purpose**: Models SPDX snippet entity (section 9), including range-based attribution inside files.
- **Important symbols/config**:
  - Required IDs: `SnippetSPDXIdentifier`, `SnippetFromFileSPDXIdentifier`.
  - `Ranges []common.SnippetRange` captures line/byte spans.
  - License/comment/name/copyright.
  - `SnippetAttributionTexts` excluded from JSON/YAML (`json:"-"`).
- **Dependencies**: SPDX `common` for IDs and snippet range structure.
- **Integration role**:
  - Linked from document snippet list and file runtime snippet maps.
- **Risks**:
  - `SnippetAttributionTexts` non-serialized field may cause data loss expectations if callers assume round-trip persistence.
- **Study notes**:
  - Range semantics come from `common.SnippetRange`; inspect that type for precise offset/line behavior.

