# Research: sources/arch-packaging/pacman/test/pacman/pactest.py

## Purpose
CLI entrypoint for running one or more pacman integration tests using temporary isolated roots.

## Important symbols/config
- Classes:
  - `MultiWriter`: duplicates writes to multiple outputs.
  - `OutputSaver`: context manager duplicating stdout/stderr into temp file for `--review` mode.
- Parser (`create_parser`) options:
  - verbosity/debug: `-v`, `-d`
  - binary location: `-p/--pacman`, `--bindir`
  - capability gates: `--without-gpg`, `--without-curl`, `--without-nls`
  - runtime behavior: `--keep-root`, `--nolog`, `--gdb`, `--valgrind`, `--manual-confirm`
  - scriptlet/runtime plumbing: `--scriptlet-shell`, `--ldconfig`
  - inspection mode: `--review`, `--editor`
- Environment var integration:
  - initial options from `PACTEST_OPTS`
  - valgrind default from `PACTEST_VALGRIND`

## Dependencies
- Internal modules: `pmenv`, `tap`, `util`.
- Standard libs: `optparse`, `tempfile`, `glob`, `subprocess`, `shutil`.

## Integration role
- Constructs `pmenv.pmenv`, propagates parsed options into env config, loads requested testcase files, runs harness, optionally opens logs/tests in editor.

## Risks
- Uses legacy `optparse` and dual parse pattern via env var + CLI merge; subtle precedence issues are possible.
- Strictly removes temporary root unless `--keep-root`, which can hinder postmortem debugging if forgotten.

## Study notes
- `--review` is a practical debugging path: run tests then open captured output + test files + logs together.
