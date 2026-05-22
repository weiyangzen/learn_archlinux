# Research: sources/arch-packaging/archinstall/archinstall/lib/utils/util.py

## Purpose
Provides small, cross-cutting runtime helpers: UTC timestamping, environment mode detection, password generation, and adaptive column formatting.

## Important symbols / config
- `timestamp() -> str`: current UTC time formatted as `%Y-%m-%d %H:%M:%S`.
- `running_from_iso() -> bool`: checks `ARCHISO_MOUNTPOINT.is_mount()` to differentiate ArchISO installer context vs host mode.
- `generate_password(length=64) -> str`: cryptographically random string from `string.printable` via `secrets.choice`.
- `format_cols(items, header=None) -> str`: chooses 1-4 columns by list size and delegates to `as_columns`.

## Dependencies
- Standard library: `secrets`, `string`, `datetime` (`UTC`, `datetime`).
- Internal imports:
  - `archinstall.lib.pathnames.ARCHISO_MOUNTPOINT`
  - `archinstall.lib.utils.format.as_columns`

## Integration role
- Used as convenience glue in installer flows where environment checks and user-facing list formatting are frequent.
- `running_from_iso` is operationally important for behavior branching between live ISO and installed-host contexts.

## Risks
- `generate_password` includes whitespace/control characters from `string.printable`, which can be problematic in shells, config files, or copy/paste workflows.
- Timestamp is UTC-only; callers must convert if local-time display is needed.
- `format_cols` strips each output line, which removes trailing padding and may affect strict fixed-width expectations.

## Study notes
- Utility layer is concise and composable.
- Password-character policy should be validated against downstream consumers that may reject whitespace.
