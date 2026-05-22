# Research: sources/arch-packaging/pacman/test/pacman/ldconfig.stub

## Purpose
Shell stub used inside generated chroot-like test root to fake `ldconfig` behavior.

## Important symbols/config
- Shebang: `/bin/sh`.
- Behavior: append literal line `ldconfig called` to `/etc/ld.so.cache`.

## Dependencies
- Depends on write access to `/etc/ld.so.cache` within test root environment.

## Integration role
- Copied by `pmtest.generate()` to configured ldconfig path so pacman scriptlets/hook flows can execute without real linker cache operations.

## Risks
- Semantics are intentionally unrealistic; tests must assert invocation side effects, not real ld cache correctness.

## Study notes
- Keeps tests deterministic and isolated from host linker state.
