# Research: sources/base-system/shadow/tests/failures/groupadd/04_groupadd_group_open_failure/data/groupadd.err

Source group: `group-005271-800e9aa54f0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupadd/04_groupadd_group_open_failure/data/groupadd.err`

- **Purpose**
  - Golden stderr fixture for a negative `groupadd` test case where opening `/etc/group` fails.
  - Verifies user-facing error reporting for file-open failure paths.

- **Important symbols / configuration**
  - `open FAILURE /etc/group 2 ...`: indicates a simulated `open()` failure on `/etc/group` with errno `2` (`ENOENT`).
  - `groupadd: cannot open /etc/group`: expected CLI error text produced by `groupadd`.

- **Dependencies**
  - Consumed by the shadow test harness for `tests/failures/groupadd/04_groupadd_group_open_failure`.
  - Implicitly depends on deterministic stderr matching (exact/near-exact string comparison).

- **Integration role**
  - Acts as expected output data against which actual `groupadd` stderr is compared when fault injection triggers group file open failure.
  - Helps guard regression in error handling and message formatting.

- **Risks / fragility**
  - Brittle to wording/punctuation/localization changes in `groupadd` output.
  - If errno mapping or injected failure format changes, fixture may fail without behavior regression.

- **Study notes**
  - Confirm whether tests require exact line equality or pattern matching.
  - Check related fixtures for consistent errno formatting (`2` vs symbolic name).
  - Validate locale assumptions (likely requires `C` locale for stable output).

