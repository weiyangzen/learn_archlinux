# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/applications

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/applications/__init__.py`

- Status: `OK`
- This module is an empty package initializer for `archinstall.lib.applications`. It currently provides no exports, side effects, or package-level setup.
- - No symbols defined.

### `sources/arch-packaging/archinstall/archinstall/lib/applications/application_handler.py`

- Status: `OK`
- Implements `ApplicationHandler`, an orchestration layer that takes a resolved `ApplicationConfiguration` and performs concrete application installs into an `Installer` session.
- - `ApplicationHandler.install_applications(install_session, app_config, users=None)`:

### `sources/arch-packaging/archinstall/archinstall/lib/applications/application_menu.py`

- Status: `OK`
- Defines TUI workflow for collecting `ApplicationConfiguration` choices. It contains `ApplicationMenu` plus async selector helpers for Bluetooth, audio, print service, power management, firewall, and optional font pack...
- - `ApplicationMenu(AbstractSubMenu[ApplicationConfiguration])`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
