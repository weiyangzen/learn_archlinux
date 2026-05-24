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
