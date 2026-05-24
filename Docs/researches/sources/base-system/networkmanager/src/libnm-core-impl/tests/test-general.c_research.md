# Research: sources/base-system/networkmanager/src/libnm-core-impl/tests/test-general.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/networkmanager/src/libnm-core-impl/tests/test-general.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/networkmanager/src/libnm-core-impl/tests/test-general.c/chunk-a5bf7ec27f6b-00001-of-00002_research.md` |
| 2 | 262144-487630 | `Docs/researches/chunks/sources/base-system/networkmanager/src/libnm-core-impl/tests/test-general.c/chunk-a5bf7ec27f6b-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a5bf7ec27f6b-00001-of-00002`

### `sources/base-system/networkmanager/src/libnm-core-impl/tests/test-general.c` (chunk 1/2)

**Purpose**
- Large libnm-core regression test suite for low-level utility behavior, setting/property validation, D-Bus (de)serialization, connection diff/compare semantics, normalization rules, and change-signal emission.
- Verifies both public API behavior and public/internal enum/value alignment (`NM*` vs `_NM*`) to catch ABI/API drift.

**Important symbols and configuration**
- Compile-time guards:
  - `G_STATIC_ASSERT(sizeof(gboolean) == sizeof(int))`, bool variadic safety.
  - `G_STATIC_ASSERT(NM_UTILS_HWADDR_LEN_MAX == _NM_UTILS_HWADDR_LEN_MAX)`.
- Core helper/test macros:
  - `ASSERT_CHANGED` / `ASSERT_UNCHANGED`
  - `NMTST_EXPECT_LIBNM_CRITICAL(...)` for expected g_return warnings
  - `NMTST_VARIANT_EDITOR(...)` for in-place D-Bus dict mutation tests.
- Serialization mode toggles:
  - `NM_CONNECTION_SERIALIZE_ALL`, `...WITH_SECRETS`, `...WITH_NON_SECRET`
  - `_nm_utils_is_manager_process` toggled to test client vs daemon serialization behavior.
- Randomized stress paths:
  - `nmtst_get_rand_*` used in split/token/list sorting tests.

**Major tested areas in this chunk**
- ASCII/whitespace constants and classifiers (`NM_ASCII_*`, kernel/user-space variants).
- Enum/flags consistency for wireless/wired wake settings, wifi capabilities, VLAN flags, 802.11 mode.
- Hash utilities (`nm_hash_*`, `NM_HASH_COMBINE_BOOLS`, seed macros, siphash vector).
- String splitting and escaping:
  - `nm_strsplit_set_full(...)` with escaping/preserve-empty/strip behavior.
  - `nm_utils_escaped_tokens_options_*` round-trip and fuzz-style parsing.
- Container algorithms:
  - `c_list_sort`, `c_list_insert_sorted`, stability/order assumptions.
- Dedup index model (`NMDedupMulti*`) with custom object/index classes and partitioning/hash semantics.
- VPN setting map/secret operations, iteration-under-mutation safety.
- IPv4 address labels and `address-data` precedence/compat matrix across serialize/deserialize paths.
- Route-attribute validation (`nm_ip_route_attribute_validate`).
- GSM APN/operator/number validation edge cases.
- Setting-to/from-D-Bus transform correctness (MAC bytes, enums, flags, parity transforms).
- Connection replace/new/diff/compare semantics, including secret-ignore flags and inferrable fields.
- HW address parse/match/canonicalization behavior.
- Prefix/netmask conversions and invalid “holey netmask” handling.
- `NM_CONNECTION_CHANGED` signal propagation from many setting mutators.
- Connection normalization rules (type inference, port type, infiniband constraints, gateway/never-default, shared IPv4 addresses, OVS interface normalization — partial, function is cut mid-case in this chunk).

**Dependencies (observed)**
- GLib/GObject/GVariant test stack.
- libnm-core setting classes (`nm-setting-*`), connection APIs, private/internal helpers.
- `libnm-glib-aux` helpers (hash/string/json/ref-string/test utils).
- `libnm-base`/`libnm-std-aux` (`c-list`, ethtool, misc utils).
- Linux headers for address lengths (`if_ether.h`, `if_infiniband.h`).

**Integration role**
- Acts as an integration safety net for libnm core primitives used by both NetworkManager daemon and clients.
- Specifically guards backward compatibility and serialization contracts consumed over D-Bus and keyfile-style config paths.

**Risks and fragility points**
- Heavy use of private/internal APIs (`_nm_*`) couples tests to internals; refactors can break tests without behavior regressions.
- Global toggle `_nm_utils_is_manager_process` risks cross-test leakage if not reset on failure.
- Randomized tests can become flaky if RNG assumptions/seed behavior changes.
- Assertions on exact error-prefix strings are brittle to message wording changes.
- This chunk ends mid-function; remaining OVS normalization cases and test registration are not visible here.

**Study notes**
- Read helper functions first (`new_test_connection`, `_connection_new_from_dbus`, diff helpers) to decode repeated patterns.
- Track behavior by category: serialization, validation, compare/diff, normalize, signal.
- For follow-up, inspect chunk 2 for:
  - completion of `test_connection_normalize_ovs_interface_type_ovs_interface`
  - remaining normalization tests
  - test-case registration (`main`/`g_test_add*`) and fixture wiring.

### Chunk 2: `chunk-a5bf7ec27f6b-00002-of-00002`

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
