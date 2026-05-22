# Research: `sources/base-system/bluez/unit/test-gobex-header.c`

## Purpose
Comprehensive unit suite for OBEX header handling (`GObexHeader`), validating round-trip encode/decode behavior for integer, bytes, Unicode, and application-parameter headers, including malformed-length rejection.

## Important Symbols and Config
- Canonical header fixtures: `hdr_connid`, `hdr_name_*`, `hdr_body`, `hdr_actionid`, `hdr_apparam`.
- Invalid fixtures: `hdr_uint32_nval`, `hdr_unicode_nval_*`, `hdr_bytes_nval_*`.
- Helper: `parse_and_encode()` validates decode then exact re-encode.
- APIs exercised:
  - Header constructors: `g_obex_header_new_unicode/bytes/apparam/uint8/uint32`
  - Decode/encode: `g_obex_header_decode`, `g_obex_header_encode`
  - Accessors: `g_obex_header_get_unicode/bytes/uint8/uint32/get_apparam`
- Test matrix includes both `G_OBEX_DATA_COPY` and `G_OBEX_DATA_REF` paths.

## Dependencies
- GLib testing primitives.
- BlueZ OBEX headers (`gobex.h`, `gobex-header.h`) and apparam API.
- Local `util.h` for byte equality assertions.

## Integration Role
- Serves as correctness gate for OBEX message parsing/serialization where header typing and length accounting are critical.
- Supports confidence for Unicode name conversion and apparam transport used by higher OBEX profile layers.

## Risks and Gaps
- Unicode coverage is practical but narrow (ASCII + umlaut sample); no broader UTF conversion stress.
- Malformed tests target length inconsistencies, but not all possible type/code mismatches.
- Multi-header decode checks sequential parsing correctness but not hostile fuzz-like streams.

## Study Notes
- `test_decode_header_multi` is the clearest example of incremental parsing with `parsed` byte offsets.
- `decode_header_nval` centralizes expected parse-failure behavior for malformed header frames.
