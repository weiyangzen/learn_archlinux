# Research: `sources/arch-packaging/pacman/test/pacman/tests/remove-optdepend-of-installed-package.py`

## Purpose
Pacman test scenario `remove-optdepend-of-installed-package.py` validating `remove` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `dep`, `pkg`
- Key local symbols: `p1`, `p2`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Combines local DB fixtures with transaction planner behavior for removal/upgrade edge cases.

## Integration Role
Part of the `remove` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `4`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"!PKG_EXIST=%s" % p1.name`, `"PKG_EXIST=%s" % p2.name` ...
