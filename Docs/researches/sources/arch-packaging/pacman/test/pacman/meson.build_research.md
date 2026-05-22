# Research: sources/arch-packaging/pacman/test/pacman/meson.build

## Purpose
Meson test registration file for the pactest suite, enumerating all test scripts and execution policy.

## Important symbols/config
- `pacman_tests`: large ordered list of test scripts under `tests/`.
- `xfail_tests`: dictionary mapping script paths to expected-failure conditions.
- Per-test invocation args include:
  - `pactest.py`
  - `--scriptlet-shell` from Meson option
  - `--bindir` build root
  - `--ldconfig` from `LDCONFIG`
  - `--verbose`
- Conditional capability flags:
  - `--without-curl` if `HAVE_LIBCURL` missing
  - `--without-gpg` if `HAVE_LIBGPGME` missing
- Test declaration:
  - protocol `tap`
  - env `RUNNING_UNDER_MESON=1`
  - timeout `120`
  - `depends : [pacman_bin]`

## Dependencies
- Meson globals/vars: `cc`, `conf`, `PYTHON`, `pacman_bin`, `LDCONFIG`.
- Relies on TAP output from `pactest.py` and `tap.py`.

## Integration role
- Bridges build system and Python harness, controlling feature gating and expected failures in CI.

## Risks
- Manual list maintenance is error-prone (new tests can be omitted).
- Hardcoded xfail entries can hide regressions if not periodically revalidated.

## Study notes
- Meson-level expected-failure handling intentionally replaces in-band TAP TODO semantics when running under Meson.
