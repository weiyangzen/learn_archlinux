# Research: `sources/arch-packaging/pacman/test/pacman/tests/upgrade078.py`

## Purpose
Pacman test scenario `upgrade078.py` validating `upgrade` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `perl`, `glibc`, `curl`, `expat`, `git`
- Key local symbols: `perl_lpkg`, `glibc_lpkg`, `curl_lpkg`, `expat_lpkg`, `perl_sync`, `glibc_sync`, `curl_sync`, `expat_sync`, `p`
- Harness APIs used: `self.addpkg2db()`, `self.addpkg()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Combines local DB fixtures with transaction planner behavior for removal/upgrade edge cases.

## Integration Role
Part of the `upgrade` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `11`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_DEPENDS=git|curl"`, `"PKG_DEPENDS=git|expat"` ...
