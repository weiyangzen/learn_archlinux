# Research: `models/profile.py`

## Purpose
Represents selected installation profile with optional GPU driver and greeter preferences.

## Important symbols/config
- `ProfileConfiguration(SubConfig)` fields: `profile`, `gfx_driver`, `greeter`.
- `json()` delegates profile serialization to `profile_handler.to_json(...)`.
- `parse_arg(...)` delegates profile parsing and maps optional `gfx_driver`/`greeter` strings to enums.
- Explicit guard rejects legacy `Nvidia (proprietary)` value with migration guidance.

## Dependencies
- `Profile`, `GreeterType` from default profiles.
- `GfxDriver` hardware model.
- Runtime import of `profile_handler` to avoid top-level cycle.
- `SubConfig` and translation helper.

## Integration role
- Connects profile subsystem to persisted config and human summary output.
- Enforces deprecation policy for removed proprietary Nvidia package path.

## Risks
- Summary contains typo (`grphics`) that may leak into user-facing UI.
- Dynamic imports and external handler contracts are coupling points for runtime errors.

## Study notes
- This model is thin by design and intentionally delegates most profile semantics to handler logic.
