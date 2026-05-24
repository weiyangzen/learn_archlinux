# Research: sources/base-system/networkmanager/src/libnm-client-impl/tests/test-copy-cert-as-user.c

Source group: `group-004005-d9766820b16b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-client-impl/tests/meson.build`

- **Purpose**
  - Defines the `libnm-client-impl` test executables and test registration for Meson.
  - Separates automated tests from one manual utility (`test-copy-cert-as-user`).

- **Important symbols/config**
  - `test_units`: canonical list of test binaries.
  - `executable(...)`: each test links against a broad internal libnm stack.
  - Conditional source add-on for `test-libnm`:
    - `src_contrib_nm_compat_source` is only added for that target.
  - Auto-test registration excludes `test-copy-cert-as-user`.
  - Introspection gate:
    - `if enable_introspection` runs `test-gir.py` against `NM-1.0.gir` and `libnm.ver`.

- **Dependencies**
  - Public deps: `libnm_core_public_dep`, `libnm_client_public_dep`, `glib_dep`, `libudev_dep`.
  - Internal linkage includes `libnm_client_impl`, core/aux libs, DBus helper lib, logging/null logger, utility libs.

- **Integration role**
  - Acts as the wiring layer between test sources and the build/test pipeline.
  - The GIR/version consistency check ties API docs/introspection to symbol export policy.

- **Risks**
  - Link list is long and tightly coupled; internal library reshuffles can silently break tests.
  - Manual test exclusion means certificate-copy behavior won’t regress-detect in CI unless run explicitly.
  - `enable_introspection`-off builds skip GIR consistency coverage.

- **Study notes**
  - If adding a new test source, update `test_units` and decide manual vs automatic execution.
  - If changing API export/versioning, expect `test-gir.py` to fail first.

---

## `sources/base-system/networkmanager/src/libnm-client-impl/tests/test-copy-cert-as-user.c`

- **Purpose**
  - Minimal manual harness for `nm_utils_copy_cert_as_user()`.

- **Important symbols/config**
  - CLI contract: `Usage: <prog> <FILE> <USER>`.
  - Calls:
    - `nm_utils_copy_cert_as_user(argv[1], argv[2], &error)`.
  - Prints resulting copied path on success; prints `error->message` on failure.

- **Dependencies**
  - `nm-default-libnm.h`, `nm-utils.h`, GLib error/string cleanup macros (`gs_free_error`, `gs_free`).

- **Integration role**
  - Human-invoked troubleshooting tool; intentionally not run in automated test suite.

- **Risks**
  - No automated coverage; behavior drift may go unnoticed in CI.
  - Very thin validation (just argument count); no extra safety checks beyond lib call.

- **Study notes**
  - Useful for reproducing permission/user-context certificate copy issues outside full daemon flows.

---

## `sources/base-system/networkmanager/src/libnm-client-impl/tests/test-gir.py`

- **Purpose**
  - Validates consistency between introspection metadata (`NM-1.0.gir`) and exported symbol version script (`libnm.ver`).

- **Important symbols/config**
  - Namespace constants: `C_NS`, `CORE_NS`, `GLIB_NS`.
  - `syms_from_gir(girfile)`:
    - Collects constructors/functions/methods by C identifier.
    - Collects type `get_type` functions for bitfield/class/enum/interface/record.
    - Uses constructor `version` fallback when type lacks `Since` metadata.
  - `syms_from_ver(verfile)`:
    - Parses `libnm_X_Y_Z` version blocks and symbol lines.
    - Applies special version snapping logic when `micro > 0`.
    - Hardcoded exceptions:
      - `nm_ethtool_optname_is_feature = 1.20`
      - `nm_setting_bond_port_get_prio = 1.44`
  - Emits `FAIL` lines for:
    - GIR symbol not exported.
    - Version mismatch.
    - Exported symbol missing from GIR.

- **Dependencies**
  - Python stdlib only: `argparse`, `xml.etree.ElementTree`, `re`, `sys`.
  - Python 2 compatibility helpers (`from __future__ import print_function`, custom `str_removesuffix`).

- **Integration role**
  - CI-style contract test for ABI/API documentation correctness during introspection-enabled builds.

- **Risks**
  - Parsing/version heuristics are approximate (explicitly documented as imperfect).
  - Hardcoded exceptions can become stale.
  - Python2-compat baggage adds legacy complexity.

- **Study notes**
  - Failures can indicate either real export bugs or GIR/doc annotation gaps; triage both sides.
  - When adding new public symbols, update both `.ver` and GIR annotations coherently.

---

## `sources/base-system/networkmanager/src/libnm-client-impl/tests/test-libnm.c`

- **Purpose**
  - Large integration-style unit test binary covering core libnm utility behavior, parser robustness, type registration, D-Bus metadata consistency, and permission mapping invariants.

- **Important symbols/config**
  - Generic string normalization test harness:
    - `TestFixupData`, `_test_fixup_string()`, `T_DATA`.
    - Drives `nm_utils_fixup_vendor_string` and `nm_utils_fixup_product_string` with very large fixture tables.
  - VPN detail parser tests:
    - `_memfd_create()`, `_do_read_vpn_details_impl1()`, helper macros.
    - Tests `nm_vpn_service_plugin_read_vpn_details()` across good/no-DONE/broken streams, continuations, malformed entries, binary-ish content.
  - Type registration sanity:
    - `test_types()` iterates extensive `*_get_type()` list and validates expected GType class/category assumptions.
  - D-Bus metadata integrity:
    - `test_nml_dbus_meta()` checks `_nml_dbus_meta_ifaces` ordering, uniqueness, property mappings, expected D-Bus signatures, object property linkage, defaults, exceptions.
    - `test_dbus_meta_types()` cross-checks interface→GType/priority mapping against expected table.
  - Permission mapping checks:
    - `test_nm_auth_permissions()` validates bijection/sorting/string conversion for `NMClientPermission`.
  - Test registration:
    - `g_test_add_func(...)` entries under `/libnm/general/...`.

- **Dependencies**
  - Heavy internal NetworkManager/libnm surface:
    - public headers (`NetworkManager.h`) plus many `libnm-client-impl` internals.
  - GLib/GObject test framework and hash/table/class APIs.
  - Linux syscall path (`memfd_create`) when available.

- **Integration role**
  - Acts as a regression net for multiple low-level contracts that other tests may not cover together:
    - user-visible device-name normalization,
    - VPN plugin key/value protocol parsing,
    - introspection/type system hygiene,
    - D-Bus schema-to-object mapping,
    - auth permission canonicalization.

- **Risks**
  - Very large embedded fixture data is high-maintenance and easy to accidentally desync from normalization rules.
  - Some test paths intentionally randomize class initialization (`nmtst_get_rand_uint`), which can expose order-dependent bugs but may complicate deterministic debugging.
  - Relies on internal symbols/structures (`_nml_dbus_meta_ifaces`, class internals), so refactors can cause broad breakage.
  - `memfd_create` absence causes skip behavior for VPN parser coverage on unsupported environments.

- **Study notes**
  - Treat this file as a contract suite: most failures indicate semantic drift, not just unit-level breakage.
  - For D-Bus/property failures, check naming transforms (`wincaps_to_dash`) and special-case property aliases first.
  - For parser failures, inspect expected residual-bytes assertions (`GOOD/NO_DONE/BROKEN`) in addition to hash contents.

