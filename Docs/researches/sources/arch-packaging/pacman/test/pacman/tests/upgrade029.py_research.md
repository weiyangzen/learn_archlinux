# Research: `sources/arch-packaging/pacman/test/pacman/tests/upgrade029.py`

## Purpose
Pacman test scenario `upgrade029.py` validating `upgrade` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `dummy`, `dummy2`
- Key local symbols: `lp`, `lp2`, `p`
- Harness APIs used: `self.addpkg2db()`, `self.addpkg()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Combines local DB fixtures with transaction planner behavior for removal/upgrade edge cases.

## Integration Role
Part of the `upgrade` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `5`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=1"`, `"PKG_VERSION=dummy|1.0-1"`, `"!FILE_PACNEW=etc/dummy.conf"` ...
