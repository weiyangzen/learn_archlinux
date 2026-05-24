# Research: sources/input/libxkbcommon/src/features/enums.h.jinja

Source group: `group-022742-57788943f0e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/src/features/enums.h`

**Purpose**
- Auto-generated central registry of libxkbcommon enum value sets.
- Defines bitmask aggregates (`*_VALUES`) and concrete value arrays (`*_values[]`) used for feature/enum introspection and validation.

**Important symbols / configuration**
- `UINT32_WIDTH` fallback macro ensures shift-width checks are portable.
- `static_assert(...) < UINT32_WIDTH` guards all enums later used as bit positions (`1u << enum_value`).
- `enum xkb_enumerations_values` builds combined masks for:
  - true flag enums (OR of literal flag constants),
  - index-style enums represented as bit positions (`1u << NAME`).
- `#ifdef ENABLE_PRIVATE_APIS` gates many per-enum arrays; some arrays remain always available (`xkb_log_level_values`, `xkb_error_code_values`, `xkb_feature_values`).
- Negative enum handling is explicit: `(uint32_t)XKB_ERROR_INVALID`.

**Dependencies**
- Pulls public API headers:
  - `xkbcommon.h`
  - `xkbcommon-compose.h`
  - `xkbcommon-errors.h`
  - `xkbcommon-features.h`
- Depends on compile-time feature macro `ENABLE_PRIVATE_APIS` and generated-data consistency from `scripts/export-enums.py`.

**Integration role**
- Acts as a normalized enum metadata layer for internal/private API consumers.
- Supports feature enumeration (`xkb_feature_values`) and error-code enumeration (`xkb_error_code_values`) likely used by compatibility/ABI checks and diagnostics paths.

**Risks**
- If upstream enum definitions change shape (e.g., large values, reordered semantics), generated masks/arrays may become stale unless regeneration is enforced.
- Bit-position encoding assumes values fit `< UINT32_WIDTH`; compile-time asserts catch this, but only for covered enums.
- Mixed signed/unsigned enum constants require careful casting (already handled for known negative value).

**Study notes**
- Treat this as generated artifact; edits belong in generator/template, not here.
- Useful anchors for understanding enum surface area: `xkb_enumerations_values`, `xkb_feature_values`, and private-API-gated arrays.

---

## `sources/input/libxkbcommon/src/features/enums.h.jinja`

**Purpose**
- Jinja template that generates `enums.h` from structured enum metadata (`enum_data`), including masks, static assertions, and value arrays.

**Important symbols / configuration**
- Template helpers drive behavior:
  - `is_flag(enum, entries)` → emit OR-of-flags masks.
  - `has_values_mask(entries)` → emit bit-position masks (`1u << name`) and related assertions.
- Emits pre-mask `static_assert` block only for non-flag enums that need bit-position masks.
- Generates `enum xkb_enumerations_values` entries as `{{ enum|upper }}_VALUES`.
- Per-enum value arrays:
  - always emitted,
  - conditionally wrapped with `#ifdef ENABLE_PRIVATE_APIS` when enum is flag/masked type.
- Negative constants cast rule: `'(uint32_t)' if entry['value'] < 0`.

**Dependencies**
- Requires generator context variables/functions: `script`, `enum_data`, `is_flag`, `has_values_mask`.
- Output assumes same header dependencies and macros as generated file (`UINT32_WIDTH`, `ENABLE_PRIVATE_APIS`).

**Integration role**
- Single source of truth for enum metadata codegen formatting and policy.
- Encodes visibility policy (private API gating) and safety policy (shift-width assertions, negative cast handling).

**Risks**
- Template logic bugs propagate to all generated enum metadata.
- Correctness tightly coupled to generator-provided predicates (`is_flag`, `has_values_mask`); misclassification would produce wrong mask semantics or wrong visibility gating.
- Whitespace/format churn from template edits can obscure semantic diffs in generated output.

**Study notes**
- For behavior changes, inspect both this template and `scripts/export-enums.py` classification/data shaping.
- Validate generated output after edits with focus on:
  - mask construction mode (flag vs bit-position),
  - `ENABLE_PRIVATE_APIS` boundaries,
  - signed enum cast paths.

