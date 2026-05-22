# Research: sources/arch-packaging/archinstall/archinstall/lib/network/network_menu.py

## Purpose
Implements TUI workflows for selecting global network mode and authoring manual per-interface static/DHCP settings.

## Important Symbols / Config
- `ManualNetworkConfig(ListManager[Nic])`
  - Actions: add/edit/delete interface entries.
  - `_select_iface()` uses `list_interfaces()` and excludes already-configured interfaces.
  - `_get_ip_address()` validates via `ipaddress.ip_interface`; supports multi-value entry (space-separated DNS).
  - `_edit_iface()` prompts for mode: `DHCP (auto detect)` or `IP (static)`.
- `select_network(preset)` presents `NicType` choices and returns `NetworkConfiguration`.

## Dependencies
- TUI/menu primitives: `Input`, `Selection`, `ListManager`, `MenuItem`, `MenuItemGroup`, `ResultType`.
- Networking discovery: `list_interfaces`.
- Models: `NetworkConfiguration`, `Nic`, `NicType`.
- i18n: `tr`.

## Integration Role
- Front-end configuration layer before installation.
- Produces normalized model objects consumed by installer logic (`network_handler.install_network_config`).

## Risks
- Duplicate `if not available:` block in `_select_iface()` is harmless but signals cleanup debt.
- `_get_ip_address()` accepts any `ip_interface` for gateway and DNS fields, so CIDR-form DNS/gateway is not prevented.
- If user selects manual mode and returns no NICs, flow falls back to `preset`; this may hide intent to clear prior config.

## Study Notes
- `MenuItemGroup(..., sort_items=True)` can reorder interface/mode displays; verify UX expectations.
- `ResultType.Reset` branches currently raise errors in paths expected to be unreachable.
