# Research: `sources/arch-packaging/pacman/test/pacman/tests/upgrade-download-with-xfercommand.py`

## Purpose
Pacman test scenario `upgrade-download-with-xfercommand.py` validating `upgrade` behavior in the harness.

## Important Symbols/Config
- Key local symbols: `p1`, `p2`, `url`
- Harness APIs used: `self.addpkg()`, `self.add_simple_http_server()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Combines local DB fixtures with transaction planner behavior for removal/upgrade edge cases.

## Integration Role
Part of the `upgrade` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `5`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_EXIST=pkg1"`, `"PKG_EXIST=pkg2"` ...
