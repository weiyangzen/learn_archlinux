# Research: `models/__init__.py`

## Purpose
Package barrel file that re-exports core model classes/enums used across `archinstall.lib.models` so callers can import from one namespace.

## Important symbols/config
- Imports and re-exports configuration/data models from application, bootloader, device, locale, mirrors, network, packages, profile, and users modules.
- `__all__` explicitly controls public API surface and includes low-level internals like `_DeviceInfo`.

## Dependencies
- Purely depends on sibling model modules.
- No runtime logic; import-time dependency aggregator.

## Integration role
- Provides stable central import path for installers/UI/config parsers.
- Couples module load order: importing this file imports all listed model modules.

## Risks
- Any renamed/moved symbol in child modules breaks import fan-out.
- Exporting private-like `_DeviceInfo` can lock consumers to internal representation.

## Study notes
- Treat this file as public API manifest for model layer.
- Check `__all__` first when auditing externally expected model contracts.
