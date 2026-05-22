# Research: `sources/base-system/bluez/unit/test-lib.c`

## Purpose
Library-level correctness tests for shared utility/network-endian helpers and SDP record parsing behavior (`sdp_*` accessors) across valid, missing-data, and malformed-DTD cases.

## Important Symbols and Config
- Endianness checks: `test_ntoh64`, `test_hton64` compare BlueZ helpers with platform conversion macros.
- SDP parser coverage:
  - `test_sdp_get_access_protos_*`
  - `test_sdp_get_lang_attr_*`
  - `test_sdp_get_profile_descs_*` (including workaround compatibility behavior)
  - `test_sdp_get_server_ver`
- Each test explicitly validates success/errno contracts (`ENODATA`, `EINVAL`) for malformed record encodings.

## Dependencies
- BlueZ shared util/test framework (`src/shared/util.h`, `src/shared/tester.h`).
- SDP libs (`bluetooth/sdp.h`, `bluetooth/sdp_lib.h`).
- GLib assertions/test loop via tester harness.

## Integration Role
- Protects ABI/behavior expectations for SDP helper APIs used by higher profile code.
- Verifies tolerance for specific legacy encodings (`test_sdp_get_profile_descs_workaround`) while still rejecting invalid forms.

## Risks
- Strong dependence on `errno` mapping; platform/library differences could cause false failures.
- Coverage is functional/structural, not performance or fuzz robustness.
- Workaround behavior codifies legacy compatibility and may conflict with stricter parser hardening goals.

## Study Notes
- Good entry point for understanding expected SDP attribute DTD shape constraints in BlueZ.
- The invalid-DTD tests are especially useful as a compact spec of accepted vs rejected record forms.
