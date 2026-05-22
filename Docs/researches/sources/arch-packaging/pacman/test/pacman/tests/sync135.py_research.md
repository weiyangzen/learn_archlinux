# Research: `sources/arch-packaging/pacman/test/pacman/tests/sync135.py`

## Purpose
Pacman test scenario `sync135.py` validating `sync` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `pkg2`, `pkg3`, `pkg4`, `pkg5`, `pkg1`, `pkg0`
- Key local symbols: `sp1`, `sp2`, `sp3`, `sp4`, `lp1`, `lp2`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Uses simulated sync database state (`self.addpkg2db("sync", ...)`) to model repository operations.

## Integration Role
Part of the `sync` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `3`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"!PKG_EXIST=%s" % p.name`, `"PKG_EXIST=%s" % p.name`
