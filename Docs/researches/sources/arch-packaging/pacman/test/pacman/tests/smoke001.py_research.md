# Research: `sources/arch-packaging/pacman/test/pacman/tests/smoke001.py`

## Purpose
Pacman test scenario `smoke001.py` validating `smoke` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `pkg1000`, `pkg%03d`
- Key local symbols: `p`, `pkglist`
- Harness APIs used: `self.addpkg2db()`, `self.addpkg()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `smoke` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `5`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_EXIST=pkg%03d" %i`, `"PKG_EXIST=pkg050"` ...
