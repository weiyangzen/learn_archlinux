# Research: `sources/arch-packaging/pacman/test/pacman/tests/ignore002.py`

## Purpose
Pacman test scenario `ignore002.py` validating `ignore` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `package1`, `package2`, `package3`, `package4`
- Key local symbols: `package1`, `package2`, `package3`, `package4`, `package2up`, `package3up`, `package4up`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `ignore` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `5`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=1"`, `"PKG_VERSION=package1|1.0-1"`, `"PKG_VERSION=package2|1.0-1"` ...
