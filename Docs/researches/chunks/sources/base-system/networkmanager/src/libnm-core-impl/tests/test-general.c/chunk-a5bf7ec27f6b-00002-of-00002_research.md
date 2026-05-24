### Chunk Notes: `sources/base-system/networkmanager/src/libnm-core-impl/tests/test-general.c` (chunk 2/2)

**Purpose**
- This chunk is the back half of a large `libnm-core` general test suite.
- It stress-tests normalization/validation, serialization compatibility, utility helpers/macros, parsing/formatting, and low-level data conversion logic.
- It also contains `main()` registration wiring for the full test corpus.

**Important symbols and configuration**
- OVS normalization and interface-name tests:
  - `test_connection_normalize_ovs_interface_type_ovs_interface` (cases 4–12 shown) validates required setting combinations and expected `NM_CONNECTION_ERROR_*`.
  - `test_connection_ovs_ifname` checks allowed/disallowed `connection.interface-name` by OVS role/type (`bridge`, `port`, `patch`, `internal`, `system`, `dpdk`).
- Gateway compatibility behavior:
  - `test_setting_ip4_gateway`, `test_setting_ip6_gateway` verify legacy D-Bus address formats where gateway may be embedded in old `addresses` arrays.
  - Uses `_nm_utils_is_manager_process` toggle to simulate daemon-side serialization behavior.
- UUID generation coverage:
  - `test_nm_utils_uuid_generate_from_string`, `test_nm_utils_uuid_generate_from_strings`, `test_nm_uuid_init`.
  - Includes fixed golden vectors for v3/v5 across namespaces (`DNS`, `URL`, `OID`, `X500`, zero namespace) and edge cases with embedded NULs / strv forms.
- Utility/macro behavior tests:
  - Numeric parsing: `_nm_utils_ascii_str_to_int64`.
  - Membership macros: `NM_IN_SET`, `NM_IN_SET_SE`, `NM_IN_STRSET`, `NM_IN_STRSET_SE` (including short-circuit semantics).
  - Pointer/array helpers: `NM_PTRARRAY_LEN`, binary search helpers.
  - String escaping/unescaping: `nm_utils_str_utf8safe_*`, `nm_strquote`.
  - Variant attribute parse/format for route attrs: `nm_utils_parse_variant_attributes`, `nm_utils_format_variant_attributes`.
- DNS URI tests:
  - `test_dns_uri_parse`, `test_dns_uri_parse_plain`, `test_dns_uri_normalize` cover scheme/address/port/interface/servername combinations and invalid syntaxes.
- Connectivity validation:
  - `test_unreachable_gateways` exercises reachability detection across IPv4/IPv6, route gateways, dedup/sorting, `onlink`, and link-local exceptions.

**Dependencies**
- Heavy GLib/GObject/GTest usage (`GVariant`, `GHashTable`, `GMainContext`, `g_test_add_*`, `g_assert*`).
- NetworkManager core APIs and internals (`NMConnection`, `NMSetting*`, `nm_utils_*`, `nm_dns_uri_*`, route/IP helpers).
- Test harness utilities/macros (`nmtst_*`, `NMTST_VARIANT_EDITOR`, randomization helpers, custom assertions).
- Some behavior depends on optional JSON backend via `nmtst_json_vt_reset()`.

**Integration role**
- Acts as a regression net for core library semantics that many NetworkManager layers depend on:
  - Connection model normalization/validation.
  - Stable serialization/deserialization and legacy compatibility.
  - Utility contract correctness (string, parsing, enum, UUID, DNS helpers).
- `main()` centralizes registration, so this file is effectively a broad integration anchor for `libnm-core` unit behavior.

**Risks / gaps visible in this chunk**
- High maintenance burden: many hardcoded golden vectors and exhaustive macro cases are brittle to intentional behavior changes.
- Randomized loops (`test_strsplit_quoted`, binary-search-with-duplicates, encoding fuzz) can complicate reproducibility if failures occur.
- Global state toggling (`_nm_utils_is_manager_process`, JSON vt switching) can create hidden coupling if tests are reordered or parallelized.
- `dns_uri_parse_ok()` accepts `scheme` parameter but does not assert parsed scheme, so scheme-specific regressions may be under-checked.
- Some context/event-loop tests rely on timing (`timeout` sources) and `/dev/null` FD readiness assumptions.

**Study notes**
- Read this chunk by subsystem:
  1. Connection/OVS and gateway normalization tests.
  2. UUID and string/macro utility contracts.
  3. DNS URI and route-attribute parsing.
  4. Main-context integration and registration map in `main()`.
- For behavior changes, update both the helper under test and its golden-value/assertion matrix here; this file is designed to catch subtle contract drift.
