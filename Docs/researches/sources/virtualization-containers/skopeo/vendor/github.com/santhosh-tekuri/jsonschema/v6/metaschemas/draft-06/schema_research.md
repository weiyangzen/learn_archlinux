# Research: sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft-06/schema

Source group: `group-037388-1fdb25012f6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft-06/schema`

**Purpose**
- JSON Schema Draft-06 meta-schema (self-describing schema) used to validate Draft-06 schema documents.
- Defines legal structure/types/defaults for schema keywords like `properties`, `items`, `type`, numeric/string/object/array constraints, and composition keywords.

**Important symbols / configuration**
- Top-level identity:
  - `"$schema": "http://json-schema.org/draft-06/schema#"`
  - `"$id": "http://json-schema.org/draft-06/schema#"`
- Root type: `"type": ["object", "boolean"]` (supports full schemas and boolean schemas).
- Reusable definitions:
  - `schemaArray`: array of schemas, `minItems: 1`.
  - `nonNegativeInteger`, `nonNegativeIntegerDefault0`.
  - `simpleTypes`: enum of primitive JSON types.
  - `stringArray`: unique string list, default `[]`.
- Keyword validation highlights:
  - URI checks for `$id`, `$schema`, `$ref`.
  - `items` accepts schema or array of schemas (`anyOf`).
  - `dependencies` accepts schema or string-array dependency forms.
  - `type` accepts single simple type or unique non-empty array of simple types.
  - Composition keywords `allOf` / `anyOf` / `oneOf` / `not` recurse to schemas.
- Defaults frequently set to `{}`, `[]`, `false`, or `0` via definition composition.

**Dependencies**
- External conceptual dependency on JSON Schema Draft-06 specification and registered formats (`uri`, `uri-reference`, `regex`).
- Internal dependency is heavily recursive through `"$ref": "#"`, plus local refs to `#/definitions/*`.

**Integration role**
- Vendor meta-schema resource for `santhosh-tekuri/jsonschema/v6`; likely loaded/embedded so the validator can compile/validate Draft-06 schemas correctly.
- Acts as authoritative contract for accepted Draft-06 keyword shapes before instance-validation logic runs.

**Risks**
- Format validation behavior (`uri`, `regex`) depends on library implementation strictness; portability differences may appear.
- Being vendored means spec fixes/patches upstream may not propagate automatically.
- Recursive self-reference can make debugging invalid-schema errors harder without good error paths.

**Study notes**
- This file defines schema-of-schemas, not data schema for application payloads.
- Draft-06-specific details to remember: boolean schemas allowed; `dependencies` is dual-form; `definitions` exists (pre-`$defs` era).
- Good anchor for understanding why validator rejects malformed schema keywords before validating JSON instances.

