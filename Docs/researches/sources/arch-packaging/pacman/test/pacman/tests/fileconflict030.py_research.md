# Research: `sources/arch-packaging/pacman/test/pacman/tests/fileconflict030.py`

## Purpose
Pacman test scenario `fileconflict030.py` validating `fileconflict` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `foo`, `bar`
- Key local symbols: `lp1`, `sp1`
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
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_EXIST=bar"`, `"!PKG_EXIST=foo"` ...
