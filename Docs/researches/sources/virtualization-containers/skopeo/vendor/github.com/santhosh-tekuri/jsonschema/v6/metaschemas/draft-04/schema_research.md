# Research: sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft-04/schema

Source group: `group-037387-8b56c08dfcc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft-04/schema`

### Purpose
Draft-04 JSON Schema **meta-schema** (the schema that validates other schemas).  
It defines legal structure/constraints for Draft-04 keywords (`type`, `properties`, `items`, `allOf`, etc.) and default behaviors.

### Important symbols and configuration
- Top-level `$schema`: `http://json-schema.org/draft-04/schema#` identifies dialect/version.
- `definitions` reusable building blocks:
  - `schemaArray`: non-empty array of schemas (`items: { "$ref": "#" }`).
  - `positiveInteger`, `positiveIntegerDefault0`.
  - `simpleTypes`: enum of primitive JSON types.
  - `stringArray`: non-empty, unique string array.
- Core keyword typing:
  - Numeric constraints: `multipleOf`, `maximum`, `minimum`, exclusivity booleans.
  - String constraints: `maxLength`, `minLength`, `pattern` (`format: regex`).
  - Array/object constraints: `items`, `additionalItems`, `properties`, `patternProperties`, `dependencies`, etc.
  - Composition: `allOf`, `anyOf`, `oneOf`, `not`.
  - Reference/annotation: `$ref`, `format`, `title`, `description`, `default`.
- Internal consistency checks:
  - `dependencies` enforces `exclusiveMaximum` requires `maximum`, and `exclusiveMinimum` requires `minimum`.
- Root `"default": {}` implies empty schema as default permissive schema.

### Dependencies
- Heavy internal JSON Pointer refs (`$ref: "#"`, `#/definitions/...`) for recursive/self-describing structure.
- Relies on Draft-04-era formats (`uri`, `uriref`, `regex`); behavior depends on validator’s format handling policy.
- Vendored under `jsonschema/v6` in Skopeo’s dependency tree (integration is via library loading this metaschema, not app-specific logic in this file).

### Integration role
- Acts as authoritative validation contract when the library parses/compiles Draft-04 schemas.
- Prevents malformed schema documents from being accepted before runtime instance validation.

### Risks / gotchas
- **Dialect mismatch risk**: Draft-04 semantics differ from newer drafts (notably `id` vs `$id`, exclusivity flags, keyword behavior).
- **Format portability**: `format` checks may be optional/implementation-specific.
- **Empty-object defaults** (`default: {}` on schema-bearing keywords) can mask intent if callers assume stricter defaults.
- Recursive `$ref "#" ` means validator must correctly support cycle-safe schema compilation.

### Study notes
- Treat this file as specification data, not executable logic.
- For debugging schema-compile failures, map failing keyword to this meta-schema’s corresponding `properties` rule.
- Compare against newer metaschemas when analyzing migration issues (Draft-04 -> Draft-07/2019-09+).

