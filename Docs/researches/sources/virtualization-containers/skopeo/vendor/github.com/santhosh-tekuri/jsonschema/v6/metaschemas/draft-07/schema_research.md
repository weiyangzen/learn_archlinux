# Research: sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft-07/schema

Source group: `group-037389-e462f04bbd62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft-07/schema`

### Purpose
Draft-07 JSON Schema **meta-schema** (the schema that validates other schemas). It defines which keywords are legal in a Draft-07 schema and the structural/type constraints for those keywords.

### Important Symbols / Configuration
- Top-level identity:
  - `"$schema": "http://json-schema.org/draft-07/schema#"`
  - `"$id": "http://json-schema.org/draft-07/schema#"`
- Reusable definitions:
  - `schemaArray`: non-empty array of schemas (`items: { "$ref": "#" }`).
  - `nonNegativeInteger`, `nonNegativeIntegerDefault0`.
  - `simpleTypes`: enum of primitive JSON types.
  - `stringArray`: unique string list, default `[]`.
- Root type:
  - `"type": ["object", "boolean"]` supports boolean schemas (`true`/`false`) and object schemas.
- Keyword modeling highlights:
  - Recursive schema-bearing keywords (`items`, `additionalProperties`, `if/then/else`, `allOf/anyOf/oneOf/not`) use `"$ref": "#"`.
  - Validation keywords constrained by numeric/string/array/object forms (e.g., `minItems`, `pattern`, `required`, `dependencies`).
  - Several annotation/default behaviors are encoded (e.g., `readOnly/writeOnly` default `false`, many object map keywords default `{}`, `items` default `true`).

### Dependencies
- Depends on Draft-07 JSON Schema vocabulary and semantics.
- Uses format annotations like `uri`, `uri-reference`, `regex`; actual enforcement depends on validator implementation.
- Self-recursive via JSON Pointer refs (`#`, `#/definitions/...`).

### Integration Role
- Vendor-supplied canonical Draft-07 meta-schema consumed by the `jsonschema/v6` validator stack.
- Used to validate user-provided schemas before data validation, ensuring schema authoring conforms to Draft-07 rules.

### Risks / Caveats
- `format` behavior is implementation-dependent; treating formats as strict validation vs annotation can change outcomes.
- This file reflects Draft-07 only; newer drafts differ (`$defs`, vocabularies, unevaluated* keywords, etc.).
- Vendor copy can drift from upstream updates/security fixes if not periodically synced.
- Defaults in meta-schema describe schema keyword defaults, not automatic mutation of instance data.

### Study Notes
- Good reference for understanding Draft-07 keyword shapes and recursion patterns.
- Pay attention to polymorphic keywords (`type`, `items`, `dependencies`) since they frequently cause interoperability bugs.
- Boolean-schema support at root (`true`/`false`) is easy to forget but fundamental to Draft-07 behavior.

