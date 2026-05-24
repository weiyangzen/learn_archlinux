# Research: sources/base-system/networkmanager/src/core/supplicant/nm-supplicant-interface.c

Source group: `group-003990-7ff981ebb0c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/supplicant/nm-supplicant-config.c`
- **Purpose:** Builds per-connection wpa_supplicant network config (`a{sv}`) plus optional binary blobs, based on NM settings (wireless, wireless-security, 802.1x, MACsec).
- **Core data model:** `NMSupplicantConfigPrivate` holds `config` (`key -> ConfigOption{value,len,type}`), optional `blobs`, `ap_scan`, `fast_required`, `capabilities`, and `ap_isolation`.
- **Validation path:** `nm_supplicant_config_add_option_with_type()` validates keys/values through `nm_supplicant_settings_verify_setting()`, rejects duplicates, and stores typed values for correct D-Bus encoding in `nm_supplicant_config_to_variant()`.
- **Important symbols:** `nm_supplicant_config_add_setting_wireless()`, `nm_supplicant_config_add_setting_wireless_security()`, `nm_supplicant_config_add_setting_8021x()`, `nm_supplicant_config_add_setting_macsec()`, `add_wep_key()`, `add_pkcs11_uri_with_pin()`, `wifi_freqs_to_string()`, `get_ap_params()`.
- **Security/config behavior:** Handles WPA2/WPA3 transition logic, PMF/FILS capability gating, FT gating in AP mode, SAE/PSK encoding rules, WEP legacy handling, 802.1x cert/key scheme handling (blob/path/pkcs11), and AP scan mode selection.
- **Dependencies:** Heavy use of NM setting APIs (`NMSettingWireless*`, `NMSetting8021x`, `NMSettingMacsec`), NM utils (hex/key parsing, wifi channel/freq mapping), GLib/GVariant/GBytes/GHashTable.
- **Integration role:** Produces the exact config payload and blobs consumed by `nm_supplicant_interface_assoc()` in `nm-supplicant-interface.c`.
- **Risks:** Large surface for subtle misconfig mapping; capability-dependent branches can diverge by supplicant version; sensitive material is mostly hidden in logs but any non-hidden display values should be audited carefully.
- **Study notes:** Trace one profile end-to-end (WPA-PSK, SAE, WPA-EAP) and confirm resulting `key_mgmt`, `ieee80211w`, cert/blob fields, and `ap_scan` values.

### `sources/base-system/networkmanager/src/core/supplicant/nm-supplicant-config.h`
- **Purpose:** Public interface for building supplicant configs and querying outputs (`variant`, `blobs`, `ap_scan`, `fast_required`, `ap_isolation`).
- **Important API groups:** constructor (`nm_supplicant_config_new`), per-setting adders (wireless/security/8021x/macsec/bgscan/no-security), export/getters (`to_variant`, `get_blobs`, `get_ap_scan`, `fast_required`), AP isolation setters/getters.
- **Dependencies:** Requires NM setting type headers and `nm-supplicant-types.h` for capability/enum contracts.
- **Integration role:** Contract used by higher-level supplicant interface code during association setup.
- **Risk/consistency note:** Header declares `nm_supplicant_config_enable_pmf_akm()`; implementation is not in the provided snippet, so verify definition/location during full-source audit.

### `sources/base-system/networkmanager/src/core/supplicant/nm-supplicant-interface.c`
- **Purpose:** Runtime controller for one wpa_supplicant interface object: state machine, D-Bus orchestration, scan requests, association lifecycle, WPS, P2P, and BSS/peer cache updates.
- **Core structures:** `NMSupplicantInterfacePrivate` (state, capabilities, D-Bus handles, BSS/peer indexes/lists, scan and P2P cached properties), `AssocData`/`AddNetworkData` (async association pipeline), `WpsData` (WPS workflow state).
- **State/capability handling:** Maps supplicant state strings to `NMSupplicantInterfaceState`, merges global+iface capability masks via `_get_capability()`, defers readiness via `starting_pending_count` and `_starting_check_ready()`.
- **Association pipeline:** `nm_supplicant_interface_assoc()` sets interface properties (`ApScan`, PMK lifetime, optional `ApIsolate`), calls `AddNetwork`, removes old blobs, adds new blobs, then `SelectNetwork`; completion unified in `assoc_return()`.
- **Event ingestion:** Subscribes to properties/signals; keeps live BSS/peer objects (`_bss_info_*`, `_peer_info_*`), parses security IE/RSN/WPA details, emits GObject signals for state/BSS/peer/WPS/group/mismatch events.
- **WPS/P2P control:** Implements enrollment/cancel sequencing (`ProcessCredentials`, `Start`, `Cancel`) and P2P find/connect/disconnect/group tracking including assigned IPv4 info.
- **Dependencies:** GLib/GObject/GDBus async APIs, NM DBus helper layer, NM wifi parsing helpers, supplicant manager object, supplicant D-Bus interface constants.
- **Integration role:** Bridge between NM core policy and supplicant daemon behavior; central point where config objects from `nm-supplicant-config.c` become active network sessions.
- **Risks:** High async/race complexity (manual pending counters, cancellations, dual readiness paths); interface-global property writes per association may have edge interactions; robustness relies on strict callback ordering and cleanup on dispose/down transitions.
- **Study notes:** Focus on three flows: startup readiness gating, assoc success/failure/cancel paths, and BSS/peer add-remove churn under rapid scan changes.

### `sources/base-system/networkmanager/src/core/supplicant/nm-supplicant-interface.h`
- **Purpose:** Public type/API surface for `NMSupplicantInterface`.
- **Key contracts:** Mixed internal+supplicant state enum, auth state enum, association/disconnect/scan async callbacks, P2P/WPS operations, capability queries, bridge setter, observable properties/signals names.
- **Dependencies:** `nm-supplicant-types.h` and intrusive list type (`c-list`), plus GObject type machinery.
- **Integration role:** Consumed by NM components that manage supplicant interfaces, react to signals, and drive connect/scan/P2P workflows.
- **Risk note:** Because API exposes async callbacks and state signals, caller correctness depends on handling cancellation and transient state transitions exactly as documented by the implementation behavior.

