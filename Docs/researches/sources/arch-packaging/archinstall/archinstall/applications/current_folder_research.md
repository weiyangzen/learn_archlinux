# Folder Research: sources/arch-packaging/archinstall/archinstall/applications

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/applications/audio.py`

- Status: `OK`
- Implements audio stack selection during installation, including package selection for PipeWire or PulseAudio and optional firmware package injection based on detected hardware requirements.
- - `AudioApp.pulseaudio_packages`: returns `['pulseaudio']`.

### `sources/arch-packaging/archinstall/archinstall/applications/bluetooth.py`

- Status: `OK`
- Provides Bluetooth installation support by adding BlueZ packages and enabling the Bluetooth system service.
- - `BluetoothApp.packages`: `['bluez', 'bluez-utils']`.

### `sources/arch-packaging/archinstall/archinstall/applications/firewall.py`

- Status: `OK`
- Installs and enables the selected firewall backend (`ufw` or `firewalld`) and applies a UFW default activation tweak.
- - `FirewallApp.ufw_packages`: `['ufw']`.

### `sources/arch-packaging/archinstall/archinstall/applications/fonts.py`

- Status: `OK`
- Installs user-selected font packages based on `FontsConfiguration` entries.
- - `FontsApp.install(install_session, fonts_config)`:

### `sources/arch-packaging/archinstall/archinstall/applications/power_management.py`

- Status: `OK`
- Configures power management daemon selection during install, choosing between `power-profiles-daemon` and `tuned` stack.
- - `PowerManagementApp.ppd_packages`: `['power-profiles-daemon']`.

### `sources/arch-packaging/archinstall/archinstall/applications/print_service.py`

- Status: `OK`
- Installs and enables baseline printing stack using CUPS and associated helper tools.
- - `PrintServiceApp.packages`: `['cups', 'system-config-printer', 'cups-pk-helper']`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
