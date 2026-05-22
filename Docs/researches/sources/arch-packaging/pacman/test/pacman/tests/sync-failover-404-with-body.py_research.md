# Research: `sources/arch-packaging/pacman/test/pacman/tests/sync-failover-404-with-body.py`

## Purpose
Pacman test scenario `sync-failover-404-with-body.py` validating `sync` behavior in the harness.

## Important Symbols/Config
- Key local symbols: `p1`, `url_broke`, `url_good`
- Harness APIs used: `self.require_capability()`, `self.addpkg2db()`, `self.add_simple_http_server()`, `self.addrule()`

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
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_EXIST=pkg"`
