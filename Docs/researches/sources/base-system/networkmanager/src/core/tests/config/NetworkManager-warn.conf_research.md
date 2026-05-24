# Research: sources/base-system/networkmanager/src/core/tests/config/NetworkManager-warn.conf

Source group: `group-003995-297930e9934b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `NetworkManager-warn.conf`
**Purpose**
- Negative/edge test fixture to trigger parser warnings for unknown or deprecated keys while still being parseable.

**Important symbols/configuration**
- `[main] plugin=...` (singular) and `rc-managed=...` are intentionally suspicious.
- `[connectivity] audit=true` and `[connection-wifi] wifi.tx-power=99` appear intentionally unsupported for this parser path.
- `[connection] ipv4.addresses=1.2.3.4` is intentionally invalid in this context.

**Dependencies**
- Consumed by `test_config_warnings()` in `test-config.c`.

**Integration role**
- Validates warning collection order/content via `nm_config_get_warnings()`.

**Risks**
- If warning text or validation rules change, test may fail due to exact string matching and fixed warning count/order.

**Study notes**
- Good example of “parse succeeds, semantic warnings emitted” behavior.

---

## `NetworkManager.conf`
**Purpose**
- Primary positive test fixture for config parsing/merging/default resolution.

**Important symbols/configuration**
- Core sections: `[main]`, `[logging]`, `[connectivity]`, `[connection]`.
- Device-match overrides: `[connection.dev51]`, `[connection.dev52]`, `[connection.public]`.
- Ordering/override stress data: `ord.key*` across multiple `[connection.ord.*]` sections.
- Global DNS model: `[global-dns]`, `[global-dns-domain-*]`, domain-specific sections, including intentionally invalid `global-dns-domain-test.com` (missing `servers`).

**Dependencies**
- Used by many tests: simple parse, override, connection defaults, DNS parsing, signal/reload, conf.d merge, state-file flows.

**Integration role**
- Baseline input for most config unit tests; acts as canonical fixture for precedence and matching behavior.

**Risks**
- Dense mixed-validity content can make fixture maintenance error-prone.
- Tests relying on specific key ordering/precedence are brittle to parser changes.

**Study notes**
- Distinguish underscore/dot key variants (`ipv6.ip6_privacy` etc.) and where each is expected.

---

## `NetworkManager.state`
**Purpose**
- State-file fixture for persisted runtime toggles.

**Important symbols/configuration**
- `[main]` booleans: `NetworkingEnabled`, `WirelessEnabled`, `WWANEnabled`.

**Dependencies**
- Used by `test_config_state_file()`.

**Integration role**
- Verifies reading/writing persisted enablement flags through `nm_config_state_*`.

**Risks**
- Minimal; mostly format compatibility risk.

**Study notes**
- Confirms separation of runtime state persistence from static config.

---

## `bad.conf`
**Purpose**
- Parse-failure fixture.

**Important symbols/configuration**
- Non-keyfile plain text.

**Dependencies**
- Used by `test_config_parse_error()` and confdir parse-error scenario.

**Integration role**
- Ensures parser returns `G_KEY_FILE_ERROR_PARSE`.

**Risks**
- None significant; intentionally invalid.

**Study notes**
- Useful sentinel to ensure invalid files are rejected early.

---

## `global-dns-empty.conf`
**Purpose**
- Positive fixture for empty `[global-dns]` validity.

**Important symbols/configuration**
- Only `[global-dns]` section, no keys.

**Dependencies**
- Used by `test_config_global_dns()`.

**Integration role**
- Verifies empty section still means “global DNS explicitly defined”.

**Risks**
- Behavior may differ if parser semantics around empty sections change.

**Study notes**
- Test expects non-NULL searches/options vectors even when empty.

---

## `global-dns-good.conf`
**Purpose**
- Positive fixture with default and specific DNS domains.

**Important symbols/configuration**
- `[global-dns]` + `[global-dns-domain-*]` + `[global-dns-domain-test.com]`.

**Dependencies**
- Used by `test_config_global_dns()`.

**Integration role**
- Confirms valid domain hierarchy and options parsing.

**Risks**
- Validation rule changes around required default domain could affect this.

**Study notes**
- Demonstrates required wildcard/default domain when per-domain sections exist.

---

## `global-dns-invalid.conf`
**Purpose**
- Negative fixture for invalid domain-only DNS config.

**Important symbols/configuration**
- Has `[global-dns-domain-test.com]` but no `[global-dns-domain-*]`.

**Dependencies**
- Used by `test_config_global_dns()`.

**Integration role**
- Ensures parser returns NULL global DNS config for missing default domain.

**Risks**
- If validation relaxes, test expectations need updates.

**Study notes**
- Encodes a structural constraint, not just syntax.

---

## `global-dns-not-set.conf`
**Purpose**
- Positive fixture for implicit empty global-dns when only default domain exists.

**Important symbols/configuration**
- Only `[global-dns-domain-*]`.

**Dependencies**
- Used by `test_config_global_dns()`.

**Integration role**
- Verifies implicit creation of global-dns config object.

**Risks**
- Implicit-behavior changes could silently alter D-Bus-facing state.

**Study notes**
- Complements `global-dns-empty.conf` by testing implicit path.

---

## `global-dns-options.conf`
**Purpose**
- Positive fixture for global DNS options without domain sections.

**Important symbols/configuration**
- `[global-dns]` with `searches` and `options`.

**Dependencies**
- Used by `test_config_global_dns()`.

**Integration role**
- Validates standalone global settings are accepted.

**Risks**
- Low; straightforward schema case.

**Study notes**
- Boundary case: no per-domain entries.

---

## `meson.build`
**Purpose**
- Build/test registration for config unit tests.

**Important symbols/configuration**
- `test_unit = 'test-config'`.
- Sources: `nm-test-device.c`, `test-config.c`.
- Links against `libNetworkManagerTest_dep`.
- Registers test `config/test-config` via shared test script/args.

**Dependencies**
- Meson test infra, project test dependency bundle.

**Integration role**
- Entry point wiring so fixture/tests run in CI.

**Risks**
- Timeout/dependency name drift can break test execution despite correct code.

**Study notes**
- Confirms this directory is an independent test binary target.

---

## `nm-test-device.c`
**Purpose**
- Lightweight `NMDevice` subclass used in config tests without full daemon init.

**Important symbols/configuration**
- `NMTestDevice` GObject type via `G_DEFINE_TYPE`.
- Overrides:
  - `get_generic_capabilities()` => `NM_DEVICE_CAP_IS_NON_KERNEL`.
  - `constructed`/`dispose` to skip heavy NMDevice lifecycle dependencies.
- Factory: `nm_test_device_new(hwaddr)` with iface `"dummy"` and ethernet type.

**Dependencies**
- `NMDevice` internals (`nm-device-private.h`), daemon defaults headers.

**Integration role**
- Provides deterministic fake devices for match-device and per-device config resolution tests.

**Risks**
- Coupled to NMDevice internals; superclass lifecycle changes may invalidate shortcut overrides.

**Study notes**
- Critical test seam to avoid needing `NMPlatform`/`NMSettings` full stack.

---

## `nm-test-device.h`
**Purpose**
- Public test header for `NMTestDevice` type/factory.

**Important symbols/configuration**
- Type macros: `NM_TYPE_TEST_DEVICE`, cast/check helpers.
- API: `GType nm_test_device_get_type(void);`, `NMDevice *nm_test_device_new(const char *hwaddr);`.

**Dependencies**
- `devices/nm-device.h`, GLib type system.

**Integration role**
- Shared interface used by `test-config.c`.

**Risks**
- Legacy macro style (`G_TYPE_INSTANCE_GET_CLASS`) can be fragile across modern GLib changes.

**Study notes**
- Thin wrapper; behavior is in `.c`.

---

## `test-config.c`
**Purpose**
- Comprehensive unit test suite for `nm-config` parsing, override, reload, warnings, state persistence, and mutation semantics.

**Important symbols/configuration**
- Helpers:
  - `setup_config(...)` builds CLI args, parses options, calls `nm_config_setup`.
  - `assert_config_value` and `_config_get_dhcp_client_a`.
- Major test groups:
  - Basic parse/error: `test_config_simple`, `test_config_non_existent`, `test_config_parse_error`.
  - Override/merge/conf.d: `test_config_override`, `test_config_confdir`, `test_config_confdir_parse_error`.
  - Feature-specific: `test_config_warnings`, `test_config_global_dns`, `test_config_managed`, `test_config_no_auto_default`, `test_config_connectivity_check`, `test_config_state_file`, `test_config_enable`.
  - Live mutation/reload/signals: `test_config_set_values`, `test_config_signal`.
- Internal mutation framework:
  - `_set_values_user`, `_set_values_intern`, callback state tracking via `NM_CONFIG_SIGNAL_CONFIG_CHANGED`.
  - Atomic section behavior via `atomic_section_prefixes` and special keys like `NM_CONFIG_KEYFILE_KEY_ATOMIC_SECTION_WAS` / `...KEYPREFIX_WAS`.

**Dependencies**
- Core NM modules: `nm-config`, DHCP manager, fake platform, connectivity, D-Bus manager.
- GLib test framework and keyfile APIs.
- Local fixture files in `TEST_DIR` and generated temp files in `BUILD_DIR`.

**Integration role**
- Regression net for config engine behavior and compatibility assumptions.
- Verifies emitted change flags (`NMConfigChangeFlags`) and warning strings.

**Risks**
- High brittleness from strict string/order assertions and exact change-flag expectations.
- Global mutable test knobs (`_nm_config_match_env`, `_nm_config_match_nm_version`) require ordering discipline.
- Feature-gated branch (`#if WITH_CONCHECK`) can hide coverage gaps in some builds.

**Study notes**
- Start reading from `setup_config()` then follow each `g_test_add_func` registration in `main()`.
- `test_config_set_values()` is key for understanding user vs intern config layering and atomic replacement semantics.

