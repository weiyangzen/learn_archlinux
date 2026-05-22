# Research: `sources/arch-packaging/pacman/test/pacman/tests/sync-sysupgrade-print-replaced-packages.py`

## Purpose
Pacman test scenario `sync-sysupgrade-print-replaced-packages.py` validating `sync` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `a`, `b`
- Key local symbols: `lp`, `sp`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Uses simulated sync database state (`self.addpkg2db("sync", ...)`) to model repository operations.

## Integration Role
Part of the `sync` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `2`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PACMAN_OUTPUT=%s-%s" % (sp.name, sp.version`
