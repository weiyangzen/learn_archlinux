# Research: `sources/arch-packaging/pacman/test/pacman/tests/symlink010.py`

## Purpose
Pacman test scenario `symlink010.py` validating `symlink` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `dummy`
- Key local symbols: `lp`, `p`
- Harness APIs used: `self.addpkg2db()`, `self.addpkg()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `symlink` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `8`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=1"`, `"PKG_VERSION=dummy|1.0-1"`, `"FILE_EXIST=usr/bin/myprog"` ...
