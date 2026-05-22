# Research: `sources/arch-packaging/pacman/test/pacman/tests/clean005.py`

## Purpose
Pacman test scenario `clean005.py` validating `clean` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `dummy`, `bar`, `baz`, `foo`
- Key local symbols: `sp`, `lp`, `op`
- Harness APIs used: `self.addpkg2db()`, `self.addpkg()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `clean` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `6`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"!CACHE_EXISTS=dummy|2.0-1"`, `"CACHE_EXISTS=dummy|1.0-1"` ...
