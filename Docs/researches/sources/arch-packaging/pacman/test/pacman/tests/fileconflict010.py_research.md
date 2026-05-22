# Research: `sources/arch-packaging/pacman/test/pacman/tests/fileconflict010.py`

## Purpose
Pacman test scenario `fileconflict010.py` validating `fileconflict` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `pkg1`, `pkg2`
- Key local symbols: `lp1`, `lp2`, `p`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `fileconflict` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `4`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=1"`, `"PKG_VERSION=pkg1|1.0-1"`, `"PKG_VERSION=pkg2|1.0-1"` ...
