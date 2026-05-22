# Research: `sources/arch-packaging/pacman/test/pacman/tests/upgrade090.py`

## Purpose
Pacman test scenario `upgrade090.py` validating `upgrade` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `pkg1`, `pkg2`, `pkg3`, `dep`
- Key local symbols: `p1`, `p2`, `p3`, `sp`
- Harness APIs used: `self.addpkg()`, `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Combines local DB fixtures with transaction planner behavior for removal/upgrade edge cases.

## Integration Role
Part of the `upgrade` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `6`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_EXIST=%s" % p.name`, `"FILE_EXIST=%s" % f` ...
