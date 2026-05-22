# Research: `sources/arch-packaging/pacman/test/pacman/tests/scriptlet002.py`

## Purpose
Pacman test scenario `scriptlet002.py` validating `scriptlet` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `dummy`
- Key local symbols: `p1`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `scriptlet` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `3`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"FILE_EXIST=pre_remove"`, `"FILE_EXIST=post_remove"`
