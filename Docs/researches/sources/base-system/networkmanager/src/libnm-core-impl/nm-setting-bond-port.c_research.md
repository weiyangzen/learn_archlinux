# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-bond-port.c

Source group: `group-004014-6c2fd600d2b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-8021x.c`

- **Purpose:** Implements `NMSetting8021x`, the core 802.1X/EAP setting object for Wi-Fi/wired enterprise auth (EAP methods, cert/key material, phase1/phase2 auth knobs, and secrets handling).
- **Important symbols/configuration:** `NMSetting8021xPrivate` stores all 802.1X state; `eap_methods_table` maps method name → `need_secrets` and `verify` callbacks; certificate scheme/format helpers (`nm_setting_802_1x_check_cert_scheme`, `_cert_impl_set`, `_cert_verify_property`) enforce blob/path/pkcs11 behavior and crypto format constraints; `verify()` validates cross-field consistency and returns normalizable errors for some missing/inferable values.
- **Dependencies:** Heavy use of libnm core infra (`NMSettingClass`, property definition macros, `_nm_setting_class_commit`), GLib containers/types, and crypto helpers from `libnm-crypto` (`nm_crypto_verify_private_key_data`, `nm_crypto_load_and_verify_certificate`, PKCS#12 checks).
- **Integration role:** This is the authoritative data-contract/validation layer used before serialization and activation; `need_secrets()` drives secret-agent prompting, `get_private_files()` exposes path-based cert/key files for private-file handling, and property metadata ties into nmcli/ifcfg-rh mapping.
- **Risks:** Security-sensitive misconfiguration is easy (unset CA cert, deprecated subject-match, optional auth flow); scheme/password rules are strict and can fail late if callers set raw properties directly instead of setter APIs; several `remove_*_by_value` paths delete list links without freeing string payload, suggesting potential small leaks; broad macro usage raises maintenance complexity.
- **Study notes:** Focus on `_cert_impl_set` + `verify` + `need_secrets_tls` as the critical flow. The phase1/phase2 split and PKCS#12 mirroring behavior (private key setting can overwrite client-cert blob) are key for understanding runtime behavior.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-adsl.c`

- **Purpose:** Implements `NMSettingAdsl`, encapsulating ADSL credentials and line/protocol parameters.
- **Important symbols/configuration:** Private fields: `username`, `password`, `protocol`, `encapsulation`, `vpi`, `vci`; `verify()` enforces required username and protocol/encapsulation enums; `verify_secrets()` validates password shape; `need_secrets()` requests password unless marked `NOT_REQUIRED`.
- **Dependencies:** Uses common NM setting property framework, `nm-setting-ppp.h` linkage context, secret validation helper `_nm_setting_verify_secret_string`.
- **Integration role:** Supplies ADSL-specific schema and validation into the shared `NMSetting` pipeline; property definitions include direct lowercase normalization for protocol/encapsulation.
- **Risks:** No cross-check here for protocol-specific constraints on `vpi/vci` beyond numeric bounds; correctness depends on higher-level connection composition and backend behavior.
- **Study notes:** Small, clean model file; primary behavior is schema enforcement and secret prompting semantics.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-bluetooth.c`

- **Purpose:** Implements `NMSettingBluetooth` for Bluetooth network profiles (`dun`, `nap`, `panu`) and remote device address handling.
- **Important symbols/configuration:** `verify()` validates `bdaddr`, resolves missing `type` via `_nm_connection_detect_bluetooth_type(connection)`, enforces type-specific required companion settings (`gsm/cdma` for DUN, bridge/interface requirements for NAP), and returns normalizable states for inferable missing type/bridge.
- **Dependencies:** Uses hardware address validation (`nm_utils_hwaddr_valid`), connection introspection (`nm_connection_get_setting_*`), and private helper `_nm_connection_verify_required_interface_name`.
- **Integration role:** Acts as the gatekeeper between generic connection objects and profile-specific Bluetooth runtime requirements.
- **Risks:** Behavior differs depending on whether a full `NMConnection` context is provided (type may be inferred vs hard-fail); normalization paths can hide missing explicit config if callers do not process normalizable errors properly.
- **Study notes:** The key nuance is inferability: `type`/`bdaddr` strictness changes by profile and available sibling settings.

## `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-bond-port.c`

- **Purpose:** Implements `NMSettingBondPort`, optional per-port parameters for interfaces enslaved into a bond.
- **Important symbols/configuration:** Two properties only: `queue-id` (`guint32`, bounded to `G_MAXUINT16`) and `prio` (`gint32`); `verify()` checks connection has `connection` setting and, if `port-type` is set, it must equal `"bond"`.
- **Dependencies:** Tied to `nm-setting-connection` (`port-type`) and bond setting constants; uses standard direct property definitions with `INFERRABLE` flags.
- **Integration role:** Provides port-level bond tuning metadata while enforcing that it is attached to the correct connection role/type.
- **Risks:** Validation does not inspect the parent bond mode compatibility for `prio` (documented as mode-dependent), so invalid combinations may only fail downstream.
- **Study notes:** Minimal file; most semantics are declarative property metadata plus one cross-setting consistency check.

