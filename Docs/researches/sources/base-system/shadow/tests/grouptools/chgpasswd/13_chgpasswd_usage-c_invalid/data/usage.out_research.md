# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/data/usage.out

Source group: `group-005694-258af6294001`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/13_chgpasswd_usage-c_invalid/data/usage.out`

**Purpose**
- Golden output fixture for a negative CLI test: `chgpasswd` invoked with invalid `-c/--crypt-method` value (`SHA513`).
- Verifies two behaviors together:
  1. Error message identifies unsupported method.
  2. Full usage/help text is shown after the error.

**Important symbols / configuration**
- Invalid input under test: `SHA513`.
- Accepted crypt methods enumerated in usage text: `NONE DES MD5 SHA256 SHA512`.
- Options documented in the expected output:
  - `-c, --crypt-method METHOD`
  - `-e, --encrypted`
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
  - `-s, --sha-rounds` (applies to `SHA*` algorithms)

**Dependencies**
- Depends on `chgpasswd` argument parsing and validation logic for crypt methods.
- Depends on help/usage text formatting from the built binary.
- Indirectly tied to whichever crypto backend/method list `shadow` exposes, but this fixture only checks CLI text contract.

**Integration role**
- Part of `shadow` grouptools test suite (`chgpasswd` usage-invalid-crypt-method case).
- Acts as regression protection for UX/CLI contract: invalid method handling and documented accepted values.

**Risks**
- Snapshot is text-fragile: small wording/spacing/wrapping changes can fail tests.
- Locale sensitivity risk if tests are not forced to C locale.
- Method-list drift risk: if supported methods evolve, fixture must be updated in lockstep.

**Study notes**
- This fixture confirms strict method-name validation (rejects near-miss `SHA513`).
- Useful anchor when auditing command-line compatibility across versions: expected error prefix + canonical options list.

