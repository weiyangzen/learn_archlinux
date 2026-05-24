# Research: sources/base-system/shadow/tests/grouptools/gpasswd/63_gpasswd_usage_bad_option/data/usage.out

Source group: `group-005986-87254a26ab07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/63_gpasswd_usage_bad_option/data/usage.out`

**Purpose**
- Golden-output fixture for a `gpasswd` negative test case (`bad option`).
- Captures expected stderr/help text when `gpasswd` is invoked with an invalid option (`-Z`).

**Important symbols / configuration content**
- First diagnostic line: `gpasswd: invalid option -- 'Z'`.
- Usage line: `Usage: gpasswd [option] GROUP`.
- Enumerated supported options include `-a/-d/-h/-Q/-r/-R/-M/-A`.
- Behavioral constraint encoded in text: options cannot be combined except `-A` and `-M`.

**Dependencies**
- Depends on the exact CLI help/usage formatting emitted by the built `gpasswd` binary (including spacing, capitalization, punctuation, and option order).
- Test harness likely performs strict text comparison against this file.

**Integration role**
- Acts as expected output input data for test `63_gpasswd_usage_bad_option`.
- Verifies user-facing error handling and usage guidance for unsupported flags.
- Helps prevent regressions in command-line interface contract/documentation.

**Risks**
- Fragile against intentional help-text edits (wording, alignment, option ordering, line wrapping, locale changes).
- Potential false negatives if build/runtime environment changes output formatting.
- If options evolve in source but fixture is not updated, test drift occurs.

**Study notes**
- This file is documentation-as-contract for CLI behavior in tests.
- When modifying `gpasswd` options/help, update this fixture and related tests together.
- Confirm whether test suite enforces byte-for-byte equality or normalized matching; that determines how brittle this fixture is.

