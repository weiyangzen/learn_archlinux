# Research: sources/arch-packaging/archinstall/tests/conftest.py

## Purpose
Defines session-scoped pytest fixtures that return `Path` objects for test JSON fixtures and mirrorlist fixture files.

## Important Symbols / Config
- `config_fixture`, `btrfs_config_fixture`: config JSON paths.
- `creds_fixture`, `encrypted_creds_fixture`: credentials fixture paths.
- `deprecated_creds_config`, `deprecated_mirror_config`, `deprecated_audio_config`: backward-compat config fixtures.
- `mirrorlist_no_country_fixture`, `mirrorlist_with_country_fixture`, `mirrorlist_multiple_countries_fixture`: mirrorlist text fixture paths.
- All fixtures use `scope='session'` and resolve relative to `Path(__file__).parent / 'data'`.

## Dependencies
- Standard library: `pathlib.Path`.
- Third-party: `pytest`.
- Data dependency: files under `tests/data/...`.

## Integration Role
- Central fixture registry for all test modules in this directory.
- Normalizes fixture file location so test modules only declare fixture args.

## Risks
- Tight coupling to repository layout (`tests/data/...`). Moving files breaks many tests at once.
- Session scope is efficient but can hide mutation side-effects if tests modify returned files.

## Study Notes
- Pure fixture module; no assertions and no business logic.
- Naming is consistent and maps directly to test scenarios (default/deprecated/mirrorlist variants).
