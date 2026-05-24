# Research: sources/base-system/networkmanager/src/libnm-core-impl/tests/nm-core-tests-enum-types.h.template

Source group: `group-004028-1e5dfe45c48b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-core-impl/tests/meson.build`
**Purpose**
- Defines `libnm-core-impl` unit-test executables and registers them with Meson’s `test()` runner.
- Auto-generates enum type helpers for test-only enums via `gnome.mkenums_simple`.

**Important symbols/config**
- `enum_sources`: generated from `test-general-enums.h` with `nm_id_prefix` and custom include body.
- `test_units`: `test-crypto`, `test-general`, `test-keyfile`, `test-secrets`, `test-setting`, `test-settings-defaults`.
- Each test binary links internal/core/crypto/base/log/systemd/shared aux libs.

**Dependencies**
- Build-time: Meson + GNOME mkenums integration.
- Link deps: `libnm_core_impl`, `libnm_crypto`, `libnm_base`, `libnm_glib_aux`, etc.

**Integration role**
- Central glue for compiling and running this test suite with shared timeout/runner args.

**Risks**
- Tight coupling to many internal libs can hide missing isolation.
- Enum generation depends on template/header consistency; breakage can fail all test builds.

**Study notes**
- Start here to understand which tests run and which helper code is generated automatically.

---

## `sources/base-system/networkmanager/src/libnm-core-impl/tests/nm-core-tests-enum-types.c.template`
**Purpose**
- Template used by `glib-mkenums` to generate `GType` registration code for test enums/flags.

**Important symbols/config**
- Generated function form: `@enum_name@_get_type()`.
- Uses `g_once_init_enter/leave` for thread-safe lazy type registration.
- Registers values through `g_@type@_register_static`.

**Dependencies**
- GLib/GObject type system (`GType`, `GEnumValue`/`GFlagsValue` arrays).
- Consumes enum metadata from `test-general-enums.h`.

**Integration role**
- Enables test code to use runtime type info/macros for custom enums/flags.

**Risks**
- Template token mismatch (`@Type@`, `@type@`, etc.) would break generation.
- Value list correctness depends on enum annotations (e.g., skip/flags behavior).

**Study notes**
- Useful for understanding how NetworkManager keeps enum-type boilerplate generated, not handwritten.

---

## `sources/base-system/networkmanager/src/libnm-core-impl/tests/nm-core-tests-enum-types.h.template`
**Purpose**
- Header template for generated enum `GType` declarations/macros.

**Important symbols/config**
- Per-enum output: `GType @enum_name@_get_type(void)` and `@ENUMPREFIX@_TYPE_@ENUMSHORT@`.

**Dependencies**
- `glib-object.h`, GLib declaration macros.

**Integration role**
- Public-facing (within tests) declaration side of the generated enum type implementation.

**Risks**
- Macro naming collisions possible if enum prefixes are not unique.

**Study notes**
- Pair with the `.c.template`; together they define test enum reflection API.

---

## `sources/base-system/networkmanager/src/libnm-core-impl/tests/test-crypto.c`
**Purpose**
- Verifies crypto file handling paths in libnm: certificate loading, private key decoding/encryption, PKCS#12/PKCS#8 detection, MD5 helper behavior, and error enum alignment.

**Important symbols/config**
- `TEST_CERT_DIR`: fixture directory for cert/key test assets.
- Core helpers: `test_load_private_key`, `test_load_pkcs12`, `test_load_pkcs8`, `test_encrypt_private_key`, `test_md5`, `test_crypto_error`.
- `md5_tests[]`: regression vectors including salted/unsalted + variable digest length.
- `main()`: registers GLib test cases under `/libnm/crypto/...`.

**Dependencies**
- `libnm-crypto` internals (`nm_crypto_*`, `_nm_crypto_init`).
- NM test helpers (`nmtst_*`), GLib test framework, fixture files.

**Integration role**
- Guards compatibility and parsing behavior across crypto formats and password handling.

**Risks**
- Fixture-driven tests may miss platform/library-specific crypto edge cases.
- MD5 behavior preserves legacy clamping semantics in test logic; easy to misread as current API contract.

**Study notes**
- Good entry point for expected error codes and format classification semantics.

---

## `sources/base-system/networkmanager/src/libnm-core-impl/tests/test-general-enums.h`
**Purpose**
- Declares test-only enums/flags used for enum type generation and related tests.

**Important symbols/config**
- `NMTestGeneralBoolEnum` includes explicit values and one `/*< skip >*/` member.
- `NMTestGeneralMetaFlags` bitmask-like enum without `/*< flags >*/`.
- `NMTestGeneralColorFlags` declared with `/*< flags >*/` and one skipped member.

**Dependencies**
- Consumed by `mkenums` generation path in `meson.build`.

**Integration role**
- Provides controlled enum metadata to validate enum/flags generation behavior.

**Risks**
- Subtle annotation differences (`flags`, `skip`) can change generated type output.

**Study notes**
- Inspect when investigating generated enum nick/value mapping issues.

---

## `sources/base-system/networkmanager/src/libnm-core-impl/tests/test-keyfile.c`
**Purpose**
- Comprehensive tests for keyfile read/write/roundtrip behavior across many settings (802.1x cert encodings, team JSON, user/vpn data, bridge VLAN parsing, invalid-option handler paths).

**Important symbols/config**
- `TEST_CERT_DIR` + TLS fixture constants.
- Roundtrip core: `_nm_keyfile_write`, `_nm_keyfile_read`, `_keyfile_convert`.
- Encoding checks: `test_encode_key` validates `nm_keyfile_key_encode/decode` bijection/surjection cases.
- 802.1x heavy coverage: scheme/path/blob transitions, long-path heuristics, data URI and numeric blob parsing.
- Handler test: `_invalid_option_write_handler` validates warning callback content/severity path.

**Dependencies**
- Internal keyfile APIs (`nm-keyfile-internal.h`, `nm-keyfile-utils.h`), many NM setting classes, JSON validator, GLib keyfile/test utilities.

**Integration role**
- Regression net for serialization compatibility and normalization-sensitive behavior between in-memory `NMConnection` and keyfile storage.

**Risks**
- Very broad scope; failures can be hard to localize quickly.
- Some assertions encode nuanced legacy behavior (relative vs absolute path normalization, 500-char path heuristic) that can surprise refactors.

**Study notes**
- Focus on `_keyfile_convert()` first; it defines most invariants reused across tests.

---

## `sources/base-system/networkmanager/src/libnm-core-impl/tests/test-secrets.c`
**Purpose**
- Tests secret requirement detection (`nm_connection_need_secrets`) and secret update semantics (`nm_connection_update_secrets`) for TLS/phase2 TLS and Wi-Fi security cases.

**Important symbols/config**
- Fixture constants for TLS cert/key files.
- Builders: `make_tls_connection`, `make_tls_phase2_connection`, `wifi_connection_new`, `build_wep_secrets`.
- Key scenarios:
  - Clearing secrets should require expected hint (`private-key-password` / phase2 variant).
  - Updating secrets from setting hash vs full connection hash.
  - Error behavior for bad setting names and invalid API usage shape.

**Dependencies**
- NM connection/setting APIs, GLib `GVariant` dictionaries, test helpers/macros.

**Integration role**
- Protects agent/UI/DBus-facing secret workflows: what is “missing”, where errors surface, and accepted payload formats.

**Risks**
- Test coverage targets representative flows; uncommon plugin-specific secret schemas may still vary.
- Some checks rely on libnm critical expectations for invalid call patterns.

**Study notes**
- Use this file when changing secret transport/merge logic; it encodes caller-visible contracts.

