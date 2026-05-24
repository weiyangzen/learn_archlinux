# Research: sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2019-09/meta/applicator

Source group: `group-037391-70a5d01bfa7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2019-09/meta/applicator`
- **Purpose**: Meta-schema for Draft 2019-09 *applicator* keywords (keywords that apply subschemas to instances).
- **Important symbols/config**:
  - Declares vocabulary: `.../vocab/applicator` required (`true`).
  - Recursive behavior enabled via `"$recursiveAnchor": true` and pervasive `"$recursiveRef": "#"`.
  - Covers applicator keywords: `items`, `additionalItems`, `contains`, `properties`, `patternProperties`, `dependentSchemas`, `if/then/else`, `allOf/anyOf/oneOf/not`, etc.
  - Local `$defs.schemaArray` enforces non-empty arrays of subschemas (`minItems: 1`).
- **Dependencies**:
  - Depends on core Draft 2019-09 recursion semantics (`$recursiveRef`, `$recursiveAnchor`).
  - Uses base meta-schema at `"$schema": "https://json-schema.org/draft/2019-09/schema"`.
- **Integration role**: Used by the library to validate schemas that claim/apply the applicator vocabulary, ensuring applicator keyword values are schema-typed correctly.
- **Risks**:
  - Heavy recursion means resolver/anchor handling bugs can misvalidate nested schemas.
  - `items` dual form (`schema` or `schemaArray`) is a common compatibility edge case across drafts.
- **Study notes**: Compare with Draft-07 behavior (`dependencies`, tuple validation differences) to understand migration impact.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2019-09/meta/content`
- **Purpose**: Meta-schema for *content* annotation keywords.
- **Important symbols/config**:
  - Vocabulary flag: `.../vocab/content`.
  - Keywords constrained as:
    - `contentMediaType`: string
    - `contentEncoding`: string
    - `contentSchema`: subschema (`$recursiveRef`)
- **Dependencies**:
  - Base 2019-09 schema + recursive core support.
- **Integration role**: Validates syntax of content-related keywords in user schemas; does not itself imply runtime decoding/validation behavior.
- **Risks**:
  - `content*` keywords are often treated as annotations; tooling may differ on enforcement.
  - `contentSchema` recursion correctness depends on resolver implementation.
- **Study notes**: Check whether the host library treats content keywords as assertions or annotations in runtime validation options.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2019-09/meta/core`
- **Purpose**: Meta-schema for Draft 2019-09 *core* keywords (identity, references, vocabulary declarations, defs).
- **Important symbols/config**:
  - Vocabulary flag: `.../vocab/core`.
  - `$id`: `uri-reference` with extra pattern `^[^#]*#?$` (disallows non-empty fragments).
  - `$anchor` naming regex: `^[A-Za-z][-A-Za-z0-9.:_]*$`.
  - `$ref`, `$recursiveRef`: `uri-reference`.
  - `$vocabulary`: object of URI keys -> boolean requirement flags.
  - `$defs`: object whose values are recursive subschemas.
- **Dependencies**:
  - Relies on `format` support for `uri` / `uri-reference`.
  - Central dependency for all other vocab meta-schemas due to reference semantics.
- **Integration role**: Foundation for schema loading, base URI resolution, recursive ref behavior, and vocab negotiation in the validator.
- **Risks**:
  - Incorrect URI/anchor handling breaks cross-document refs.
  - `$vocabulary` support mismatches can cause silent feature gaps.
- **Study notes**: Core file is the best entry point for understanding resolver behavior and draft-2019-09 recursion model.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2019-09/meta/format`
- **Purpose**: Meta-schema for `format` keyword shape.
- **Important symbols/config**:
  - Vocabulary flag: `.../vocab/format`.
  - `format` must be a string.
- **Dependencies**:
  - Depends on base 2019-09 schema; semantic meaning of each format is external.
- **Integration role**: Ensures schema authors provide syntactically valid `format` values; runtime strictness is implementation-config dependent.
- **Risks**:
  - Validation behavior may vary (annotation-only vs assertion), causing portability issues.
- **Study notes**: Cross-check library options controlling format assertion to interpret practical effect.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2019-09/meta/meta-data`
- **Purpose**: Meta-schema for annotation/meta-data keywords.
- **Important symbols/config**:
  - Vocabulary flag: `.../vocab/meta-data`.
  - `title`, `description`: string.
  - `default`: unconstrained (`true` schema, any JSON value).
  - `deprecated`, `readOnly`, `writeOnly`: boolean with default `false`.
  - `examples`: array of unconstrained items.
- **Dependencies**:
  - Base 2019-09 schema only; mostly annotation semantics.
- **Integration role**: Guards schema authoring correctness for documentation/annotation fields.
- **Risks**:
  - Consumers may interpret `readOnly/writeOnly/deprecated` differently; not intrinsic validation constraints.
  - Unconstrained `default`/`examples` allow inconsistent samples vs actual schema.
- **Study notes**: Treat these as metadata contracts for tooling/UI, not hard instance validation rules.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2019-09/meta/validation`
- **Purpose**: Meta-schema for core numeric/string/array/object/value/type validation keywords.
- **Important symbols/config**:
  - Vocabulary flag: `.../vocab/validation`.
  - Numeric constraints: `multipleOf` (`exclusiveMinimum: 0`), min/max variants.
  - Length/count constraints via `$defs.nonNegativeInteger` and defaulted variants.
  - `pattern` requires string with `format: regex`.
  - `required` / `dependentRequired` rely on `$defs.stringArray` (unique strings, default `[]`).
  - `type` accepts single simple type or unique non-empty array of simple types.
  - `const` unconstrained (`true` schema), `enum` array with unconstrained items.
- **Dependencies**:
  - Local `$defs`: `nonNegativeInteger`, `nonNegativeIntegerDefault0`, `simpleTypes`, `stringArray`.
  - Uses regex/format processing support.
- **Integration role**: Primary schema-of-schemas guard for validation keyword structure; directly impacts whether user schemas compile.
- **Risks**:
  - Draft differences around `exclusiveMinimum/Maximum` and contains-related keywords can cause migration mistakes.
  - `enum` uniqueness is not enforced here (meta-schema-level), so duplicate enum values may be handled later or inconsistently.
- **Study notes**: This file is key for understanding compile-time schema errors versus runtime instance validation behavior.

