# Research: `sources/arch-packaging/pacman/test/pacman/tests/replace-and-upgrade-package.py`

## Purpose
Pacman test scenario `replace-and-upgrade-package.py` validating `replace` behavior in the harness.

## Important Symbols/Config
- Key local symbols: `sp1`, `sp2`, `sp3`, `lp`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Combines local DB fixtures with transaction planner behavior for removal/upgrade edge cases.

## Integration Role
Part of the `replace` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `5`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `'PACMAN_RETCODE=0'`, `'PKG_VERSION=foo1|1-2'`, `'PKG_VERSION=foo|2-1'` ...
