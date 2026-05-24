# Research: sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/data/usage.out

Source group: `group-007984-4fcda3e5257e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/userdel/02_userdel_usage_invalid_option/data/usage.out`

### Purpose
Golden-output fixture for a `shadow` test case validating `userdel` behavior when passed an invalid long option (`--foo`). It captures both the error line and the expected usage/help text format.

### Important symbols/configuration
- Error string: `userdel: unrecognized option '--foo'`
- Usage header: `Usage: userdel [options] LOGIN`
- Documented options in this fixture:
  - `-f, --force`
  - `-h, --help`
  - `-r, --remove`
  - `-R, --root CHROOT_DIR`
  - `-Z, --selinux-user`
- Formatting matters (line breaks/indentation), since this is likely compared byte-for-byte or line-for-line in tests.

### Dependencies
- Indirect dependency on `userdel` CLI output implementation in `shadow`.
- Depends on test harness comparison logic (likely diff against this file).
- Environment-sensitive feature mention: SELinux option appears in expected output, implying build/runtime expectations around SELinux-enabled usage text.

### Integration role
- Acts as expected output for `tests/usertools/userdel/02_userdel_usage_invalid_option`.
- Verifies user-facing UX contract for invalid-option handling and help text stability.
- Helps catch regressions in argument parsing, option table generation, or output formatting.

### Risks
- Brittle to harmless wording/whitespace changes in upstream `userdel` help output.
- Potential cross-build variance (e.g., SELinux-related option presence) can cause false negatives if test matrix includes differing feature flags.
- Localization risk if tests run under non-C locale and output is translated.

### Study notes
- Treat this as a compatibility snapshot, not functional logic.
- When failures occur, first check whether behavior changed or only presentation changed.
- For robust portability, ensure test execution pins locale (typically `LC_ALL=C`) and aligns with expected build options.

