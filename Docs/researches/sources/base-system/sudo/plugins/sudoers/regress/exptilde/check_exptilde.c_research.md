# Research: sources/base-system/sudo/plugins/sudoers/regress/exptilde/check_exptilde.c

Source group: `group-008371-90d88642f0a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/sudo/plugins/sudoers/regress/exptilde/check_exptilde.c`

### Purpose
Regression test driver for `expand_tilde()` in sudoers code. It validates success/failure behavior and exact expanded path output for several tilde forms (`~`, `~user`, `~/path`, invalid non-tilde input).

### Important symbols and configuration
- `struct test_data { input, output, user, result }` and `test_data[]`:
  Encodes expected expansion outcomes.
- `main()`:
  - Parses `-v` (accepted but ignored).
  - Initializes program name via `initprogname()`.
  - Primes passwd cache with synthetic users using:
    - `sudo_mkpwent("root", ..., "/")`
    - `sudo_mkpwent("millert", ..., "/home/millert")`
  - Iterates tests:
    - duplicates input with `strdup`
    - calls `expand_tilde(&path, td->user)`
    - checks boolean result and expected expanded string
    - reports mismatches with `sudo_warnx`
  - Prints summary and returns error count.
- `#define SUDO_ERROR_WRAP 0`:
  Disables error-wrapper behavior for this test build context.
- `#include <def_data.c>`:
  Pulls sudoers defaults/config data into this test translation unit.

### Dependencies
- Internal sudo/sudoers APIs:
  - `expand_tilde`, `sudo_mkpwent`, `sudo_pw_delref`
  - `initprogname`, `getprogname`
  - `sudo_fatalx`, `sudo_fatal`, `sudo_warnx`
- Standard C/POSIX headers: `stdio.h`, `stdlib.h`, `string.h`, `unistd.h`, etc.

### Integration role
Part of sudoers regression suite (`regress/exptilde`). It provides deterministic coverage of tilde expansion logic independent of host `/etc/passwd` by injecting controlled passwd entries.

### Risks / limitations
- Narrow fixture coverage (only `root` and `millert`; small set of path patterns).
- Depends on internal passwd-cache behavior and helper functions; changes there may affect test assumptions.
- Uses hardcoded expected homes (`/`, `/home/millert`), so behavior tied to fixture setup rather than broader NSS/system resolution cases.

### Study notes
- Key behavior under test: `expand_tilde` mutates `char **path` in place and returns success/failure separately.
- Good reference for how sudoers tests isolate identity/home lookup via `sudo_mkpwent` instead of system accounts.
- Exit code equals number of failures, making it CI-friendly for aggregation.

