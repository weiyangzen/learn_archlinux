# Research: sources/base-system/bluez/unit/test-eir.c

## Purpose
Parser validation for EIR/AD payload decoding. Uses many real-world advertisement records to verify flags, local name extraction (including malformed/legacy encodings), tx power, UUID lists, manufacturer data, and service data.

## Important Symbols / Config
- `struct test_data`: fixture input + expected parse results.
- Large fixture set: Apple devices, Gigaset phones, Nokia BH-907, Nike FuelBand, Wahoo/Cookoo/Citizen beacons, URI beacon, encoding edge cases.
- Core functions:
  - `test_basic`: empty-EIR behavior.
  - `test_parsing`: `eir_parse` + expected-field assertions.
  - `test_ad`: cross-validates parsed EIR data against `bt_ad_new_with_data` query APIs.
- Debug prints enumerate flags/name/txpower/UUID and dump MSD/SD payloads.

## Dependencies
- Bluetooth headers (`hci.h`, `sdp.h`), `src/eir.h`, `src/shared/ad.h`.
- BlueZ tester/util and queue traversal helpers.

## Integration Role
- Regression suite for discovery-layer metadata parsing, bridging legacy EIR and LE AD interpretations.
- Ensures consistency between low-level parser (`eir_parse`) and higher-level AD abstraction (`bt_ad_*`).

## Risks / Observations
- Fixture-heavy tests are robust for known devices but can lag newer AD patterns.
- Name encoding expectations include intentionally malformed data; behavior may vary if sanitization policy changes.
- Some tests use long padded EIR buffers; parser must remain length-safe.

## Study Notes
- Compare `eir.services` and `bt_ad_has_service_uuid` checks to understand normalization path.
- Edge fixtures (`invalid_utf8_name`, `utf16_name`, `iso_2022_jp_name`) are key when changing string handling.
