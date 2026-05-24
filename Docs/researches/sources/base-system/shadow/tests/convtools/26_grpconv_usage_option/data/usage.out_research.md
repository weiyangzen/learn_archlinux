# Research: sources/base-system/shadow/tests/convtools/26_grpconv_usage_option/data/usage.out

Source group: `group-005104-196c43fce58e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/convtools/26_grpconv_usage_option/data/usage.out`

### Purpose
Golden/fixture output for a `shadow` test case validating `grpconv` behavior when passed an invalid option (`-Z`). It captures both the error line and the usage/help snippet expected from the tool.

### Important symbols / configuration
- Error text: `grpconv: invalid option -- 'Z'`
- Usage header: `Usage: grpconv [options]`
- Documented options in this fixture:
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
- Formatting is significant (line breaks, spacing, blank lines) because fixture-based tests typically compare output literally.

### Dependencies
- Runtime behavior of the `grpconv` binary from `shadow`.
- Test harness logic (outside this file) that feeds invalid args and matches against `usage.out`.
- Potentially shell/getopt error formatting conventions used by the compiled binary.

### Integration role
Part of `tests/convtools/26_grpconv_usage_option`; this file is the expected output artifact that verifies CLI UX and error handling for invalid options.

### Risks
- Fragile to upstream wording/format changes in `grpconv` help output.
- Locale/i18n differences could break strict text comparisons if not forced to C locale.
- Option list drift (new/removed options) will require fixture updates.

### Study notes
- This fixture indicates the test scope is output contract, not functional group conversion.
- Presence of `-R/--root` highlights chroot support as part of stable CLI surface for `grpconv`.

