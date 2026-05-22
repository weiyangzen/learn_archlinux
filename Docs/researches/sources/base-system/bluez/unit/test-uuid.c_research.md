# Research: sources/base-system/bluez/unit/test-uuid.c

## Purpose
`test-uuid.c` validates UUID parsing, formatting, comparison, compression behavior, and malformed input rejection for BlueZ UUID helpers.

## Important Symbols and Config
- `struct uuid_test_data`: unified test vector for string/binary/typed UUID expectations.
- Core test functions:
- `test_uuid`: parse (`bt_string_to_uuid`) and validate type/value/binary.
- `test_str`: verify textual formatting (`bt_uuid_to_string`, `bt_uuid_strcmp`) and constructor consistency (`bt_uuid16_create`, `bt_uuid32_create`).
- `test_cmp`: compare short/base-derived and full 128-bit forms (`bt_uuid_cmp`).
- Fixtures include base UUID, 16-bit/32-bit inputs with and without `0x`, and a 128-bit vendor-like UUID.
- `malformed[]` table covers multiple length/character/format failures.
- `compress[]` checks 128-bit-to-short canonical recognition paths.

## Dependencies
- BlueZ Bluetooth UUID API (`bluetooth/uuid.h`), GLib assertions/string helpers, tester framework.

## Integration Role
- Regression suite for UUID normalization rules used throughout GATT/service/profile code.
- Ensures interoperability across mixed textual forms and compressed Bluetooth base UUID mappings.

## Risks
- String-case expectations vary between fixtures; if formatter canonicalization rules change, many cases fail at once.
- Coverage is broad for parse/format correctness but limited on boundary/perf behavior (e.g., huge invalid strings).
- Contains a minor test-path typo (`/uuid/thritytwo2/str`) that may affect naming consistency in reports.

## Study Notes
- Good map of BlueZ UUID semantics: 16/32-bit logical forms compared against full 128-bit base-expanded form.
- Explicit big-endian expectation for UUID128 binary representation is documented in test comments.
