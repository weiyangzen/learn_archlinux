# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/network

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/network/__init__.py`

- Status: `OK`
- Empty package module for `archinstall.lib.network`. It provides the package boundary but no runtime behavior.
- - None. File is 0 bytes.

### `sources/arch-packaging/archinstall/archinstall/lib/network/network_handler.py`

- Status: `OK`
- Maps selected network strategy (`NicType`) to installer actions (package install, service enable/disable, and config file writes) during system installation.
- - `install_network_config(network_config, installation, profile_config)`

### `sources/arch-packaging/archinstall/archinstall/lib/network/network_menu.py`

- Status: `OK`
- Implements TUI workflows for selecting global network mode and authoring manual per-interface static/DHCP settings.
- - `ManualNetworkConfig(ListManager[Nic])`

### `sources/arch-packaging/archinstall/archinstall/lib/network/wifi_handler.py`

- Status: `OK`
- Runtime TUI helper that detects Wi-Fi hardware, starts/validates `wpa_supplicant`, scans networks via `wpa_cli`, captures password input, updates supplicant config, and enables the selected network.
- - `WpaCliResult(success, response, error)` result wrapper.

### `sources/arch-packaging/archinstall/archinstall/lib/network/wpa_supplicant.py`

- Status: `OK`
- Provides lightweight parsing and rewrite utilities for `/etc/wpa_supplicant/wpa_supplicant.conf`, including network lookup/update by SSID.
- - `WpaSupplicantNetwork`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
