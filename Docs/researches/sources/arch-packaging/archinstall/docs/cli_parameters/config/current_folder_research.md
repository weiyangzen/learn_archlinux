# Folder Research: sources/arch-packaging/archinstall/docs/cli_parameters/config

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/docs/cli_parameters/config/config_options.csv`

- Status: `OK`
- `config_options.csv` is the central reference table for Archinstall JSON config keys used by CLI automation (`--config`/non-interactive paths). It documents key name, accepted values, meaning, and whether each option...
- - Schema columns: `Key`, `Value(s)`, `Description`, `Required`.

### `sources/arch-packaging/archinstall/docs/cli_parameters/config/custom_commands.rst`

- Status: `OK`
- Explains the `custom_commands` config entry, which runs user-provided commands after base installation inside the target system via `arch-chroot`.
- - Top-level key: `custom_commands`

### `sources/arch-packaging/archinstall/docs/cli_parameters/config/disk_config.rst`

- Status: `OK`
- Defines the three supported `disk_config` modes and provides JSON examples for default/manual storage layouts, including filesystem-specific partition structures.
- - `config_type` modes:

### `sources/arch-packaging/archinstall/docs/cli_parameters/config/disk_encryption.rst`

- Status: `OK`
- Documents top-level `disk_encryption` configuration and how encrypted targets are selected.
- - Root key: `disk_encryption`

### `sources/arch-packaging/archinstall/docs/cli_parameters/config/manual_options.csv`

- Status: `OK`
- Provides the compact option table for each `device_modifications` entry used by `manual_partitioning` mode in `disk_config`.
- - Columns: `Key`, `Value(s)`, `Description`, `Required`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
