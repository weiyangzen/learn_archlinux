# Research: sources/arch-packaging/archinstall/tests/test_args.py

## Purpose
Validates CLI argument parsing and config/credentials parsing through `ArchConfigHandler`, including default values, explicit flags, full config materialization, deprecated schema compatibility, and encrypted credentials decryption paths.

## Important Symbols / Config
- Core under test:
  - `ArchConfigHandler`, `Arguments`, `ArchConfig`.
- Model assertions cover many config domains:
  - Application/audio/bluetooth/print/zram.
  - Auth/users/U2F.
  - Locale/language.
  - Disk layout.
  - Profile/GPU driver/greeter.
  - Mirror/custom repos.
  - Network/NIC.
  - Bootloader/pacman/packages/services/commands.
- Key tests:
  - `test_default_args`: exact default `Arguments` contract.
  - `test_correct_parsing_args`: full flag parsing from `sys.argv`.
  - `test_config_file_parsing`: large object equality against fixture-driven config.
  - `test_deprecated_*_parsing`: backward compatibility checks.
  - `test_encrypted_creds_with_arg` and `test_encrypted_creds_with_env_var`: decryption key via CLI and env var.
- Special handling:
  - `arch_config.disk_config.device_modifications = []` before equality due to environment-dependent device checks.
  - Uses `version('archinstall')` for expected config version.

## Dependencies
- Standard library: `os`, `pathlib.Path`, `importlib.metadata.version`.
- Third-party: `pytest.MonkeyPatch`.
- Internal archinstall modules across args, hardware, profiles, translation, and many model types.

## Integration Role
- High-value regression net for parser behavior and schema interpretation.
- Encodes expected mapping from raw CLI/JSON inputs to strongly-typed model objects.
- Ensures old config formats still parse into modern structures.

## Risks
- High brittleness: deep object equality makes tests sensitive to benign defaults/model-field changes.
- Environment leakage risk: `os.environ['ARCHINSTALL_CREDS_DECRYPTION_KEY']` is set directly (not via monkeypatch env helper), so cross-test contamination is possible.
- Version dependency: `version('archinstall')` assumes installed package metadata available in test environment.

## Study Notes
- This is effectively a specification for `ArchConfigHandler` behavior.
- Deprecated config tests indicate active migration support expectations.
- Coverage is broad in model surface but concentrated in deterministic fixture values.
