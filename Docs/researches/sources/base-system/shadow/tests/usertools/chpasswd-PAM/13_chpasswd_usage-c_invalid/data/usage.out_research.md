# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/data/usage.out

Source group: `group-007601-04190a4bb460`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/data/usage.out`

**Purpose**
- Golden/expected CLI output for a negative test case: `chpasswd` invoked with invalid `-c/--crypt-method` value (`SHA513`).
- Verifies both error reporting and help/usage text formatting.

**Important symbols/configuration captured**
- Error line: `chpasswd: unsupported crypt method: SHA513`
- Usage header: `Usage: chpasswd [options]`
- Accepted crypt methods list (contract): `NONE DES MD5 SHA256 SHA512`
- Option surface documented in output:
  - `-c, --crypt-method METHOD`
  - `-e, --encrypted`
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
  - `-s, --sha-rounds` (for SHA* algorithms)

**Dependencies**
- Depends on `chpasswd` binary behavior and exact help/error text emitted by the Shadow usertools build.
- Test harness likely performs strict text comparison against this fixture.

**Integration role**
- Acts as regression guard for argument validation and user-facing diagnostics in the `chpasswd-PAM` test suite.
- Ensures invalid crypt method handling remains explicit and that supported methods list is exposed.

**Risks**
- High brittleness to wording/spacing/line-wrap changes in help output.
- If supported methods evolve, fixture can become stale and fail despite correct functionality.
- Locale/environment differences could affect output if not forced to a stable locale in tests.

**Study notes**
- This file encodes a user-visible interface contract, not algorithm behavior.
- Useful anchor when auditing CLI compatibility changes in `chpasswd` option parsing or help generation.

