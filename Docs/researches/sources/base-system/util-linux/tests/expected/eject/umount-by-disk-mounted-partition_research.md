# Research: sources/base-system/util-linux/tests/expected/eject/umount-by-disk-mounted-partition

Source group: `group-009318-507d64cd2495`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/eject/umount-by-disk`
- **Purpose:** Golden expected output for an `eject` test case covering unmount by whole disk target.
- **Important symbols/config:** Exact expected text is a single line: `Success`.
- **Dependencies:** Relies on the test harness comparing runtime stdout/stderr against this fixture exactly.
- **Integration role:** Acts as the pass-condition oracle for this specific test scenario in util-linux test suites.
- **Risks:** Extremely strict fixtures can fail on harmless output drift (extra lines/whitespace/localization).
- **Study notes:** This file encodes only final status, not setup steps.

### `sources/base-system/util-linux/tests/expected/eject/umount-by-disk-mounted`
- **Purpose:** Expected output for unmount-by-disk when the disk is already mounted.
- **Important symbols/config:** Single expected line: `Success`.
- **Dependencies:** Test runner must normalize/compare output consistently (line endings, trailing newline).
- **Integration role:** Verifies mounted-state handling still yields successful completion in this scenario.
- **Risks:** No intermediate markers, so failures may be hard to localize (setup vs action vs cleanup).
- **Study notes:** Same minimalist success contract as sibling fixture, suggesting scenario distinction is in test script logic, not output detail.

### `sources/base-system/util-linux/tests/expected/eject/umount-by-disk-mounted-partition`
- **Purpose:** Expected output for disk-target unmount behavior when partitions are involved and mounted.
- **Important symbols/config:** Two expected lines in order: `Create partitions`, then `Success`.
- **Dependencies:** Upstream test likely emits setup phase marker before action result; order is significant.
- **Integration role:** Confirms partition-creation/setup branch executes and ends in successful unmount/eject flow.
- **Risks:** Any changed setup messaging will break fixture even if behavior remains correct.
- **Study notes:** Presence of `Create partitions` indicates this case validates both preparatory path and final success.

### `sources/base-system/util-linux/tests/expected/eject/umount-by-partition`
- **Purpose:** Expected output for unmount by partition target (not whole disk).
- **Important symbols/config:** Expected lines: `Create partitions` + `Success`.
- **Dependencies:** Depends on partition-capable test environment and matching scripted output markers.
- **Integration role:** Serves as correctness oracle for partition-oriented unmount path.
- **Risks:** Fixture does not capture partition identifiers/counts, so it cannot assert deeper partition semantics.
- **Study notes:** Similar output pattern to mounted-partition variants implies shared setup routine.

### `sources/base-system/util-linux/tests/expected/eject/umount-by-partition-mounted`
- **Purpose:** Expected output for unmount-by-partition when target partition is mounted.
- **Important symbols/config:** Expected sequence: `Create partitions`, then `Success`.
- **Dependencies:** Requires mount-state setup in test logic plus stable marker text.
- **Integration role:** Validates mounted partition path reaches successful completion.
- **Risks:** Output-only assertion may miss partial regressions if command succeeds but performs incorrect intermediate operations.
- **Study notes:** Consistency across partition fixtures suggests a common harness step and a binary success criterion.

