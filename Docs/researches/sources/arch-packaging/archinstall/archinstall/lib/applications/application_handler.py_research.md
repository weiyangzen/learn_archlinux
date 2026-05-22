# Research: `sources/arch-packaging/archinstall/archinstall/lib/applications/application_handler.py`

## Purpose
Implements `ApplicationHandler`, an orchestration layer that takes a resolved `ApplicationConfiguration` and performs concrete application installs into an `Installer` session.

## Important Symbols / Config
- `ApplicationHandler.install_applications(install_session, app_config, users=None)`:
  - Gate-checks each sub-configuration and conditionally invokes installer apps.
  - Installation order is fixed in code:
    1. Bluetooth
    2. Audio
    3. Power management
    4. Print service
    5. Firewall
    6. Fonts
- Decision conditions:
  - Bluetooth installs only when `bluetooth_config.enabled` is true.
  - Audio installs only when configured and not `Audio.NO_AUDIO`.
  - Print service installs only when `print_service_config.enabled` is true.
  - Power management, firewall, fonts install when corresponding config object is present.

## Dependencies
- Installer app implementations:
  - `AudioApp`, `BluetoothApp`, `FirewallApp`, `FontsApp`, `PowerManagementApp`, `PrintServiceApp` from `archinstall.applications.*`.
- Models:
  - `ApplicationConfiguration` and `Audio` enums/models.
  - `User` model list for audio-related user configuration.
- Type-only dependency:
  - `Installer` via `TYPE_CHECKING` to avoid runtime import coupling.

## Integration Role
- Bridges UI/model selection outputs (`ApplicationConfiguration`) to imperative install actions.
- Centralizes conditional install logic so application-specific classes remain focused on package/service setup details.

## Risks
- Fixed install order may hide inter-app dependency assumptions; no explicit dependency graph or conflict checks.
- No local exception handling: any app install failure bubbles up and may stop subsequent installs.
- `users` is only forwarded to `AudioApp`; if other installers later need user context, this interface may drift.

## Study Notes
- Constructor is intentionally empty (`pass`), indicating a stateless orchestrator.
- Uses explicit object construction per install call (`XApp().install(...)`), favoring simplicity over dependency injection/test seams.
