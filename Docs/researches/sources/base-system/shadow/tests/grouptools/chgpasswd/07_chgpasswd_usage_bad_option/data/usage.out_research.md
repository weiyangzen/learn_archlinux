# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/data/usage.out

Source group: `group-005678-95077f033bcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/07_chgpasswd_usage_bad_option/data/usage.out`

### Purpose
Golden-output fixture for a negative CLI test: when `chgpasswd` is called with an invalid option (`--foo`), it should print an error plus usage/help text.

### Important symbols / configuration captured
- Error line:
  - `chgpasswd: unrecognized option '--foo'`
- Usage header:
  - `Usage: chgpasswd [options]`
- Supported options documented in output:
  - `-c, --crypt-method METHOD` with allowed values `NONE DES MD5 SHA256 SHA512`
  - `-e, --encrypted`
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
  - `-s, --sha-rounds` (for SHA* crypt algorithms)

### Dependencies implied
- Depends on `chgpasswd` argument parsing behavior (likely getopt/long-option handling).
- Depends on stable help/usage formatting and wording in English for exact-text test comparison.

### Integration role
- Used by test case `07_chgpasswd_usage_bad_option` as expected stdout/stderr content.
- Acts as a contract for CLI UX: invalid option handling must include both a clear error and available options.

### Risks / fragility
- High brittleness to harmless text changes (spacing, wrapping, wording, option order).
- Potential locale sensitivity if test environment is not pinned to C/English locale.
- If new options are added to `chgpasswd`, this fixture can become stale and fail tests.

### Study notes
- This fixture validates user-facing diagnostics, not functional password update logic.
- The enumerated `--crypt-method` values provide a quick snapshot of accepted hashing modes at this test version.


