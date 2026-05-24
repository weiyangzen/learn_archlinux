# Research: sources/base-system/networkmanager/src/nm-dispatcher/tests/dispatcher-connectivity-unknown

Source group: `group-004092-af7d260ccf35`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/nm-dispatcher/tests/dispatcher-connectivity-full`
- **Purpose:** Test fixture for `connectivity-change` action when state is known (`FULL`), verifying dispatcher env generation includes connectivity signal.
- **Important symbols/config:** `[main] action=connectivity-change`, `connectivity-state=FULL`; `[env]` includes `NM_DISPATCHER_ACTION=connectivity-change` and `CONNECTIVITY_STATE=FULL`.
- **Dependencies:** Consumed by `test-dispatcher-envp.c` (`test_connectivity_changed()` -> `test_generic()`), parsed via `GKeyFile`.
- **Integration role:** Defines expected key/value env set used to validate `nm_dispatcher_utils_construct_envp()`.
- **Risks:** If connectivity enum/string mapping changes, fixture can fail despite functional behavior changes being intentional.
- **Study notes:** Paired with `dispatcher-connectivity-unknown` to assert selective export of `CONNECTIVITY_STATE`.

---

### `sources/base-system/networkmanager/src/nm-dispatcher/tests/dispatcher-connectivity-unknown`
- **Purpose:** Fixture for `connectivity-change` with unknown connectivity, ensuring dispatcher does **not** export `CONNECTIVITY_STATE`.
- **Important symbols/config:** `[main] connectivity-state=UNKNOWN`; `[env]` intentionally omits `CONNECTIVITY_STATE`.
- **Dependencies:** Same parser/test flow as above.
- **Integration role:** Negative-case guard for env filtering logic.
- **Risks:** Subtle regression risk if unknown states begin to be exported; this fixture would catch it, but may require update if policy changes.
- **Study notes:** The delta vs `...-full` is minimal and intentional; useful for behavior-diff testing.

---

### `sources/base-system/networkmanager/src/nm-dispatcher/tests/dispatcher-down`
- **Purpose:** Fixture for standard `down` dispatcher event.
- **Important symbols/config:** `[main] action=down`, `expected-iface=wlan0`; `[env]` includes connection identity/path plus `DEVICE_IFACE`/`DEVICE_IP_IFACE`.
- **Dependencies:** Parsed into connection/device variants and expected env hash table.
- **Integration role:** Validates baseline env population for non-VPN teardown events.
- **Risks:** Hardcoded `CONNECTION_DBUS_PATH` and filename normalization assumptions can drift with refactors.
- **Study notes:** No proxy/IP/DHCP sections here, so it isolates core connection/device env keys.

---

### `sources/base-system/networkmanager/src/nm-dispatcher/tests/dispatcher-external`
- **Purpose:** Fixture for `up` action on an external connection (`external=1`), including proxy/IP4 metadata.
- **Important symbols/config:** `[main] external=1`; `[env]` expects `CONNECTION_EXTERNAL=1`, PAC values, `IP4_*` summary keys.
- **Dependencies:** `parse_main()` adds `external` property; `parse_proxy()`/`parse_ip4()` convert sections into variants.
- **Integration role:** Confirms external-connection flag and network/proxy propagation into dispatcher env.
- **Risks:** Tight coupling to exact serialization format for IP4 address and route counts.
- **Study notes:** Uses device `type=13` and interface `virbr0`, differentiating bridge/virtual path from WLAN fixtures.

---

### `sources/base-system/networkmanager/src/nm-dispatcher/tests/dispatcher-up`
- **Purpose:** Full-feature fixture for normal `up` event with DHCP4, proxy, and IP4 data.
- **Important symbols/config:** Dense `[dhcp4]` section mapped to `DHCP4_*`; `[ip4]` mapped to `IP4_*`; PAC values included.
- **Dependencies:** Exercises `parse_ip4()`, `parse_dhcp()`, `add_uint_array()`, and dynamic PATH handling in assertion loop.
- **Integration role:** Primary positive-path coverage for dispatcher env construction.
- **Risks:** Large expected env surface increases brittleness to harmless formatting/order/schema adjustments.
- **Study notes:** Good reference fixture for understanding canonical NM dispatcher env naming.

---

### `sources/base-system/networkmanager/src/nm-dispatcher/tests/dispatcher-vpn-down`
- **Purpose:** Fixture for `vpn-down` event where transport iface differs from base device iface.
- **Important symbols/config:** `expected-iface=tun0`, `DEVICE_IFACE=wlan0`, `DEVICE_IP_IFACE=tun0`, action `vpn-down`.
- **Dependencies:** Uses same proxy/IP4/DHCP4 parsing paths as `dispatcher-up`.
- **Integration role:** Verifies VPN action-specific iface selection and env contents.
- **Risks:** Incorrect assumptions about `DEVICE_IFACE` vs `DEVICE_IP_IFACE` semantics can cause regressions.
- **Study notes:** Mirrors `vpn-up` data; action string and expected iface behavior are the key check points.

---

### `sources/base-system/networkmanager/src/nm-dispatcher/tests/dispatcher-vpn-up`
- **Purpose:** Fixture for `vpn-up` event with VPN tunnel iface expected in output.
- **Important symbols/config:** Action `vpn-up`; same split iface model (`wlan0` physical, `tun0` IP iface).
- **Dependencies:** Same parser and env-construction path; invoked by `test_vpn_up()`.
- **Integration role:** Ensures dispatcher includes proper VPN-related env framing during tunnel activation.
- **Risks:** Duplicate-heavy fixture pair (`vpn-up`/`vpn-down`) can hide unintended divergence if only one is updated.
- **Study notes:** Compare with `test_up_empty_vpn_iface()` behavior in C test to understand empty VPN iface handling path.

---

### `sources/base-system/networkmanager/src/nm-dispatcher/tests/meson.build`
- **Purpose:** Build and register the dispatcher env test binary.
- **Important symbols/config:** Defines executable `test-dispatcher-envp` from `test-dispatcher-envp.c` + `dispatcher_nmdbus_dispatcher_sources`; registers Meson `test(...)`.
- **Dependencies:** `libnm_dep`, `glib_dep`, linked libs: `libnm_dispatcher_core`, `libnm_log_null`, `libnm_glib_aux`, `libnm_std_aux`, `libc_siphash`; `introspection_extra_cflags`.
- **Integration role:** Hooks this test suite into overall NetworkManager test pipeline via `test_script` + `test_args`.
- **Risks:** Link/source list drift can break tests without code changes in test file itself.
- **Study notes:** Confirms this suite validates both env construction and dbus dispatcher skeleton codegen wiring.

---

### `sources/base-system/networkmanager/src/nm-dispatcher/tests/test-dispatcher-envp.c`
- **Purpose:** End-to-end unit test harness that loads INI fixtures, builds NM D-Bus-like variants, calls dispatcher env constructor, and compares generated env to expected.
- **Important symbols/config:**
  - `TEST_DIR` points to fixture directory.
  - Core parsers: `parse_main`, `parse_device`, `parse_proxy`, `parse_ip4`, `parse_dhcp`.
  - Driver: `get_dispatcher_file()` populates all variant inputs + expected env hash.
  - Verifier: `test_generic()` calls `nm_dispatcher_utils_construct_envp()` and checks env membership/iface.
  - Registered tests: `/dispatcher/up`, `/down`, `/vpn_up`, `/vpn_down`, `/external`, `/connectivity_changed`, `/up_empty_vpn_iface`, `/gdbus-codegen`.
- **Dependencies:** GLib/GObject (`GKeyFile`, `GVariant`, `GHashTable`, `g_test_*`), libnm APIs (`NMConnection`, `NMIPAddress`, `NMIPRoute`), dispatcher utils/API headers, generated `nmdbus_dispatcher_skeleton`.
- **Integration role:** Validates contract between NM state objects and shell env exported to dispatcher scripts; also sanity-checks D-Bus skeleton generation.
- **Risks:**
  - Parser uses many `g_assert*` paths; malformed fixture causes hard abort, not graceful diagnostics.
  - `parse_device()` treats `state/type == 0` as invalid, so legitimate zero values (if ever allowed) would be untestable.
  - Env comparison is set-membership based; does not detect duplicate keys, only size + presence.
  - `PATH` comparison depends on runtime env and intentionally normalizes value, which can mask PATH formatting issues.
- **Study notes:** Best file to understand how fixture sections map to exported env variable names and when fields are intentionally omitted (e.g., unknown connectivity, empty VPN iface).

