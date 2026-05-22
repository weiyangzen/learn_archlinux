# Research: `sources/arch-packaging/pacman/test/pacman/tests/ignore008.py`

## Purpose
Pacman test scenario `ignore008.py` validating `ignore` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `foopkg`, `barpkg`, `bazpkg`
- Key local symbols: `package1`, `package2`, `package3`, `package1up`, `package2up`, `package3up`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `ignore` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `4`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_VERSION=foopkg|1.0-1"`, `"PKG_VERSION=barpkg|2.0-1"` ...
