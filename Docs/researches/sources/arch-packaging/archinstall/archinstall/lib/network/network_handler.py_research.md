# Research: sources/arch-packaging/archinstall/archinstall/lib/network/network_handler.py

## Purpose
Maps selected network strategy (`NicType`) to installer actions (package install, service enable/disable, and config file writes) during system installation.

## Important Symbols / Config
- `install_network_config(network_config, installation, profile_config)`
- `_configure_nm_iwd(installation)` writes `/etc/NetworkManager/conf.d/wifi_backend.conf` with `wifi.backend=iwd`.
- `_configure_iwd_standalone(installation)` writes:
  - `/etc/iwd/main.conf` with `EnableNetworkConfiguration=true` and `NameResolvingService=systemd`
  - `/etc/systemd/network/20-wired.network` for wired DHCP
  - `/etc/resolv.conf` symlink to `systemd-resolved` stub
- Service names used: `NetworkManager.service`, `iwd.service`, `systemd-networkd.service`, `systemd-resolved.service`.

## Dependencies
- `Installer` methods (`copy_iso_network_config`, `add_additional_packages`, `enable_service`, `disable_service`, `configure_nic`).
- Models: `NetworkConfiguration`, `NicType`, `ProfileConfiguration`.
- `textwrap` for deterministic multiline config content.

## Integration Role
- Consumes UI/model output from network selection flow and performs concrete installation-time network provisioning.
- Bridges high-level user choice into target filesystem and systemd state.

## Risks
- `NicType.MANUAL` enables `systemd-networkd`/`systemd-resolved` without `.service` suffix, unlike other branches; consistency depends on `Installer.enable_service` implementation.
- Overwrites/symlinks `/etc/resolv.conf`; may conflict with alternate resolver expectations.
- IWD standalone path assumes wired interfaces should always use DHCP.

## Study Notes
- Desktop profile detection adds `network-manager-applet`, making this module partly profile-aware.
- NM+IWD mode explicitly disables standalone `iwd.service`, relying on NetworkManager backend integration.
