# Research: sources/base-system/bash/support/checkbashisms

## Purpose
Perl lint utility (derived from Debian devscripts) that scans `/bin/sh` scripts for non-POSIX bashisms.

## Important symbols/config
- CLI:
  - `--help`, `--version`
  - `-n/--newline` toggles whether `echo -n` is flagged
- Exit status bitmask style:
  - `status |= 1` for bashism findings
  - `status |= 2` for processing/skipping warnings
- Detection logic:
  - Skips comments/heredoc content
  - Avoids checks inside nested shell `... sh -c ...`
  - Regex table `%bashisms` flags constructs like `function`, `select`, `source`, arrays, `${...:...}`, `echo -e`, `$RANDOM`, etc.

## Dependencies
- Perl runtime with regex support.
- Input scripts readable from filesystem.

## Integration role
Static quality gate for shell portability; likely used in packaging/QA to keep scripts compatible with strict POSIX shells.

## Risks
- Regex-based heuristics can generate false positives/false negatives.
- Shebang gate may skip scripts that are POSIX sh but nonstandard interpreter paths.
- Embedded command strings and advanced syntax can evade detection.

## Study notes
- Good quick checker, not a parser-level validator.
- Useful for auditing support scripts in this directory for dash portability.
