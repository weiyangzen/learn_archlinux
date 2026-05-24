# Research: sources/virtualization-containers/moby/vendor/github.com/spdx/tools-golang/spdx/v2/common/creation_info.go

Source group: `group-033978-7edcf9ea26ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `annotation.go`
- **Purpose:** Models SPDX `Annotator` values that are encoded as a single string (`"<Type>: <Value>"`) rather than nested JSON objects.
- **Important symbols/config:**
  - `type Annotator { Annotator, AnnotatorType string }`
  - `(*Annotator).UnmarshalJSON`: trims quotes, splits on first `:`, assigns type/value.
  - `(Annotator).MarshalJSON`: emits `"Type: Value"` via shared JSON marshal helper.
- **Dependencies:** `fmt`, `strings`, and internal `github.com/spdx/tools-golang/json/marshal`.
- **Integration role:** Normalizes annotation identity fields across JSON/YAML I/O for SPDX v2 structures.
- **Risks:** No strict validation of allowed types (`Person|Organization|Tool`); empty marshal returns `[]byte{}` (can be surprising vs explicit error/null); parser is sensitive to malformed delimiter usage.
- **Study notes:** Compare behavior with `Creator`, `Supplier`, and `Originator` for consistency and potential shared parsing utilities.

## `checksum.go`
- **Purpose:** Defines checksum algorithm enum-like constants and the SPDX checksum payload struct.
- **Important symbols/config:**
  - `type ChecksumAlgorithm string` with spec-listed constants (`SHA1`, `SHA256`, `BLAKE3`, etc.).
  - `type Checksum { Algorithm ChecksumAlgorithm; Value string }`.
- **Dependencies:** None beyond language built-ins.
- **Integration role:** Shared primitive used by package/file models that need SPDX checksum fields.
- **Risks:** Type is string-backed with no runtime validation; insecure/legacy algorithms (`MD5`, `MD4`, etc.) remain representable by design.
- **Study notes:** Validation likely occurs elsewhere (or not at all); check callers for enforcement of required algorithms per policy.

## `creation_info.go`
- **Purpose:** Handles SPDX `Creator` field with split type/value semantics in one-line text form.
- **Important symbols/config:**
  - `type Creator { Creator, CreatorType string }`
  - `(*Creator).UnmarshalJSON`: parse `"Type: Value"`.
  - `(Creator).MarshalJSON`: emit same one-line form.
- **Dependencies:** `fmt`, `strings`, internal `json/marshal`.
- **Integration role:** Supports SPDX Creation Info serialization/deserialization for JSON and YAML paths.
- **Risks:** Allowed types are documented but not enforced; empty marshal returns empty bytes, mirroring `Annotator` behavior.
- **Study notes:** Nearly duplicate of `annotation.go`; candidate for shared helper to reduce drift.

## `external.go`
- **Purpose:** Central constant catalog for SPDX external reference categories/types and relationship type strings.
- **Important symbols/config:**
  - External ref categories/types (`SECURITY`, `PACKAGE-MANAGER`, `PERSISTENT-ID`, etc.).
  - Relationship types (`DEPENDS_ON`, `CONTAINS`, `GENERATED_FROM`, `OTHER`, many more).
- **Dependencies:** None.
- **Integration role:** Prevents scattered string literals; improves interoperability with SPDX canonical keywords.
- **Risks:** Pure constants; main risk is typo or spec drift (new/changed SPDX relationship/reference types not reflected).
- **Study notes:** Good target for spec-sync checks during vendored dependency upgrades.

## `identifier.go`
- **Purpose:** Core parser/renderer for SPDX identifiers with/without prefixes:
  - `DocumentRef-...`
  - `SPDXRef-...`
  - combined document-scoped IDs and special sentinel IDs.
- **Important symbols/config:**
  - Prefix constants: `spdxRefPrefix`, `documentRefPrefix`.
  - Types: `DocumentID`, `ElementID`, `DocElementID`.
  - Marshal/unmarshal pairs for all three.
  - Helpers: `trim...Prefix`, `prefix...`, `MakeDocElementID`, `MakeDocElementSpecial`, `RenderElementID`, `RenderDocElementID`.
  - Special IDs supported: `NONE`, `NOASSERTION`.
- **Dependencies:** `fmt`, `strings`, internal `json/marshal`.
- **Integration role:** Foundational identity handling used across relationships, annotations, and cross-document references.
- **Risks:**
  - `DocElementID.UnmarshalJSON` can leave stale fields if reused instance isn’t zeroed before parsing.
  - If input has `DocumentRef-...` without `:SPDXRef-...`, method returns `nil` after setting only `DocumentRefID` (potentially invalid partial state).
  - Special IDs are hardcoded to two values only.
- **Study notes:** High-impact file for correctness; review all callers that assume fully populated `DocElementID`.

## `package.go`
- **Purpose:** Models package-party identity fields (`Supplier`, `Originator`) and package verification code.
- **Important symbols/config:**
  - `Supplier` / `Originator` support either `"NOASSERTION"` or `"Type: Value"`.
  - Marshal methods return explicit errors for invalid states.
  - `PackageVerificationCode` with `Value` plus optional `ExcludedFiles`.
- **Dependencies:** `fmt`, `strings`, internal `json/marshal`.
- **Integration role:** Encodes SPDX package metadata fields that are frequently required in SBOM package entries.
- **Risks:**
  - Inconsistent whitespace handling (`Originator` uses `TrimLeft`, `Supplier` uses `TrimSpace`), can produce subtle formatting differences.
  - Commented cardinality for verification code is not enforced in type/methods.
  - `NOASSERTION` logic is case-sensitive literal.
- **Study notes:** Compare with SPDX spec cardinality handling in higher-level validators/builders.

## `snippet.go`
- **Purpose:** Defines SPDX snippet range structures for byte/line pointers into files.
- **Important symbols/config:**
  - `SnippetRangePointer { Offset, LineNumber, FileSPDXIdentifier }`
  - `SnippetRange { StartPointer, EndPointer }`
  - JSON tags use `omitempty` on numeric fields.
- **Dependencies:** `ElementID` from same package.
- **Integration role:** Shared low-level model for SPDX snippet entities referencing file IDs and precise ranges.
- **Risks:** No local validation for start/end ordering, negative/zero values, or required cardinality; `omitempty` on `Offset` may hide zero values even where spec expects mandatory fields.
- **Study notes:** Validation responsibility appears external; verify snippet builder/parser layers enforce SPDX section 5 constraints.

