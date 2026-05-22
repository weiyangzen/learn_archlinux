# Research: `sources/arch-packaging/pacman/test/pacman/tests/sync306.py`

## Purpose
Pacman test scenario `sync306.py` validating `sync` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `pacman`, `glibc`, `gcc-libs`, `curl`, `openssl`, `gcc`, `perl`, `db`
- Key local symbols: `sp`, `glibcdep`, `gcldep`, `curldep`, `openssldep`, `gccdep`, `perldep`, `dbdep`, `lp`, `lp2` ...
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
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_VERSION=pacman|4.0.1-2"`
