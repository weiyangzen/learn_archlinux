# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/09_chgpasswd_usage-e-c_exclusive/data/usage.out

Source group: `group-005682-2a034b5c5f03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/09_chgpasswd_usage-e-c_exclusive/data/usage.out`

**Purpose**
- Captures expected CLI output for a `chgpasswd` test case validating that `-c` (`--crypt-method`) and `-e` (`--encrypted`) cannot be used together.
- Functions as a golden output fixture for usage/error-message behavior.

**Important symbols / configuration**
- Error line: `chgpasswd: the -c and -e flags are exclusive`
- Usage header: `Usage: chgpasswd [options]`
- Documented options:
  - `-c, --crypt-method METHOD` with allowed values: `NONE DES MD5 SHA256 SHA512`
  - `-e, --encrypted`
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
  - `-s, --sha-rounds` (for SHA* crypt algorithms)

**Dependencies**
- Depends on `chgpasswd` binary behavior and its option parser/help text formatting.
- Indirectly tied to crypt backend capabilities and shadow toolchain option set.

**Integration role**
- Likely compared byte/line-wise by the surrounding test harness in `09_chgpasswd_usage-e-c_exclusive`.
- Serves regression coverage for:
  - mutual-exclusion validation
  - stable user-facing diagnostics and usage text.

**Risks**
- Brittle against harmless wording/formatting changes (spacing, wrapping, punctuation, option order).
- May fail across versions/build configs if supported crypt methods or help text differ.
- Locale differences could break matching if tests are not forced to a fixed locale.

**Study notes**
- This fixture indicates test intent is UX/CLI contract, not password-changing logic.
- When modifying `chgpasswd` CLI parsing or help generation, update this fixture and sibling usage fixtures together.
- Check whether test harness expects exact match vs substring match; exact match increases maintenance cost.

