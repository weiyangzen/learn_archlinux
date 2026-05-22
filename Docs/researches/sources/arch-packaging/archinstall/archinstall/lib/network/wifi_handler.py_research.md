# Research: sources/arch-packaging/archinstall/archinstall/lib/network/wifi_handler.py

## Purpose
Runtime TUI helper that detects Wi-Fi hardware, starts/validates `wpa_supplicant`, scans networks via `wpa_cli`, captures password input, updates supplicant config, and enables the selected network.

## Important Symbols / Config
- `WpaCliResult(success, response, error)` result wrapper.
- `WifiHandler(InstanceRunnable[bool])` entrypoint:
  - `run()` prompts user whether to connect Wi-Fi.
  - `_enable_supplicant()` runs `wpa_supplicant -B -i <iface> -c /etc/wpa_supplicant/wpa_supplicant.conf` if needed.
  - `_setup_wifi()` scan/select/reconfigure/enable flow.
  - `_wpa_cli(command, iface)` executes shell calls through `SysCommand` and treats `FAIL` as error.
  - `_find_network_id(ssid, iface)` parses `list_networks` output.
  - `_get_scan_results(iface)` parses `scan_results` into `WifiNetwork`.

## Dependencies
- Command execution: `SysCommand`, `SysCallError`.
- Config helper: `WpaSupplicantConfig`.
- Models: `WifiNetwork`, `WifiConfiguredNetwork`.
- TUI components: confirmation/input/loading/notify/table selection screens, global `tui` exit.
- Filesystem probe: `/sys/class/net/*/wireless`.

## Integration Role
- Early interactive connectivity setup path, likely used before or during installer workflows that need network access.
- Persists credentials through `WpaSupplicantConfig`, then delegates connection control to `wpa_cli`.

## Risks
- Command strings interpolate interface and commands directly; safety depends on trusted internal values.
- Uses fixed sleeps (`5s` scan wait, `3s/5s` loading) rather than event-driven readiness checks.
- Calls `tui.exit(Result.false())` in some branches, which may have broader control-flow side effects.
- `_find_wifi_interface()` returns first wireless NIC only; multi-adapter scenarios are not user-selectable.

## Study Notes
- Error handling is mostly user-notify + boolean failure return, suitable for optional network setup paths.
- Existing stored PSK is offered as default input, improving repeat connect UX.
