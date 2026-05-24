# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/data/usage.out

Source group: `group-005674-6568609e4725`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/06_chgpasswd_usage/data/usage.out`

### Purpose
Expected `--help`/usage text fixture for the `chgpasswd` utility in Shadow’s grouptools test suite.  
This file is likely used to assert CLI help output formatting and option surface.

### Important symbols / configuration captured
- Command synopsis: `chgpasswd [options]`
- Supported flags in this fixture:
  - `-c, --crypt-method METHOD` with allowed values: `NONE DES MD5 SHA256 SHA512`
  - `-e, --encrypted`
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
  - `-s, --sha-rounds` (for SHA* crypt algorithms)
- Includes wrapped line formatting for `--sha-rounds` description, which is often significant in golden-output tests.

### Dependencies
- Depends on `chgpasswd` binary behavior and its help text generator (likely from Shadow CLI option parsing layer).
- Test harness depends on this exact text (including spacing/newlines) as a golden file.

### Integration role
- Serves as a baseline artifact in `06_chgpasswd_usage` test case.
- Protects CLI contract/documentation consistency for scripts/users and packaging QA.
- Helps detect regressions when options are added/renamed or formatting changes.

### Risks
- High brittleness to harmless formatting changes (whitespace, wrapping, punctuation).
- Algorithm list may become stale if crypt backends/options evolve.
- Locale/output-environment differences could cause false failures if tests are not locale-pinned.

### Study notes
- Treat this as an interface snapshot, not implementation logic.
- When updating `chgpasswd` options, update this fixture and related assertions together.
- Verify whether matching is strict byte-for-byte or normalized; that determines maintenance burden.

