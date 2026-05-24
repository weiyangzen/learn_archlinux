# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/09_chpasswd_usage-e-c_exclusive/data/usage.out

Source group: `group-007589-9931ebd7f8f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/chpasswd-PAM/09_chpasswd_usage-e-c_exclusive/data/usage.out`

**Purpose**
- Golden output fixture for a `chpasswd` CLI test case validating that `-c` and `-e` cannot be used together.
- Captures both the specific error line and the standard usage/help text expected from the command.

**Important symbols / configuration**
- Error string under test: `chpasswd: the -c and -e flags are exclusive`
- Documented options in this fixture:
  - `-c, --crypt-method METHOD` with allowed values: `NONE DES MD5 SHA256 SHA512`
  - `-e, --encrypted`
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
  - `-s, --sha-rounds` for SHA* crypt algorithms
- The test likely depends on exact wording and formatting (line breaks/indentation) in this file.

**Dependencies**
- Runtime producer: `chpasswd` from the Shadow toolset.
- Test harness dependency: comparison logic that matches command output against this fixture.
- Context suggests PAM-related test grouping, though this fixture itself is plain CLI output text.

**Integration role**
- Serves as expected-output data for the `09_chpasswd_usage-e-c_exclusive` test scenario.
- Verifies argument-validation behavior and user-facing diagnostics for mutually exclusive flags.

**Risks**
- Brittle to upstream message/help-text changes (even minor wording or spacing updates can fail tests).
- If localization/i18n is introduced, fixed English fixture may stop matching.
- Option list drift (new/removed options) can make this fixture stale.

**Study notes**
- This file defines external contract behavior for invalid `-c` + `-e` usage.
- When modifying `chpasswd` help text or option parsing, update this fixture in lockstep with the behavior change.
- Prefer asserting key lines (error + usage header) if full-text matching causes excessive churn.

