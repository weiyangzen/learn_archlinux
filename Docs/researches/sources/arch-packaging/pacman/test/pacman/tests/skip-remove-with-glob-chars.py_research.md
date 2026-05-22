# Research: `sources/arch-packaging/pacman/test/pacman/tests/skip-remove-with-glob-chars.py`

## Purpose
Pacman test scenario `skip-remove-with-glob-chars.py` validating `skip` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `foo`, `bar`
- Key local symbols: `lp`, `sp1`, `sp2`
- Harness APIs used: `self.addpkg2db()`, `self.addpkg()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Combines local DB fixtures with transaction planner behavior for removal/upgrade edge cases.

## Integration Role
Part of the `skip` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `4`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PKG_VERSION=foo|1.0-2"`, `"PKG_VERSION=bar|1.0-2"`, `"FILE_EXIST=foo/b*r"` ...
