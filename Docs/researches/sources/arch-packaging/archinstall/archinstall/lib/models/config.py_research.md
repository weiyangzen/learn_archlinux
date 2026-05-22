# Research: `models/config.py`

## Purpose
Defines abstract base interface (`SubConfig`) implemented by model configuration classes.

## Important symbols/config
- `SubConfig` abstract methods:
  - `json() -> Any`
  - `summary() -> str | list[str] | None`

## Dependencies
- Standard library `abc` and typing only.

## Integration role
- Establishes uniform contract for serialization and human-readable summary across model modules.

## Risks
- Minimal type strictness (`Any` in `json`) allows inconsistent serialization schemas unless callers validate.

## Study notes
- This is the core polymorphism point for config aggregation/preview flows.
