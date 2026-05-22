# Research: sources/arch-packaging/archinstall/archinstall/lib/network/wpa_supplicant.py

## Purpose
Provides lightweight parsing and rewrite utilities for `/etc/wpa_supplicant/wpa_supplicant.conf`, including network lookup/update by SSID.

## Important Symbols / Config
- `WpaSupplicantNetwork`
  - `mappings: dict[str, str]`
  - Properties: `psk`, `ssid`
  - `to_config_entry()` serializes `network={...}` and auto-adds `mesh_fwding=1` when absent.
- `WpaSupplicantConfig`
  - `config_file = /etc/wpa_supplicant/wpa_supplicant.conf`
  - `load_config()` ensures `ctrl_interface=/run/wpa_supplicant` and `update_config=1` headers exist.
  - `get_existing_network(ssid)` exact-quoted SSID match.
  - `set_network(network, psk)` append or update PSK.
  - `write_config()` rewrites full file from in-memory model.
  - `_parse_config()` basic block parser for `network={...}` entries.

## Dependencies
- `Path` filesystem operations.
- `WifiNetwork` model for incoming SSID.
- `debug` logging.

## Integration Role
- Shared persistence layer used by Wi-Fi connection workflow (`wifi_handler.py`) before reconfiguring `wpa_supplicant`.

## Risks
- Full-file rewrite may drop unsupported directives/comments outside simple handled structure.
- Plaintext PSK storage in config is expected for WPA-PSK workflows but is sensitive.
- `mesh_fwding=1` default insertion is unconditional when missing and may be unnecessary for non-mesh networks.

## Study Notes
- Parser is intentionally minimal and resilient to comments/blank lines.
- Header normalization in `load_config()` helps recover partially configured files.
