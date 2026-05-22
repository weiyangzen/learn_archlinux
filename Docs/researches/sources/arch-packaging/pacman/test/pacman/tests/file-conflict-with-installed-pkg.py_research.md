# Research: `sources/arch-packaging/pacman/test/pacman/tests/file-conflict-with-installed-pkg.py`

## Purpose
Pacman test scenario `file-conflict-with-installed-pkg.py` validating `file` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `foobar`, `pkg1`
- Key local symbols: `lp`, `p1`
- Harness APIs used: `self.addpkg2db()`, `self.addpkg()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `file` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `5`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"!PACMAN_RETCODE=0"`, `"PKG_EXIST=foobar"`, `"!PKG_EXIST=pkg1"` ...
