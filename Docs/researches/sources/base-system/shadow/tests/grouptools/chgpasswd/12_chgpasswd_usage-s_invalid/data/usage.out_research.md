# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/data/usage.out

Source group: `group-005690-7c4b12fbf7fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/12_chgpasswd_usage-s_invalid/data/usage.out`

**Purpose**
- Golden output fixture for a `shadow` test case validating `chgpasswd` behavior when `-s/--sha-rounds` receives a non-numeric value (`12foo`).
- Confirms both the specific error line and the full usage/help text emitted afterward.

**Important Symbols / Configuration**
- Error string under test: `chgpasswd: invalid numeric argument '12foo'`.
- Option contract documented in output:
  - `-c, --crypt-method METHOD` with allowed values: `NONE DES MD5 SHA256 SHA512`
  - `-e, --encrypted`
  - `-R, --root CHROOT_DIR`
  - `-s, --sha-rounds` (numeric SHA rounds expected)
  - `-h, --help`
- The test name (`12_chgpasswd_usage-s_invalid`) implies focus on invalid `-s` argument parsing.

**Dependencies**
- Depends on CLI parser behavior of `chgpasswd` from `shadow`.
- Depends on stable wording/formatting of usage output (including spacing/line breaks), since fixture appears exact-text based.

**Integration Role**
- Part of regression coverage for argument validation in group password tooling tests.
- Helps prevent silent acceptance of malformed SHA rounds or changes in error UX without intentional test updates.

**Risks**
- Brittle against benign copy/format changes in help text; can fail even when semantics are unchanged.
- Locale/i18n differences could break exact-match expectations if tests are not pinned to a fixed locale.
- Crypt-method list changes upstream would require fixture maintenance.

**Study Notes**
- Treat this as a snapshot assertion artifact, not source logic.
- When debugging failures, compare:
  1. first error line correctness,
  2. presence/order of options,
  3. wrapped line for `--sha-rounds` description formatting.

