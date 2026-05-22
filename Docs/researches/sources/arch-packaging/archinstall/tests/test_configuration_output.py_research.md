# Research: sources/arch-packaging/archinstall/tests/test_configuration_output.py

## Purpose
Checks roundtrip serialization of parsed config/credentials through `ConfigurationOutput.save()` and validates persisted JSON content against fixture files.

## Important Symbols / Config
- Under test: `ArchConfigHandler`, `ConfigurationOutput`.
- `test_user_config_roundtrip`:
  - Parses config fixture.
  - Forces `arch_config.version = '3.0.2'` to stabilize output.
  - Saves to `/tmp/` and compares `mirror_config` JSON (sorted keys).
  - Normalizes `disk_config` fields due to host/CI device variability.
- `test_creds_roundtrip`:
  - Parses creds fixture.
  - Saves credentials output and compares key/value items.

## Dependencies
- Standard library: `json`, `pathlib.Path`.
- Third-party: `pytest.MonkeyPatch`.
- Internal archinstall configuration output modules.
- Filesystem dependency on writable `/tmp/`.

## Integration Role
- Validates persistence layer consistency after parse stage.
- Acts as regression guard for output file naming and JSON shape.

## Risks
- Writes to shared `/tmp/`; filename collisions or stale files could affect parallel runs.
- Test only strongly checks `mirror_config` in user-config roundtrip, not full config equality.
- Hardcoded version override may mask versioning-related output differences.

## Study Notes
- Comments document deliberate compromises for multi-environment reproducibility.
- Useful reference for expected serialization contracts and known nondeterministic fields.
