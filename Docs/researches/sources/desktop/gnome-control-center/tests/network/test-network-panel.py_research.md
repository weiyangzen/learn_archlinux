# Research: sources/desktop/gnome-control-center/tests/network/test-network-panel.py

Source group: `group-010194-26dc69528d33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-control-center/tests/network/cc-test-window.c`
- **Purpose:** Minimal `GtkWindow` test shell implementing `CcShell` so network panel tests can mount a real panel widget without full control-center shell.
- **Key symbols/config:** `CcTestWindow` (final type), `active-panel` property override, `set_active_panel()` enforces one-time non-NULL assignment, `cc_test_window_new()` sets title/size/resizable.
- **Dependencies:** GTK4, GObject, `CcShell`/`CcPanel` interfaces from control-center shell layer.
- **Integration role:** Acts as host container in `test-network-panel.c` fixture setup (`cc_shell_set_active_panel` + `gtk_window_present`).
- **Risks:** `cc_test_window_set_active_panel_from_id()` is intentionally unimplemented and aborts (`g_assert_not_reached`) if any code path tries panel switching by ID; one-time panel assertion can fail if reused unexpectedly.
- **Study notes:** This is intentionally strict test scaffolding; failures here usually indicate changed shell contract assumptions in panel code.

### FILE: `sources/desktop/gnome-control-center/tests/network/cc-test-window.h`
- **Purpose:** Public declaration for the lightweight test shell window type.
- **Key symbols/config:** `CC_TYPE_TEST_WINDOW`, `G_DECLARE_FINAL_TYPE(...)`, `cc_test_window_new()`.
- **Dependencies:** `shell/cc-shell.h`, GLib object system, GTK `GtkWindow` inheritance.
- **Integration role:** Imported by network panel tests to instantiate a shell-compatible toplevel.
- **Risks:** Very low; header is thin and only exposes constructor/type.
- **Study notes:** Confirms this test shell is not reusable app code, just fixture plumbing.

### FILE: `sources/desktop/gnome-control-center/tests/network/meson.build`
- **Purpose:** Builds and registers network-related tests (`test-network-panel`, `test-wifi-panel-text`) with environment setup.
- **Key symbols/config:** `cflags` defines `TEST_SRCDIR`, NetworkManager compilation flags, `TEST_NM_SERVICE` script path; `envs` sets `G_MESSAGES_DEBUG`, build dirs, disables AT bridge (`NO_AT_BRIDGE`, `GTK_A11Y`).
- **Dependencies:** Meson, GTK/NetworkManager deps, `libtestshell_dep`, `network_panel_dep`, optional `Xvfb`.
- **Integration role:** Conditional GUI integration test under Xvfb (Python harness), plus direct C unit test for Wi-Fi text escaping.
- **Risks:** `test('test-wif-panel-text', ...)` name appears typoed; can reduce discoverability consistency. GUI test silently skipped when `Xvfb` unavailable.
- **Study notes:** Environment choices indicate CI stabilization focus (headless GTK reliability and deterministic locale/test service wiring).

### FILE: `sources/desktop/gnome-control-center/tests/network/nmtst-helpers.h`
- **Purpose:** Header-only helper layer for async/libnm test orchestration, event waiting, and NetworkManager mock-service interactions.
- **Key symbols/config:** `nmtst_create_minimal_connection()`, `EventWaitInfo`, WAIT_* macro suite (`WAIT_DECL`, `WAIT_CLIENT`, `WAIT_DEVICE`, `WAIT_CONNECTION`, `WAIT_FINISHED`), callbacks for notify/signal counting, mutators like `nmtst_set_device_state`, `nmtst_set_wired_speed`, `nmtst_remove_device`, `nmtst_add_and_activate_connection`.
- **Dependencies:** libnm types (`NMClient`, `NMDevice`, `NMConnection`, etc.), GLib main loop/signals, D-Bus proxy calls via test service (`NMTstcServiceInfo`).
- **Integration role:** Core synchronization primitive for `test-network-panel.c`, converting async NM state changes into deterministic wait-until-counters-zero flow.
- **Risks:** Macro-heavy approach can hide control flow; brittle expected-count logic can fail with upstream signal behavior changes; timeout path hard-fails tests; signal/property distinction in `connect_signals()` relies on exact names.
- **Study notes:** Important to understand event accounting model before changing tests; many “flaky” behaviors likely originate from mismatched expected signal counts.

### FILE: `sources/desktop/gnome-control-center/tests/network/test-network-panel.c`
- **Purpose:** Integration-style GTK/libnm tests validating network panel UI behavior for device presence, wired state, connection lifecycle, and VPN list updates.
- **Key symbols/config:** `NetworkPanelFixture`, setup/teardown (`fixture_set_up_empty`, `fixture_set_up_wired`), widget search helpers (`find_label`, `find_sibling`, geometry sort), test cases (`test_empty_ui`, `test_device_add`, `test_connection_add_activate`, `test_vpn_updating`, etc.).
- **Dependencies:** GTK4 + libadwaita, libnm, control-center panel type (`cc_network_panel_get_type`), object storage (`cc_object_storage_*`), helper macros from `nmtst-helpers.h`.
- **Integration role:** Exercises panel against mock NM service with real signal propagation and rendered UI text assertions.
- **Risks:** Label-string assertions are locale/format fragile (mitigated by `LC_ALL=C`); geometry-based sibling lookup can break with layout refactors; two tests are disabled due to known race/flakiness and outdated widget assumptions.
- **Study notes:** This file is the behavioral contract for wired/VPN UI; disabled blocks and issue note (`#1768`) are key context when re-enabling/modernizing tests.

### FILE: `sources/desktop/gnome-control-center/tests/network/test-network-panel.py`
- **Purpose:** Python wrapper to run C gtest binary in X11/dbusmock session context.
- **Key symbols/config:** `PanelTestCase(X11SessionTestCase, GTest)`, `g_test_exe = .../test-network-panel`, `BUILDDIR` env fallback.
- **Dependencies:** `python-dbusmock`, shared test utilities from `tests/shared` (`gtest`, `x11session`), Python `unittest`.
- **Integration role:** Provides process/session harness expected by Meson `test()` entry for GUI/network panel integration test.
- **Risks:** Hard dependency on `dbusmock`; import failure aborts test suite early. Relies on external shared harness not shown here.
- **Study notes:** Keeps C test binary focused on assertions while Python layer handles environment/session orchestration.

### FILE: `sources/desktop/gnome-control-center/tests/network/test-wifi-text.c`
- **Purpose:** Unit test for QR/Wi-Fi escape-string behavior in static functions.
- **Key symbols/config:** Includes implementation files directly (`cc-qr-code.c`, `cc-wifi-panel.c`) to access static `escape_string`; test `test_escape_qr_string()` covers NULL, quoting, escaping of `;:\`, ASCII/unicode.
- **Dependencies:** GLib test framework; source-level dependency on panel implementation files.
- **Integration role:** Fast textual correctness check, independent of Xvfb path; built as `test-wifi-panel-text`.
- **Risks:** Including `.c` files tightly couples test to internal structure and compile context; refactors in those files can break test compilation even if behavior unchanged.
- **Study notes:** Valuable regression guard for QR payload formatting edge cases; likely intended to prevent malformed Wi-Fi QR encoding.

