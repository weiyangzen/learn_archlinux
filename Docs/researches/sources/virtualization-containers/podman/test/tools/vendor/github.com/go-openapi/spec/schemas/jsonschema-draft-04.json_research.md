# Research: sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/spec/schemas/jsonschema-draft-04.json

Source group: `group-034915-94d820a8a261`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/test/tools/vendor/github.com/go-openapi/spec/schemas/jsonschema-draft-04.json`

**Purpose**
- JSON Schema Draft-04 **meta-schema** (`id`/`$schema` both set to `http://json-schema.org/draft-04/schema#`).
- Defines the allowed structure and constraints for Draft-04 schema documents.

**Important symbols / configuration**
- `definitions` provides reusable building blocks:
  - `schemaArray`: non-empty array of schemas (`items: { "$ref": "#" }`).
  - `positiveInteger`, `positiveIntegerDefault0`.
  - `simpleTypes`: enum of primitive JSON Schema type names.
  - `stringArray`: non-empty, unique string list.
- Root `properties` models Draft-04 keywords:
  - Numeric bounds: `multipleOf`, `maximum`, `minimum`, exclusivity flags.
  - String/array/object constraints: `maxLength`, `items`, `properties`, `dependencies`, etc.
  - Composition keywords: `allOf`, `anyOf`, `oneOf`, `not`.
- Root `dependencies` enforces keyword coupling:
  - `exclusiveMaximum` requires `maximum`.
  - `exclusiveMinimum` requires `minimum`.
- Defaults are frequently `{}` or `false`/`0`, matching Draft-04 behavior expectations.

**Dependencies**
- Internal/self-referential JSON Pointer refs (`"$ref": "#"`, `#/definitions/...`), no external schema refs beyond the declared Draft-04 URI.
- Semantics depend on a validator that implements Draft-04 rules (not later draft behavior).

**Integration role**
- Vendored under `go-openapi/spec` in Podman test tooling tree; likely consumed by schema parsing/validation paths that need canonical Draft-04 meta-schema.
- Serves as a compatibility anchor for components expecting older OpenAPI/JSON Schema behavior.

**Risks**
- **Draft mismatch risk**: applying Draft-06+ assumptions can break validation expectations.
- **Boolean exclusivity semantics** differ from newer drafts (where numeric exclusive limits changed).
- **Vendored staleness**: upstream fixes/security/compat updates may not propagate automatically.

**Study notes**
- Treat this as normative for Draft-04 keyword shape, not business-domain schema content.
- When debugging schema validation, verify which draft the validator is using before interpreting failures.
- The recursive `$ref: "#"` pattern is central: many keywords can nest full schemas arbitrarily.

