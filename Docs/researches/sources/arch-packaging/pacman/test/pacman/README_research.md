# Research: sources/arch-packaging/pacman/test/pacman/README

## Purpose
Primary user/developer guide for pactest: environment model, test DSL, package/database modeling, and rule assertions.

## Important symbols/config
- Environment layout under test root: `var/lib/pacman`, `etc/pacman.conf`, `var/cache/pkg`, `var/log/pactest.log`, `var/pub`, `tmp`.
- Test DSL primitives:
  - `self.args`, `self.option`, `self.filesystem`
  - package object `pmpkg(name, version)`
  - DB methods `addpkg2db`, `addpkg`
  - assertions via `addrule("KIND_CASE=...")`
- Rule families documented:
  - `PACMAN_*`, `PKG_*`, `FILE_*`.
- HTTP fixture helper documented: `add_simple_http_server(responses)` with fallback response key `""`.

## Dependencies
- Runtime assumptions listed: `fakeroot`, `fakechroot`.
- References pacman configuration semantics (`pacman.conf` options).

## Integration role
- Defines the contract between test case files in `tests/*.py` and harness internals in `pmtest.py`, `pmrule.py`, `pmpkg.py`, and `pmdb.py`.

## Risks
- Some examples use older package extension naming and caution that output matching (`PACMAN_OUTPUT`) is brittle.
- If README and implementation diverge, authors may write fragile tests (especially output-text checks).

## Study notes
- Best treated as DSL spec plus fixture cookbook.
- The modified-file marker (`*`) and symlink syntax (` -> `) are critical for realistic upgrade/conflict scenarios.
