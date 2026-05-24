# Research: sources/base-system/shadow/tests/split_groups/10_groupdel_no_split_group_already_split/data/groupdel.err

Source group: `group-006939-e4f6ad8101b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/split_groups/10_groupdel_no_split_group_already_split/data/groupdel.err`

**Purpose**
- This is an expected stderr fixture for a `shadow` test case.
- It validates `groupdel` behavior when the target group (`foo`) has multiple entries in `/etc/group` (already split/duplicated state).

**Important symbols / configuration**
- Group name under test: `foo`
- File path referenced by tool output: `/etc/group`
- Recovery tools named in output: `pwck`, `grpck`
- Expected failure line:
  - Duplicate-entry diagnostic
  - `groupdel: cannot remove entry 'foo' from /etc/group`

**Dependencies**
- Runtime behavior depends on `groupdel` from shadow-utils.
- Diagnostic wording is coupled to `groupdel`’s exact error messages.
- Test flow implicitly depends on malformed/duplicate group setup in test input data.

**Integration role**
- Acts as a golden output file used by the split-groups test harness (`10_groupdel_no_split_group_already_split`).
- Confirms that deletion is refused rather than silently modifying inconsistent group data.

**Risks**
- Brittle against upstream message-text changes (punctuation/wording can fail tests).
- Locale-sensitive execution could break matching if tests are not forced to `C` locale.
- If `groupdel` behavior changes to auto-repair or different diagnostics, this fixture becomes stale.

**Study notes**
- The fixture encodes a safety invariant: `groupdel` should not proceed when duplicate group-name entries exist.
- Mention of `pwck`/`grpck` indicates intended admin remediation path before retrying deletion.
- Useful for tracing split-group edge-case policy: detect inconsistency first, reject destructive action second.

