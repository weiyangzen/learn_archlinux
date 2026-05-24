# Research: sources/virtualization-containers/moby/vendor/github.com/sigstore/rekor/pkg/generated/models/search_log_query.go

Source group: `group-033940-b0228b5cb94a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `search_log_query.go`

**Purpose**
- Defines generated API model `SearchLogQuery` for Rekor log search requests, including custom JSON (un)marshal logic for polymorphic `entries`.

**Important symbols/config**
- `SearchLogQuery` fields:
- `entriesField []ProposedEntry` (internal storage for `entries` payload).
- `EntryUUIDs []string` with min/max items `1..10`, regex `^([0-9a-fA-F]{64}|[0-9a-fA-F]{80})$`.
- `LogIndexes []*int64` with min/max items `1..10`, each non-nil value must be `>= 0`.
- `UnmarshalJSON` uses `UnmarshalProposedEntrySlice(..., runtime.JSONConsumer())` for polymorphic entry decoding.
- `MarshalJSON` merges base fields + `entries` via `swag.ConcatJSON`.
- `Validate` and `ContextValidate` enforce structural and nested validation.

**Dependencies**
- `go-openapi` packages: `errors`, `runtime`, `strfmt`, `swag`, `validate`.
- Internal model dependency: `ProposedEntry` + its `Validate`/`ContextValidate`.

**Integration role**
- Request model for Rekor search endpoints in vendored Moby Sigstore/Rekor client/server model layer.
- Bridges raw JSON payloads to strongly validated Go structs, especially for mixed `entries` types.

**Risks**
- Generated file: manual edits will be overwritten.
- `contextValidateEntries` returns early when first entry is zero-value, potentially skipping later entries.
- Uses pointer slice for `LogIndexes`; nil elements are silently skipped (intentional but easy to misread).

**Study notes**
- Compare with sibling generated models to understand Rekor’s polymorphic pattern (`entriesField` + custom marshal/unmarshal).
- Track where `SearchLogQuery` is bound to HTTP handlers to see how validation errors map to API responses.

---

## `tuf.go`

**Purpose**
- Defines top-level polymorphic Rekor entry model `TUF` (`kind: "tuf"`) with API version and schema payload.

**Important symbols/config**
- `TUF` fields:
- `APIVersion *string` required, semver regex validated.
- `Spec TUFSchema` required (`any` alias in separate file).
- `Kind() string` hardcodes `"tuf"`; `SetKind` is a no-op.
- `UnmarshalJSON` validates incoming `kind` matches `"tuf"` and rejects with HTTP-style `422` error otherwise.
- `MarshalJSON` always injects `"kind":"tuf"`.

**Dependencies**
- `go-openapi` `errors`, `strfmt`, `swag`, `validate`.
- Local `TUFSchema` type alias.

**Integration role**
- Acts as the typed envelope for Rekor TUF entries in the OpenAPI-generated model set.
- Enforces `kind` discriminator consistency at decode/encode boundaries.

**Risks**
- `Spec` only checked for non-nil; deep schema constraints are not enforced at this level.
- `SetKind` does nothing, which can surprise callers expecting mutable discriminator behavior.

**Study notes**
- Follow concrete schema versions (`tuf_v001_schema.go`) to see real validation depth.
- Check API handlers for how `422 invalid kind` is surfaced.

---

## `tuf_schema.go`

**Purpose**
- Declares `TUFSchema` as `type TUFSchema any`, a generic placeholder for versioned TUF spec objects.

**Important symbols/config**
- `TUFSchema` has no intrinsic validation or structure in this file.
- Swagger model tag indicates this is the schema abstraction point.

**Dependencies**
- None beyond language builtin `any`.

**Integration role**
- Enables `TUF.Spec` to accept different schema versions without compile-time coupling in the top-level type.

**Risks**
- Type safety is deferred; incorrect shape can pass unless validated elsewhere.
- Consumers must type-assert or re-validate concrete schema forms.

**Study notes**
- Look for conversion or dispatch logic mapping `apiVersion` to concrete `TUFV001Schema` (or other versions).

---

## `tuf_v001_schema.go`

**Purpose**
- Implements concrete `TUF v0.0.1` schema model and nested components (`Metadata`, `Root`).

**Important symbols/config**
- `TUFV001Schema`:
- Required `Metadata *TUFV001SchemaMetadata`.
- Required `Root *TUFV001SchemaRoot`.
- `SpecVersion string` marked read-only; context validation enforces read-only semantics.
- Nested structs `TUFV001SchemaMetadata` and `TUFV001SchemaRoot` each require `Content any` non-nil.
- Includes full `Validate`, `ContextValidate`, and binary marshal/unmarshal helpers.

**Dependencies**
- `go-openapi` `errors`, `strfmt`, `swag`, `validate`.
- Standard `context`, `errors` alias for typed error wrapping.

**Integration role**
- Provides the concrete payload contract behind `TUF.Spec` for version `0.0.1`.
- Ensures required TUF content blocks are present before processing/storage.

**Risks**
- `Content any` is minimally validated (presence only), so semantic correctness of embedded TUF JSON is unchecked here.
- Read-only `SpecVersion` enforcement depends on context-aware validation being invoked by caller.

**Study notes**
- Verify where `ContextValidate` is called in runtime path; without it, `spec_version` read-only protection may be bypassed.
- If stricter assurance is needed, add post-unmarshal semantic validators for TUF metadata/root content shape.

