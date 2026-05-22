# Research: `sources/arch-packaging/pacman/test/pacman/tests/source_date_epoch_install.py`

## Purpose
Pacman test scenario `source_date_epoch_install.py` validating `source` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `pkg1`
- Key local symbols: `p`
- Harness APIs used: `self.addpkg()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `source` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `2`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_INSTALLDATE=pkg1|1662046009"`
