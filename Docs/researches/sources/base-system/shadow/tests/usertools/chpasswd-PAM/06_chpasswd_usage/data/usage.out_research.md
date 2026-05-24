# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/06_chpasswd_usage/data/usage.out

Source group: `group-007581-f53c2d262551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/06_chpasswd_usage/data/usage.out`

**Purpose**
- Captures expected `chpasswd` CLI help/usage text for the `shadow` test case `06_chpasswd_usage`.
- Acts as a golden output fixture to verify user-facing usage formatting and option listing.

**Important Symbols / Configuration**
- Command synopsis: `Usage: chpasswd [options]`.
- Documented options:
  - `-c, --crypt-method METHOD` with allowed values: `NONE`, `DES`, `MD5`, `SHA256`, `SHA512`.
  - `-e, --encrypted` for pre-encrypted input passwords.
  - `-h, --help` for help output.
  - `-R, --root CHROOT_DIR` for chroot target.
  - `-s, --sha-rounds` for SHA* round count.
- Formatting details (line breaks/indentation) are part of expected output fidelity in tests.

**Dependencies**
- Indirectly depends on `chpasswd` binary behavior and its argument parser/help generator.
- Depends on the test harness comparing actual stdout/stderr against this fixture file.

**Integration Role**
- Used by the PAM-related usertools test suite as a reference output artifact.
- Helps detect regressions in CLI contract, option exposure, and help text consistency across builds/patches.

**Risks**
- Fragile to intentional help-text changes (wording, spacing, wrapping), causing test failures even when runtime behavior is correct.
- Potential mismatch if crypt methods/options evolve without synchronized fixture updates.

**Study Notes**
- Treat this as a contract test for CLI UX, not functional password-changing behavior.
- When modifying `chpasswd` options/help text, update this fixture and related expected outputs in the same change.
- Pay attention to wrapping of `--sha-rounds` description, since multi-line formatting is explicitly encoded here.

