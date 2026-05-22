# Research: `sources/arch-packaging/pacman/test/pacman/tests/cache-server-basic.py`

## Purpose
Pacman test scenario `cache-server-basic.py` validating `cache` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `pkg{}`
- Key local symbols: `pkgs`, `p404`, `cache_url`, `normal_url`
- Harness APIs used: `self.require_capability()`, `self.addpkg2db()`, `self.add_simple_http_server()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.

## Integration Role
Part of the `cache` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `8`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PACMAN_OUTPUT={}".format(normal_url.replace("http://", ""`, `"!PACMAN_OUTPUT={}".format(cache_url.replace("http://", ""` ...
