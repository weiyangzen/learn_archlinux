# Research: sources/base-system/shadow/tests/convtools/22_grpunconv_usage_option/data/usage.out

Source group: `group-005092-06a42f228f09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/convtools/22_grpunconv_usage_option/data/usage.out`

**Purpose**
- Golden-output fixture for a `shadow` test case validating `grpunconv` behavior on an invalid CLI option (`-Z`).
- Confirms the tool prints both an error line and canonical usage/help text.

**Important symbols / configuration**
- Error token under test: `invalid option -- 'Z'`.
- Command usage header: `Usage: grpunconv [options]`.
- Expected options listed:
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
- Implies argument parser is expected to expose exactly these documented flags in this scenario.

**Dependencies**
- Consumed by test harness in `tests/convtools/22_grpunconv_usage_option` (exact runner not shown in this chunk).
- Depends on stable stderr/stdout formatting from `grpunconv` and its option parser.

**Integration role**
- Acts as snapshot/expected output in regression testing.
- Guards CLI UX contract: invalid-option diagnostics + help text formatting/order.

**Risks**
- Brittle to harmless text changes (spacing, punctuation, option-description wording, locale differences).
- If option set evolves, this fixture may fail even when behavior is otherwise correct.
- Potential mismatch if output stream routing (stdout vs stderr) is asserted elsewhere.

**Study notes**
- Verify whether tests normalize locale (`LC_ALL=C`) to avoid translated output drift.
- Check sibling fixtures to see if usage text is shared or duplicated across tools.
- If maintaining tests, consider whether strict full-text match is intentional vs pattern-based matching.

