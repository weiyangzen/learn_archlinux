# Research: sources/arch-packaging/archinstall/examples/config-sample.json

## Purpose
Comprehensive sample configuration for guided/silent archinstall runs, covering disk layout, mirrors, network, locale, profile, swap, and package behavior.

## Important Symbols / Config
- Top-level script selector: `"script": "guided"`.
- Disk model uses `"config_type": "default_layout"` with one device (`/dev/sda`) and three partitions (`/boot`, `/`, `/home`), each with explicit size/start units.
- Boot settings: `Systemd-boot`, `uki=false`, `removable=false`.
- Mirror block includes regional mirrors, custom servers, optional repo `testing`, and custom repo signing policy.
- Network block is `manual` with NIC attributes (`iface`, `ip`, `gateway`, `dns`).
- Profile block targets desktop flow (`main: Desktop`, `details: KDE Plasma`).
- Version pin: `"version": "2.8.6"`.

## Dependencies
Consumed by archinstall argument/config parsing (`ArchConfigHandler` + model serializers) and by guided installer logic.

## Integration Role
Canonical test fixture for config-file driven installs and schema coverage across major subsystems.

## Risks
- Schema drift risk across archinstall versions (field names/types can change).
- Sample values include destructive disk wipe (`wipe: true`) and placeholder mirror/repo URLs.
- Mixed network fields (`dhcp: true` with static `ip`) may need semantic validation per version.

## Study Notes
Strong map of current config surface area; compare with code models when debugging config import failures.
