# Folder Research: sources/arch-packaging/archinstall/tests

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 7
- Recursive files: 17
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/archinstall/tests/data`

## Direct File Signals

### `sources/arch-packaging/archinstall/tests/__init__.py`

- Status: `OK`
- Package marker for the `tests` module in `archinstall`. The file is intentionally empty.
- - No symbols, imports, or runtime configuration.

### `sources/arch-packaging/archinstall/tests/conftest.py`

- Status: `OK`
- Defines session-scoped pytest fixtures that return `Path` objects for test JSON fixtures and mirrorlist fixture files.
- - `config_fixture`, `btrfs_config_fixture`: config JSON paths.

### `sources/arch-packaging/archinstall/tests/test_args.py`

- Status: `OK`
- Validates CLI argument parsing and config/credentials parsing through `ArchConfigHandler`, including default values, explicit flags, full config materialization, deprecated schema compatibility, and encrypted credenti...
- - Core under test:

### `sources/arch-packaging/archinstall/tests/test_configuration_output.py`

- Status: `OK`
- Checks roundtrip serialization of parsed config/credentials through `ConfigurationOutput.save()` and validates persisted JSON content against fixture files.
- - Under test: `ArchConfigHandler`, `ConfigurationOutput`.

### `sources/arch-packaging/archinstall/tests/test_mirrorlist.py`

- Status: `OK`
- Verifies mirrorlist parsing into region buckets via `MirrorListHandler` for three fixture variants: no country tag, one country, and multiple countries.
- - Under test: `MirrorListHandler` methods:

### `sources/arch-packaging/archinstall/tests/test_password_strength.py`

- Status: `OK`
- Parameterized unit test for `PasswordStrength.strength()` classification over representative password patterns.
- - Under test: `PasswordStrength` enum/static evaluator.

### `sources/arch-packaging/archinstall/tests/test_share_log.py`

- Status: `OK`
- Property-based and mocked-I/O tests for `share_install_log`, validating behavior for missing/empty logs, successful uploads, truncation semantics, network failures, and invalid server responses.
- - Under test: `archinstall.lib.log.share_install_log`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
