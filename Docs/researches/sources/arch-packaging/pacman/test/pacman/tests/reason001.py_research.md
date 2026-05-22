# Research: `sources/arch-packaging/pacman/test/pacman/tests/reason001.py`

## Purpose
Pacman test scenario `reason001.py` validating `reason` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `libfoo-ng`, `libfoo`
- Key local symbols: `sp`, `lp`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `reason` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `4`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"!PKG_EXIST=libfoo"`, `"PKG_EXIST=libfoo-ng"` ...
