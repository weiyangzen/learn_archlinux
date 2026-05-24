# Research: sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/data/groupdel.err

Source group: `group-006160-68db17fe4a26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/groupdel/11_groupdel_invalid_option/data/groupdel.err`

### Purpose
Golden stderr fixture for a `groupdel` negative test case where an unsupported option (`-Z`) is passed. It defines the exact expected CLI error/help output.

### Important symbols/configuration
- Error line: `groupdel: invalid option -- 'Z'`
- Usage line: `Usage: groupdel [options] GROUP`
- Option list shown in help:
  - `-h, --help`
  - `-R, --root CHROOT_DIR`

### Dependencies
- Depends on `groupdel` argument parsing behavior (likely getopt-style invalid-option handling).
- Depends on the tool’s generated usage/help text format.
- Test harness likely compares captured stderr against this file verbatim.

### Integration role
- Part of `shadow` grouptools tests, specifically `groupdel` invalid-option scenario (`11_groupdel_invalid_option`).
- Acts as a regression guard for CLI UX and error reporting consistency.

### Risks
- Brittle to harmless upstream wording/formatting changes (spacing, punctuation, capitalization).
- Locale-sensitive output could break strict comparisons if tests run outside expected locale.
- Help text changes (new options/order) will require fixture updates.

### Study notes
- Treat as an output contract file, not executable logic.
- When reviewing related failures, compare parser behavior and usage rendering first.
- Cross-check neighboring test fixtures to confirm shared conventions (newline, indentation, option ordering).

