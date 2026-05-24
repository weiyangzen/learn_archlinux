# Research: sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2020-12/schema

Source group: `group-037392-31c460ab5060`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2020-12/schema`

**Purpose**
- This is the JSON Schema Draft 2020-12 top-level meta-schema definition.
- It declares which vocabularies are required and composes the core/meta validation behavior via `allOf` references to sub-metaschemas.

**Important symbols / configuration**
- `"$schema"` and `"$id"` both point to `https://json-schema.org/draft/2020-12/schema` (self-identifying canonical metaschema).
- `"$vocabulary"` enables required vocabularies:
  - core, applicator, unevaluated, validation, meta-data, format-annotation, content.
- `"$dynamicAnchor": "meta"` defines a dynamic resolution anchor used by `"$dynamicRef": "#meta"`.
- `allOf` includes modular subschemas: `meta/core`, `meta/applicator`, `meta/unevaluated`, `meta/validation`, `meta/meta-data`, `meta/format-annotation`, `meta/content`.
- `type: ["object", "boolean"]` reflects JSON Schema’s rule that schemas can be objects or booleans.
- Backward-compatibility properties are retained and marked deprecated:
  - `definitions` (replaced by `$defs`)
  - `dependencies` (split into `dependentSchemas` / `dependentRequired`)
  - `$recursiveAnchor` (replaced by `$dynamicAnchor`)
  - `$recursiveRef` (replaced by `$dynamicRef`)

**Dependencies**
- Relies on sibling metaschema modules via relative `$ref` targets (`meta/*`).
- Uses definitions from `meta/validation` and `meta/core` fragments (e.g., `stringArray`, `anchorString`, `uriReferenceString`).
- Depends on correct dynamic reference behavior (`$dynamicRef`) in the validator implementation.

**Integration role**
- Serves as the authoritative validation schema for Draft 2020-12 schemas in this vendored `jsonschema/v6` package.
- Acts as a composition root tying multiple vocabulary metaschemas into one entrypoint.

**Risks / edge cases**
- If referenced `meta/*` files are missing/misaligned, metaschema validation will fail.
- Incorrect validator handling of `$dynamicAnchor`/`$dynamicRef` can produce subtle resolution bugs.
- Deprecated keywords are still accepted here; consumers may unintentionally keep legacy patterns.

**Study notes**
- Good file to understand Draft 2020-12 structure at a high level before diving into each `meta/*` module.
- Pay attention to the compatibility block in `properties`; it encodes migration guidance from earlier drafts.

