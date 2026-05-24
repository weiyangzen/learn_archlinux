# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/models

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 14
- Recursive files: 14
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/models/__init__.py`

- Status: `OK`
- Package barrel file that re-exports core model classes/enums used across `archinstall.lib.models` so callers can import from one namespace.
- - Imports and re-exports configuration/data models from application, bootloader, device, locale, mirrors, network, packages, profile, and users modules.

### `sources/arch-packaging/archinstall/archinstall/lib/models/application.py`

- Status: `OK`
- Defines application-level installation options (audio, bluetooth, power management, printing, firewall, fonts, zram) with parse/serialize helpers and summaries.
- - Enums: `PowerManagement`, `Audio`, `Firewall`, `FontPackage`, `ZramAlgorithm`.

### `sources/arch-packaging/archinstall/archinstall/lib/models/authentication.py`

- Status: `OK`
- Models authentication-related installer state: root password presence, user list linkage, and optional U2F login mode.
- - `U2FLoginMethod` enum (`Passwordless`, `SecondFactor`) with translated display labels.

### `sources/arch-packaging/archinstall/archinstall/lib/models/bootloader.py`

- Status: `OK`
- Defines supported bootloaders and encapsulates default selection, parsing, summary, and preview behavior.
- - `Bootloader` enum: `NO_BOOTLOADER`, `Systemd`, `Grub`, `Efistub`, `Limine`, `Refind`.

### `sources/arch-packaging/archinstall/archinstall/lib/models/config.py`

- Status: `OK`
- Defines abstract base interface (`SubConfig`) implemented by model configuration classes.
- - `SubConfig` abstract methods:

### `sources/arch-packaging/archinstall/archinstall/lib/models/device.py`

- Status: `OK`
- Primary storage model layer for archinstall: disk layout selection, partition and filesystem modeling, LVM, Btrfs snapshots/subvolumes, encryption metadata, units/sizes, and lsblk-backed device info.
- - Layout and table enums: `DiskLayoutType`, `PartitionTable`, `PartitionType`, `PartitionFlag`, `FilesystemType`, `ModificationStatus`.

### `sources/arch-packaging/archinstall/archinstall/lib/models/locale.py`

- Status: `OK`
- Encapsulates keyboard and locale settings with defaults, argument parsing, serialization, and preview output.
- - `LocaleConfiguration(SubConfig)` fields: `kb_layout`, `sys_lang`, `sys_enc`, `console_font` (default `default8x16`).

### `sources/arch-packaging/archinstall/archinstall/lib/models/mirrors.py`

- Status: `OK`
- Models Arch mirror status data and installer mirror/repository configuration, including custom servers/repos and mirror-region config generation.
- - Pydantic status models: `MirrorStatusEntryV3`, `MirrorStatusListV3` (strictly version 3).

### `sources/arch-packaging/archinstall/archinstall/lib/models/network.py`

- Status: `OK`
- Defines network installation strategies (ISO copy, NetworkManager variants, iwd, manual NIC config) and Wi-Fi scan/config parsing helpers.
- - `NicType` enum with translated UI messages.

### `sources/arch-packaging/archinstall/archinstall/lib/models/package_types.py`

- Status: `OK`
- Defines kernel package enum and default kernel selection constant.
- - `Kernel(StrEnum)`: `LINUX`, `LINUX_LTS`, `LINUX_ZEN`, `LINUX_HARDENED`.

### `sources/arch-packaging/archinstall/archinstall/lib/models/packages.py`

- Status: `OK`
- Provides package/repository data models for remote search results, local package info, available package metadata, and package grouping.
- - `Repository` enum includes standard and testing repos (`core`, `extra`, `multilib`, `*-testing`).

### `sources/arch-packaging/archinstall/archinstall/lib/models/pacman.py`

- Status: `OK`
- Encapsulates pacman behavior toggles (parallel downloads and colored output) as a serializable sub-configuration.
- - `PacmanConfiguration(SubConfig)` defaults: `parallel_downloads=5`, `color=True`.

### `sources/arch-packaging/archinstall/archinstall/lib/models/profile.py`

- Status: `OK`
- Represents selected installation profile with optional GPU driver and greeter preferences.
- - `ProfileConfiguration(SubConfig)` fields: `profile`, `gfx_driver`, `greeter`.

### `sources/arch-packaging/archinstall/archinstall/lib/models/users.py`

- Status: `OK`
- Defines user/password domain models, password strength heuristics, and safe serialization/display for account provisioning.
- - `PasswordStrength` enum with translated labels and color mapping.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
