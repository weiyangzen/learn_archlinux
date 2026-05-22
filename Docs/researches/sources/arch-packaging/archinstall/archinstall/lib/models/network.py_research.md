# Research: `models/network.py`

## Purpose
Defines network installation strategies (ISO copy, NetworkManager variants, iwd, manual NIC config) and Wi-Fi scan/config parsing helpers.

## Important symbols/config
- `NicType` enum with translated UI messages.
- `Nic` dataclass supports DHCP/static fields and generates systemd-networkd config via `as_systemd_config()`.
- `NetworkConfiguration(SubConfig)` stores selected type and optional manual NIC list; `parse_arg` returns `None` for incomplete/unsupported config.
- Wi-Fi parsing models:
  - `WifiNetwork.from_wpa(results)` for scan output.
  - `WifiConfiguredNetwork.from_wpa_cli_output(list_networks)` for configured profile listing.

## Dependencies
- `SubConfig`, logging (`debug`), regex parsing, translation helper.

## Integration role
- Bridges UI/network profile choices into persisted config and networkd snippets.
- Provides typed interpretation of `wpa_cli`/scan text outputs.

## Risks
- Parser expectations are rigid (token counts and tab-separated formats); output deviations are silently skipped.
- `from_wpa_cli_output` has `except ValueError, IndexError:` syntax, which is invalid in Python 3 (`except (ValueError, IndexError):`) and appears buggy.

## Study notes
- Manual NIC path is intentionally optional and only populated for `NicType.MANUAL`.
- Worth auditing call sites for the potential exception-syntax defect.
