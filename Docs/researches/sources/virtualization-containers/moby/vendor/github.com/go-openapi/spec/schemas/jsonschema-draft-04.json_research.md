# Research: sources/virtualization-containers/moby/vendor/github.com/go-openapi/spec/schemas/jsonschema-draft-04.json

Source group: `group-033340-1086a51a5a04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/virtualization-containers/moby/vendor/github.com/go-openapi/spec/schemas/jsonschema-draft-04.json](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/go-openapi/spec/schemas/jsonschema-draft-04.json)

**Purpose**
- JSON Schema Draft-04 *meta-schema* used to validate other JSON Schemas.
- Vendored under `go-openapi/spec`, so it supports schema parsing/validation behavior in this dependency stack.

**Important symbols/configuration**
- Root identity: `"id"` and `"$schema"` both point to Draft-04 URI.
- Core reusable definitions:
- `schemaArray`, `positiveInteger`, `positiveIntegerDefault0`, `simpleTypes`, `stringArray`.
- Draft-04 keyword constraints encoded in `properties`:
- Numeric: `multipleOf`, `maximum`/`exclusiveMaximum`, `minimum`/`exclusiveMinimum`.
- String: `maxLength`, `minLength`, `pattern` (`format: regex`).
- Array/Object: `items`, `additionalItems`, `properties`, `patternProperties`, `additionalProperties`, `dependencies`, etc.
- Composition: `allOf`, `anyOf`, `oneOf`, `not`.
- Root `dependencies` enforce:
- `exclusiveMaximum` requires `maximum`.
- `exclusiveMinimum` requires `minimum`.

**Dependencies**
- Self-referential `$ref: "#"` and `#/definitions/...` for recursive schema structure.
- No runtime code here; interpreted by whichever JSON Schema validator/loader `go-openapi/spec` uses.

**Integration role**
- Acts as the canonical ruleset for Draft-04 schema validation in the vendored toolchain.
- Important for OpenAPI v2-era compatibility, since that ecosystem commonly aligns with older JSON Schema semantics.

**Risks**
- Draft-04 is legacy relative to newer drafts; behavior differs from modern JSON Schema (`id` vs `$id`, keyword semantics evolution).
- Consumers may incorrectly assume newer-draft features are valid here.
- `format` values (like `regex`) are often validator-dependent in strictness.

**Study notes**
- Treat this file as a standards artifact, not app-specific logic.
- When debugging schema validation mismatches, first confirm validator draft mode is explicitly Draft-04.
- Pay attention to recursive constructs (`$ref: "#"`) and dependency rules; they frequently explain “unexpected valid/invalid” outcomes.

