# Research: sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2020-12/meta/format-annotation

Source group: `group-037393-9a44e140e4aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2020-12/meta/applicator`
- **Purpose:** Meta-schema for Draft 2020-12 applicator keywords (`properties`, `items`, composition keywords, conditionals).
- **Important symbols/configuration:** `$id` = applicator vocab URI; `$vocabulary` enables applicator vocab; `$dynamicAnchor: "meta"`; `type` allows schema objects or booleans; `$defs.schemaArray` enforces non-empty schema arrays for `allOf`/`anyOf`/`oneOf`/`prefixItems`.
- **Dependencies:** Uses root 2020-12 schema and internal dynamic recursion via `$dynamicRef: "#meta"`; relies on regex format for `patternProperties.propertyNames`.
- **Integration role:** Governs valid shape of applicator-related keywords when authoring schemas; likely consumed during schema compilation/validation in the vendored `jsonschema` engine.
- **Risks:** Heavy use of dynamic references means resolver correctness is critical; permissive `default: {}` on object-valued keywords can hide missing explicit constraints; `schemaArray` `minItems: 1` may reject empty combinators some users might expect to allow.
- **Study notes:** Focus on how `$dynamicRef` propagates recursion and why applicators point to subschemas rather than primitive types.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2020-12/meta/content`
- **Purpose:** Meta-schema for content vocabulary keywords (`contentEncoding`, `contentMediaType`, `contentSchema`).
- **Important symbols/configuration:** Declares content vocab URI as required; `contentEncoding`/`contentMediaType` must be strings; `contentSchema` is a subschema via `$dynamicRef`.
- **Dependencies:** Root 2020-12 schema and dynamic anchor mechanism.
- **Integration role:** Validates schema authoring for content annotation/assertion metadata; parser can trust keyword types.
- **Risks:** No enum/format restrictions on media type/encoding strings here; semantic correctness depends on runtime behavior outside this file.
- **Study notes:** Distinguish syntactic validity (this meta-schema) from actual media/encoding processing behavior.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2020-12/meta/core`
- **Purpose:** Meta-schema for core JSON Schema vocabulary keywords and identifier mechanics.
- **Important symbols/configuration:** Validates `$id`, `$schema`, `$ref`, `$anchor`, `$dynamicRef`, `$dynamicAnchor`, `$vocabulary`, `$comment`, `$defs`; defines reusable `$defs` for `anchorString`, `uriString`, `uriReferenceString`; `$id` pattern forbids non-empty fragments.
- **Dependencies:** Root 2020-12 schema; `format` checks for `uri` and `uri-reference`; recursive subschemas through `$defs.additionalProperties -> $dynamicRef`.
- **Integration role:** Foundational correctness gate for schema identity, referencing, vocabulary declaration, and internal definitions.
- **Risks:** URI/anchor validation strictness can break loosely-authored schemas; correctness depends on full support for dynamic scope resolution.
- **Study notes:** This file is central for understanding reference resolution and vocabulary negotiation in Draft 2020-12.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2020-12/meta/format-annotation`
- **Purpose:** Meta-schema for `format` when treated as annotation.
- **Important symbols/configuration:** Format vocab URI for annotation mode; `format` must be string.
- **Dependencies:** Root 2020-12 schema only; no local `$defs`.
- **Integration role:** Lets schema docs include `format` without requiring assertion semantics.
- **Risks:** No whitelist of allowed format names; interoperability depends on implementation-defined format registry.
- **Study notes:** Compare with `format-assertion` to see same syntax, different intended runtime semantics.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2020-12/meta/format-assertion`
- **Purpose:** Meta-schema for `format` when treated as assertion.
- **Important symbols/configuration:** Assertion vocab URI; `format` typed as string.
- **Dependencies:** Root 2020-12 schema.
- **Integration role:** Signals stricter runtime mode where `format` may invalidate instances.
- **Risks:** Same syntactic permissiveness as annotation version; enforcement quality depends on validator’s format implementations.
- **Study notes:** Key distinction from annotation file is vocabulary URI and processing contract, not schema shape.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2020-12/meta/meta-data`
- **Purpose:** Meta-schema for descriptive/annotation keywords (`title`, `description`, `default`, `deprecated`, `readOnly`, `writeOnly`, `examples`).
- **Important symbols/configuration:** String typing for text fields; booleans with defaults for deprecation/read-write flags; `examples` is unconstrained item array; `default` keyword accepts any JSON value (`true` schema).
- **Dependencies:** Root 2020-12 schema.
- **Integration role:** Ensures metadata keywords are well-formed without affecting instance validation outcome.
- **Risks:** Very permissive `default` and `examples` can carry low-quality or non-representative values undetected.
- **Study notes:** Treat as annotation contract; consumers may impose extra policy beyond this meta-schema.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2020-12/meta/unevaluated`
- **Purpose:** Meta-schema for unevaluated applicator keywords.
- **Important symbols/configuration:** Supports `unevaluatedItems` and `unevaluatedProperties`, both subschemas via `$dynamicRef`.
- **Dependencies:** Root 2020-12 schema, dynamic anchor recursion.
- **Integration role:** Enables post-evaluation constraints for items/properties not covered by prior applicators.
- **Risks:** Correct behavior is tightly coupled to annotation/evaluation bookkeeping in validator internals; meta-schema alone cannot guarantee semantic correctness.
- **Study notes:** Pair with applicator semantics to understand how “evaluated” sets are tracked.

### FILE: `sources/virtualization-containers/skopeo/vendor/github.com/santhosh-tekuri/jsonschema/v6/metaschemas/draft/2020-12/meta/validation`
- **Purpose:** Meta-schema for core validation keywords (numeric, string, array, object, enum/const/type, dependency constraints).
- **Important symbols/configuration:** 
  - `type` supports single simple type or unique non-empty array of simple types.
  - Numeric bounds for `multipleOf` (`exclusiveMinimum: 0`) and min/max keywords.
  - Reusable defs: `nonNegativeInteger`, `nonNegativeIntegerDefault0`, `simpleTypes`, `stringArray`.
  - `pattern` requires regex format; `required`/`dependentRequired` use unique string arrays.
- **Dependencies:** Root 2020-12 schema and internal `$defs` refs.
- **Integration role:** Main syntactic/structural contract for validation vocabulary; prevents malformed validation constraints at schema-load time.
- **Risks:** Allows semantically conflicting combinations (e.g., unrelated keyword mixes) because it checks keyword shape, not cross-keyword intent; regex validity delegated to format support.
- **Study notes:** This file is the primary reference for keyword value domains; use it to derive expected parser/type checks in implementation.

