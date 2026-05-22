# Research: `sources/base-system/bluez/unit/test-gobex-apparam.c`

## Purpose
Unit tests for OBEX application-parameter TLV parsing/serialization (`GObexApparam`), covering scalar widths, strings, raw bytes, multi-field bundles, and malformed TLV rejection.

## Important Symbols and Config
- Tag constants: `TAG_U8`, `TAG_U16`, `TAG_U32`, `TAG_U64`, `TAG_STRING`, `TAG_BYTES`.
- Fixture payloads cover valid and invalid records (`tag_nval_*`, `tag_uint*`, `tag_multi`).
- Helper: `parse_and_decode()` enforces decode + re-encode byte equality.
- APIs under test:
  - Decode/encode: `g_obex_apparam_decode`, `g_obex_apparam_encode`
  - Getters: `g_obex_apparam_get_uint*`, `_get_string`, `_get_bytes`
  - Builders: `g_obex_apparam_set_uint*`, `_set_string`, `_set_bytes`

## Dependencies
- GLib test/assert framework.
- BlueZ OBEX apparam API (`gobex-apparam.h`).
- Local utility assert helper (`assert_memequal`).

## Integration Role
- Validates TLV contract relied on by OBEX headers carrying application parameters.
- Acts as a low-level stability net for profile-specific metadata exchange.

## Risks and Gaps
- Tag coverage is broad for primitive value classes but not exhaustive for duplicate-tag conflict semantics.
- String tests use short null-terminated examples; no stress around large/invalid encodings.
- Multi-tag set path checks length, but not full byte ordering equality against a canonical fixture.

## Study Notes
- The `set_*` tests are good references for expected encoded wire format per primitive width.
- `test_apparam_get_multi` demonstrates mixed-type retrieval from one decoded TLV block.
