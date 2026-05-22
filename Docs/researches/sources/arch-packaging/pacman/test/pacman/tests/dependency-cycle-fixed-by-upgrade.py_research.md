# Research: `sources/arch-packaging/pacman/test/pacman/tests/dependency-cycle-fixed-by-upgrade.py`

## Purpose
Pacman test scenario `dependency-cycle-fixed-by-upgrade.py` validating `dependency` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `pkg1`, `pkg2`, `pkg3`
- Key local symbols: `lp1`, `lp2`, `lp3`, `sp1`, `sp2`, `sp3`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Combines local DB fixtures with transaction planner behavior for removal/upgrade edge cases.

## Integration Role
Part of the `dependency` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `5`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_VERSION=pkg1|1-2"`, `"PKG_VERSION=pkg2|1-2"` ...
