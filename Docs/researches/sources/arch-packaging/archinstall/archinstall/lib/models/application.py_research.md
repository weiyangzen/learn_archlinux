# Research: `models/application.py`

## Purpose
Defines application-level installation options (audio, bluetooth, power management, printing, firewall, fonts, zram) with parse/serialize helpers and summaries.

## Important symbols/config
- Enums: `PowerManagement`, `Audio`, `Firewall`, `FontPackage`, `ZramAlgorithm`.
- Config dataclasses: `AudioConfiguration`, `BluetoothConfiguration`, `PowerManagementConfiguration`, `PrintServiceConfiguration`, `FirewallConfiguration`, `FontsConfiguration`, `ZramConfiguration`, `ApplicationConfiguration`.
- `ApplicationConfiguration.parse_arg(...)` supports deprecated `old_audio_config` for backward compatibility.
- `ZramConfiguration.parse_arg` accepts both bool and object forms; defaults to enabled with `zstd` if object omits fields.

## Dependencies
- `SubConfig` contract (`json`, `summary`).
- `tr(...)` translation helper for user-facing descriptions.
- No direct system calls; model-only transformation layer.

## Integration role
- Bridges persisted config arguments and strongly typed runtime settings.
- Produces summary text for installation review screens and exports JSON-like config payloads.

## Risks
- Lenient parsing plus deprecated key support can hide malformed config migrations.
- `Enum` value changes are schema-breaking for stored config.
- Summary strings rely on translation keys; typo/missing translations degrade UX.

## Study notes
- Good example of `SubConfig` pattern used throughout this package.
- `FontPackage.description()` is user-guidance logic, not just data mapping.
