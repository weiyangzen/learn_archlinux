# Research: sources/arch-packaging/pacman/test/pacman/tap.py

## Purpose
Minimal TAP emitter used by pactest and Meson TAP protocol integration.

## Important symbols/config
- Global state: `todo`, `count`, `level`, `failed`.
- Output primitives: `plan()`, `ok()`, `diag()`, `bail()`, `skip_all()`.
- `subtest(func, description)`:
  - creates nested TAP context via indentation and `#` leader.
  - restores outer counters/state after subtest execution.

## Dependencies
- No external imports.

## Integration role
- Provides stable TAP formatting for both direct CLI runs and Meson test harness consumption.

## Risks
- Module-level mutable globals mean non-thread-safe shared state.
- Simple newline escaping and global counters are adequate for this harness but not a full TAP framework.

## Study notes
- Meson workaround in `pmenv` toggles TODO usage depending on `RUNNING_UNDER_MESON`.
