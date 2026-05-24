# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/07_chpasswd_usage_bad_option/data/usage.out

Source group: `group-007585-7d073d795790`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/07_chpasswd_usage_bad_option/data/usage.out`

**Purpose**
- Golden-output fixture for a `shadow` test case validating `chpasswd` behavior when passed an invalid CLI flag (`--foo`).
- Confirms both the error line and the full usage/help text formatting.

**Important symbols / configuration captured**
- Error string: `chpasswd: unrecognized option '--foo'`
- Usage header: `Usage: chpasswd [options]`
- Documented options in this snapshot:
  - `-c, --crypt-method METHOD` with allowed values `NONE DES MD5 SHA256 SHA512`
  - `-e, --encrypted`
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
  - `-s, --sha-rounds` (for SHA* crypt algorithms)

**Dependencies**
- Implicit dependency on `chpasswd` option parser and help generator output.
- Test harness likely performs exact or near-exact stdout/stderr comparison against this file.
- Indirect dependency on PAM-enabled build/test variant (`chpasswd-PAM` path context).

**Integration role**
- Serves as expected output data for test `07_chpasswd_usage_bad_option`.
- Helps guard CLI UX stability and detect regressions in error handling/help text.

**Risks**
- Brittle to benign text changes (spacing, wrapping, punctuation, option ordering).
- May fail across versions/locales if help output is translated or updated.
- Security-policy or feature changes to accepted crypt methods would require fixture updates.

**Study notes**
- Useful for mapping historical `chpasswd` CLI contract in this test target.
- If tests fail here, compare exact whitespace/line breaks and stderr-vs-stdout behavior before assuming functional breakage.

