# Research: sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2019-09/schema

Source group: `group-037390-6e8d74d1813a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2019-09/schema`

### Purpose
Defines the **JSON Schema Draft 2019-09 meta-schema** entrypoint used to validate schemas that claim `"$schema": "https://json-schema.org/draft/2019-09/schema"`. It composes core vocabularies and preserves some legacy keywords for compatibility.

### Important Symbols / Configuration
- `"$schema"` and `"$id"` both point to the 2019-09 canonical meta-schema URI.
- `"$vocabulary"` declares supported vocabularies and whether each is required:
  - `core`, `applicator`, `validation`, `meta-data`, `content`: `true`
  - `format`: `false` (recognized but not required for full validation support)
- `"$recursiveAnchor": true` enables recursive schema reference behavior.
- `"allOf"` aggregates six sub-meta-schemas:
  - `meta/core`, `meta/applicator`, `meta/validation`, `meta/meta-data`, `meta/format`, `meta/content`
- Top-level `"type": ["object", "boolean"]` matches JSON Schema’s allowance of boolean schemas.
- Legacy compatibility properties:
  - `"definitions"` retained (comment notes replacement by `"$defs"`), allows recursive subschemas.
  - `"dependencies"` retained (comment notes transition to `dependentSchemas` / `dependentRequired`), allows either subschema or string-array forms.

### Dependencies
- Internal `$ref` links to sibling meta-schema documents.
- Uses `meta/validation#/$defs/stringArray` for legacy dependencies array form.
- Depends on implementation support for `$recursiveRef` / `$recursiveAnchor` semantics in the hosting validator.

### Integration Role
In this vendored `jsonschema/v6` package, this file is a foundational spec artifact: it tells the validator what a valid draft-2019-09 schema looks like and how to interpret vocabulary composition and recursive references.

### Risks / Edge Cases
- If referenced `meta/*` files are missing or mismatched, meta-validation can fail or become inconsistent.
- Legacy keyword retention (`definitions`, `dependencies`) may mask migration issues in user schemas.
- `format` vocabulary marked optional can lead to differing behavior across runtimes (annotation-only vs assertion-style handling).

### Study Notes
- Compare this with newer drafts (e.g., 2020-12) to track vocabulary and recursion model evolution.
- Focus on how `$recursiveRef` interacts with nested schemas in this library’s resolver.
- Note transitional intent: this meta-schema is both standards-compliant and migration-friendly for older schema authors.

