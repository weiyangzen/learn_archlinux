# Research: sources/arch-packaging/archinstall/archinstall/applications/bluetooth.py

## Purpose
Provides Bluetooth installation support by adding BlueZ packages and enabling the Bluetooth system service.

## Important Symbols / Config
- `BluetoothApp.packages`: `['bluez', 'bluez-utils']`.
- `BluetoothApp.services`: `['bluetooth.service']`.
- `BluetoothApp.install(install_session)`: logs action, installs packages, enables service.

## Dependencies
- `Installer` API: `add_additional_packages`, `enable_service`.
- `archinstall.lib.log.debug` for install logs.

## Integration Role
A minimal feature module in the application layer. Higher-level install flow calls this when Bluetooth support is requested.

## Risks / Caveats
- No post-install validation of controller presence or service readiness.
- Assumes service unit name remains stable across package versions.

## Study Notes
- Pattern matches other “simple app” modules: static package/service lists + one `install()` method.
