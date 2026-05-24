# Research: sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/data/groupadd.err

Source group: `group-006061-585f86f91a98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupadd/13_groupadd_invalid_name/data/groupadd.err`

- **Purpose**: Golden stderr fixture for a `groupadd` negative test case (`invalid_name`). It captures the exact error text expected when attempting to create a group with an invalid name (`foo:bar`).
- **Important symbols/configuration**:
  - Literal message: `groupadd: 'foo:bar' is not a valid group name`
  - Encodes both invalid input and validation failure wording.
- **Dependencies**:
  - Consumed by the Shadow test harness for `groupadd` tests.
  - Depends on `groupadd` emitting matching stderr text (or harness rules allowing normalization).
- **Integration role**:
  - Acts as an assertion artifact: test passes when runtime stderr equals this file’s content.
  - Documents expected user-facing behavior for invalid group-name syntax.
- **Risks**:
  - **Brittle to wording/localization**: small upstream phrasing changes or i18n differences can fail test without behavior regression.
  - **Formatting sensitivity**: trailing newline/whitespace differences may cause false negatives depending on comparison mode.
- **Study notes**:
  - The invalid token includes `:`; this implies group-name parser rejects colon as a disallowed character.
  - Useful anchor when auditing validation-rule changes in `groupadd` or harmonizing error messages across tools.

