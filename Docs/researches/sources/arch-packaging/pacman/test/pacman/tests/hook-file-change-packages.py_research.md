# Research: `sources/arch-packaging/pacman/test/pacman/tests/hook-file-change-packages.py`

## Purpose
Pacman test scenario `hook-file-change-packages.py` validating `hook` behavior in the harness.

## Important Symbols/Config
- Package fixtures: `foo`, `bar`
- Key local symbols: `lp`, `sp1`, `sp2`
- Harness APIs used: `self.add_script()`, `self.add_hook()`, `self.addpkg2db()`, `self.addrule()`

## Dependencies
- Depends on pacman test harness globals (`self`, `pmpkg`) provided by `test/pacman` runner.
- Relies on rule engine assertions via `self.addrule(...)` to validate expected transaction outcomes.
- Exercises hook parser/executor paths, so behavior is coupled to libalpm hook semantics.

## Integration Role
Part of the `hook` regression cluster in `sources/arch-packaging/pacman/test/pacman/tests`; it contributes a narrowly-scoped scenario to guard pacman/libalpm behavior against regressions.

## Risks
- Assertion set size is `4`; missing complementary negative checks could hide partial regressions.
- No explicit `self.args` found; behavior may depend on harness defaults and be less self-documenting.

## Study Notes
- Primary checks include: `"PACMAN_RETCODE=0"`, `"PKG_VERSION=foo|1-2"`, `"PKG_VERSION=bar|1-2"` ...
