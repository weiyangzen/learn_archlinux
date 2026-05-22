# Research: `sources/arch-packaging/pacman/test/pacman/tests/replace110.py`

## Purpose
Pacman test scenario `replace110.py` validating `replace` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `dummy`, `replacement`
- Key local symbols: `lp`, `sp`
- Harness APIs used: `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `replace` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `7`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"!PKG_EXIST=dummy"`, `"PKG_EXIST=replacement"`, `"FILE_EXIST=etc/dummy.conf"` ...
