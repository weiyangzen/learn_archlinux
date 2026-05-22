# Research: `models/package_types.py`

## Purpose
Defines kernel package enum and default kernel selection constant.

## Important symbols/config
- `Kernel(StrEnum)`: `LINUX`, `LINUX_LTS`, `LINUX_ZEN`, `LINUX_HARDENED`.
- `DEFAULT_KERNEL: Final = Kernel.LINUX`.

## Dependencies
- Standard library enum/typing only.

## Integration role
- Shared typed source of truth for kernel package choices in package/profile flows.

## Risks
- Any renaming of enum values affects persisted config compatibility.

## Study notes
- Minimal module; mostly semantic centralization.
