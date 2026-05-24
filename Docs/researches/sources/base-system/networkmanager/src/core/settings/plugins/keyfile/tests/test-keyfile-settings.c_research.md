# Research: sources/base-system/networkmanager/src/core/settings/plugins/keyfile/tests/test-keyfile-settings.c

Source group: `group-003988-017a632ce07d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/tests/meson.build`

- **Purpose:** Builds and registers the `test-keyfile-settings` unit test binary for the keyfile settings plugin.
- **Important symbols/configuration:**
  - `executable('test-keyfile-settings', 'test-keyfile-settings.c', ...)`
  - Links test dependency bundle via `libNetworkManagerTest_dep`
  - Applies `test_c_flags`
  - Registers test through wrapper `test_script` with `test_args + [exe.full_path()]`
  - Uses `default_test_timeout`
- **Dependencies:** Meson test harness, project-level test script/args, NetworkManager test support library target.
- **Integration role:** Connects the large C test suite into CI/build test execution; no runtime logic itself.
- **Risks:** If `test_script`, `test_args`, or timeout defaults drift, this test may fail or hang despite valid C code.
- **Study notes:** Minimal file; most behavior is inherited from shared Meson variables defined elsewhere.

## FILE: `sources/base-system/networkmanager/src/core/settings/plugins/keyfile/tests/test-keyfile-settings.c`

- **Purpose:** Comprehensive read/write round-trip validation for NetworkManager keyfile plugin behavior across many connection types and edge cases.
- **Important symbols/configuration:**
  - Paths: `TEST_KEYFILES_DIR` (fixtures), `TEST_SCRATCH_DIR` (generated artifacts).
  - Core loader macro: `keyfile_read_connection_from_file(...)` using `nms_keyfile_reader_from_file`.
  - Round-trip helpers: `write_test_connection_reread`, `write_test_connection`, `write_test_connection_and_reread`, `assert_reread*`.
  - Fixture regeneration switch: `NM_TEST_REGENERATE=1` updates expected reference files.
  - Main setup: `_nm_utils_set_testing(NM_UTILS_TEST_NO_KEYFILE_OWNER_CHECK)`, creates scratch dir, registers all `g_test_add_func(...)`.
- **Dependencies:**
  - GLib/GObject test stack (`g_test`, `GKeyFile`, `GError`, `GBytes`).
  - NetworkManager core/settings APIs (`NMConnection`, `NMSetting*`, IP route/address APIs, TC APIs).
  - Keyfile plugin internals (`nms-keyfile-reader.h`, `nms-keyfile-writer.h`, `nms-keyfile-utils.h`).
  - Test utilities (`nm-test-utils-core.h`, `nmtst_*` assertions/helpers).
  - Linux networking headers for constants (`pkt_sched`, `if_ether`, `if_infiniband`).
- **Integration role:**
  - Validates parser/writer compatibility with shipped fixture keyfiles.
  - Enforces backward compatibility (old MAC/key formats, legacy group names, missing fields, UUID derivation).
  - Verifies normalization and serialization semantics for wired/wifi/gsm/bluetooth/infiniband/bridge/vlan/802.1x/tc/nmmeta.
  - Acts as regression net for logging behavior (expected warnings/info) and file naming/ignore rules.
- **Risks:**
  - High coupling to exact serialized text and warning strings; small formatting/logging changes can break tests.
  - Filesystem-sensitive behavior (symlinks, relative vs absolute cert paths, scratch dir permissions, cleanup via `unlink`).
  - Environment-dependent branch (`NM_TEST_REGENERATE`) can mask regressions if misused.
  - Broad scope in one file raises maintenance cost and slows pinpointing failures.
- **Study notes:**
  - Read helpers first (`check_ip_*`, `assert_reread*`, writer helpers) to understand test pattern.
  - Then review by domain blocks: IP parsing, SSID encodings, cellular/BT, 802.1x cert schemes, bridge/VLAN, TC config, nmmeta, filename escaping.
  - `main()` test registration order mirrors suite taxonomy and is a useful map for targeted debugging.

