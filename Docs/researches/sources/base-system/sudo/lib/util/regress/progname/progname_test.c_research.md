# Research: sources/base-system/sudo/lib/util/regress/progname/progname_test.c

Source group: `group-008294-9780376cfe13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/sudo/lib/util/regress/progname/progname_test.c`

**Purpose**
- Regression test for sudo util program-name handling.
- Verifies that `getprogname()` returns the initialized executable base name (not full path), with a note about possible symlink edge cases on some systems (e.g., AIX).

**Important symbols / configuration**
- `main(int argc, char *argv[])`: test entrypoint.
- `sudo_basename(argv[0])`: derives basename used as expected program name.
- `initprogname(progbase)`: initializes internal program name state.
- `getprogname()`: queried and compared against expected `progbase`.
- `getopt(argc, argv, "v")`: accepts only `-v` (ignored); anything else prints usage and fails.
- `sudo_dso_public`: export visibility macro on `main`.
- Includes `<config.h>`, indicating build-time feature/config control from autotools-style config.

**Dependencies**
- Standard C/POSIX: `stdio.h`, `stdlib.h`, `string.h`, `unistd.h`.
- Sudo-specific headers: `sudo_compat.h`, `sudo_util.h`.
- Runtime dependency on libc `getopt`, `strcmp`, and sudo utility functions.

**Integration role**
- Lives under `lib/util/regress/...`, so it is part of sudo’s regression test suite for low-level utility behavior.
- Acts as a guard against platform-specific regressions in program-name resolution and initialization.

**Risks / edge cases**
- Behavior depends on `argv[0]` content (can be unusual in some launch contexts).
- Symlink/program-invocation differences on certain OSes may affect expected value (explicitly acknowledged in comment).
- Test only checks equality after `initprogname`; it does not validate broader lifecycle or multi-call behavior.

**Study notes**
- Minimal, focused test: initialize once, parse args, assert exact string match.
- Useful companion target when studying sudo’s internal program identity plumbing (`initprogname`/`getprogname`) and portability assumptions.

