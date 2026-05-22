# Research: `sources/arch-packaging/pacman/test/pacman/tests/sync600.py`

## Purpose
Pacman test scenario `sync600.py` validating `sync` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `spaces`, `unicodechars`
- Key local symbols: `p1`, `sp1`, `names`, `p2`, `sp2`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Uses simulated sync database state (`self.addpkg2db("sync", ...)`) to model repository operations.

## Integration Role
Part of the `sync` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `10`; missing complementary negative checks could hide partial regressions.
- Contains non-ASCII test data; locale/encoding mismatches can cause environment-sensitive failures.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_VERSION=%s|%s" % (sp1.name, sp1.version`, `"PKG_VERSION=%s|%s" % (sp2.name, sp2.version` ...
