# Research: sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-wireless-security.c

Source group: `group-004023-4e6003baf907`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-wireguard.c`

- **Purpose:** Implements `NMSettingWireGuard` and boxed `NMWireGuardPeer`, including lifecycle, validation, secret handling, peer indexing, and D-Bus conversion for WireGuard profiles.
- **Important symbols/config:** `NMWireGuardPeer` (sealed/unsealed mutable model), `nm_wireguard_peer_*` API, `PeerData`, `peers_arr` + `peers_hash` (ordered list + key lookup by public key), properties like `private-key`, `fwmark`, `listen-port`, `peer-routes`, `mtu`, `ip4/6-auto-default-route`.
- **Key behaviors:** Peer `public_key` is identity; duplicates are replaced. Invalid allowed-ips can be temporarily stored with `ALLOWED_IP_INVALID_X` prefix and rejected later by `nm_wireguard_peer_is_valid()`. Sealing enforces immutability for stored peers.
- **Dependencies:** GLib/GObject, NM core property framework, `nm_sock_addr_endpoint` parsing, secret utilities (`nm_free_secret`, secret flags validation), connection serialize/parse flags, NM error domains.
- **Integration role:** Bridges libnm setting object model to D-Bus payload (`aa{sv}` peers), secret-agent workflows (`need_secrets`, `clear_secrets`, `update_one_secret`), and connection verification (including IPv4/IPv6 method restrictions for WireGuard L3 behavior).
- **Risks/edge cases:**  
  - Secret naming depends on peer public-key string parsing macros; malformed names are ignored/fallback to parent handlers.  
  - Non-strict parsing accepts some invalid peer fields and defers failure to later verification.  
  - Peer ordering and dedup logic can shift indices on replacement, which callers must handle carefully.
- **Study notes:** Focus on `_peers_set()` (dedup/index semantics), `peers_to_dbus()/peers_from_dbus()` (serialization policy), and split validation paths `verify()` vs `verify_secrets()`.

## FILE: `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-wireless-security.c`

- **Purpose:** Implements Wi-Fi security setting (`NMSettingWirelessSecurity`) for WEP/LEAP/WPA/WPA2/WPA3/OWE/SAE policy, including crypto suite lists, key material, and secret flag plumbing.
- **Important symbols/config:** `key-mgmt`, `auth-alg`, `proto`, `pairwise`, `group`, `pmf`, `fils`, WEP keys (`wep-key0..3`, `wep-key-type`, `wep-tx-keyidx`), `psk`, LEAP creds, WPS method.
- **Key behaviors:**  
  - `need_secrets()` is keyed by `key_mgmt` mode (static WEP, WPA-PSK, SAE, LEAP, 802.1x-family).  
  - `verify()` enforces compatibility rules (mesh restrictions, LEAP constraints, 802.1x presence, PMF/key-mgmt coupling, valid algorithm lists).  
  - `verify_secrets()` validates actual secret contents (WEP format, WPA-PSK validity, LEAP secret string checks).  
  - WEP key flags are aliased across all four WEP key properties.
- **Dependencies:** `nm-setting-8021x`, `nm-setting-wireless` (mode-aware checks), nm-utils validators for WEP/PSK/WPS/string lists, NM property/secret framework.
- **Integration role:** Central policy gate for whether a Wi-Fi connection’s security tuple is structurally valid and what secrets must be requested from agents/UI.
- **Risks/edge cases:**  
  - Unknown future `key-mgmt` values are treated as not needing extra secrets (intentional forward-compat tradeoff).  
  - Algorithm allowlists are explicit; future suites require code updates.  
  - `proto/pairwise/group` are case-normalized string lists, so callers should expect canonical lowercase handling.
- **Study notes:** Track interaction points with `NMSettingWireless` (`wifi_mode`), and the distinction between mode/policy verification vs secret-content verification.

## FILE: `sources/base-system/networkmanager/src/libnm-core-impl/nm-setting-wireless.c`

- **Purpose:** Implements core Wi-Fi link-layer setting (`NMSettingWireless`): SSID/mode/channel/band, MAC behavior, denylist, AP features, wake-on-wlan, and AP security compatibility checks.
- **Important symbols/config:** `nm_setting_wireless_ap_security_compatible()`, `ssid`, `mode`, `band`, `channel`, `bssid`, `cloned-mac-address`, `assigned-mac-address` (D-Bus alias), `generate-mac-address-mask`, `mac-address-denylist` (and deprecated blacklist alias), `hidden`, `powersave`, `wake-on-wlan`, `ap-isolation`, `channel-width`.
- **Key behaviors:**  
  - Security compatibility function maps setting security expectations to AP WPA/RSN capability flags, including OWE/SAE/suite-b and adhoc RSN specifics.  
  - Verification enforces SSID length, mode/band/channel coherence, MAC format validity, wake-on-wlan bitmask semantics, AP-only constraints for `ap-isolation` and fixed `channel-width`.  
  - Normalization path detects conflicts between deprecated `mac-address-randomization` and `cloned-mac-address` and returns `NM_SETTING_VERIFY_NORMALIZABLE`.
- **Dependencies:** `nm-setting-wireless-security` API (for compatibility matching), `nm-utils` MAC/channel validators, NM property override/DBus machinery.
- **Integration role:** Primary Wi-Fi profile descriptor consumed by activation logic and clients; also carries backward-compat behavior for legacy D-Bus/API fields.
- **Risks/edge cases:**  
  - `seen-bssids` is intentionally non-roundtrippable for clients (special daemon-side semantics).  
  - `mac-address-denylist` intentionally not serialized by manager on D-Bus for compatibility transition.  
  - `rate`/`tx-power` are accepted but deprecated and normalized as invalid-to-keep.
- **Study notes:** Read `verify()` and property override definitions together; many runtime semantics come from DBus override hooks and alias handling, not only getters/setters.

