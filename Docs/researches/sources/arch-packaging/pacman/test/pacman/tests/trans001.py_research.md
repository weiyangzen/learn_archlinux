# Research: `sources/arch-packaging/pacman/test/pacman/tests/trans001.py`

## Purpose
Pacman test scenario `trans001.py` validating `trans` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `pkg1`, `pkg3`, `pkg2`
- Key local symbols: `sp`, `lp1`, `lp2`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `trans` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `4`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=1"`, `"!PKG_EXIST=pkg1"`, `"PKG_EXIST=pkg2"` ...
