# Research: sources/base-system/util-linux/tests/expected/partx/partx-image-atari-primary

Source group: `group-009363-5407a21280ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/tests/expected/partx/partx-add-all`
- **Purpose:** Golden output for a `partx` operation that adds all discoverable partitions.
- **Important symbols/config:** Exact line `partitions added` (newline-sensitive).
- **Dependencies:** `partx` message text stability; test harness diff/compare mode.
- **Integration role:** Validates success-path wording for bulk add.
- **Risks:** Any upstream wording/punctuation/localization change breaks test.
- **Study notes:** Confirms this case expects a human-readable status string, not tabular data.

## `sources/base-system/util-linux/tests/expected/partx/partx-add-existing`
- **Purpose:** Expected output when attempting to add partitions that are already present.
- **Important symbols/config:** Exact `partx: OK`.
- **Dependencies:** `partx` return-message convention for idempotent add.
- **Integration role:** Guards idempotency behavior and non-error reporting.
- **Risks:** Ambiguity between “already exists” vs success could change across versions.
- **Study notes:** Indicates test treats this scenario as successful no-op.

## `sources/base-system/util-linux/tests/expected/partx/partx-addpart`
- **Purpose:** Fixture for single-partition add (`addpart`) success.
- **Important symbols/config:** Exact output `OK`.
- **Dependencies:** Minimal CLI status output path in util-linux tests.
- **Integration role:** Ensures helper/alias command emits expected terse success token.
- **Risks:** Very brittle to extra logging or stderr/stdout routing changes.
- **Study notes:** Short token likely chosen to simplify parser assertions.

## `sources/base-system/util-linux/tests/expected/partx/partx-change-by-range`
- **Purpose:** Expected output for range-based change operation.
- **Important symbols/config:** Two ordered lines: `partitions deleted` then `partitions added`.
- **Dependencies:** Internal implementation order (delete then add).
- **Integration role:** Verifies transactional behavior sequencing in output.
- **Risks:** Reordering, merged messaging, or partial updates would fail diff.
- **Study notes:** Encodes semantics of “change” as remove+reinsert.

## `sources/base-system/util-linux/tests/expected/partx/partx-delete-all`
- **Purpose:** Golden result for deleting all partition mappings.
- **Important symbols/config:** Exact `partitions deleted`.
- **Dependencies:** `partx` bulk delete status message.
- **Integration role:** Checks delete-all success path.
- **Risks:** Message wording changes or pluralization tweaks.
- **Study notes:** Complements add-all symmetry.

## `sources/base-system/util-linux/tests/expected/partx/partx-delete-non-existent`
- **Purpose:** Expected output for deleting a non-existent mapping.
- **Important symbols/config:** Exact `partx: OK`.
- **Dependencies:** Idempotent delete behavior.
- **Integration role:** Confirms no-op delete is treated as success.
- **Risks:** Could regress to warning/error in future versions.
- **Study notes:** Mirrors add-existing no-op acceptance pattern.

## `sources/base-system/util-linux/tests/expected/partx/partx-delete-one`
- **Purpose:** Fixture for deleting one (last) partition entry.
- **Important symbols/config:** Exact `last partition removed`.
- **Dependencies:** Specific code path when map becomes empty.
- **Integration role:** Verifies specialized messaging for final-entry removal.
- **Risks:** Behavior may collapse to generic “partitions deleted.”
- **Study notes:** Useful sentinel for edge condition around count transitions.

## `sources/base-system/util-linux/tests/expected/partx/partx-delpart`
- **Purpose:** Expected success token for `delpart`.
- **Important symbols/config:** Exact `OK`.
- **Dependencies:** `delpart` command output contract.
- **Integration role:** Sanity check for low-level delete-partition helper.
- **Risks:** Non-deterministic extra output would break strict compare.
- **Study notes:** Parallel with `partx-addpart` minimalist output style.

## `sources/base-system/util-linux/tests/expected/partx/partx-detect-parts`
- **Purpose:** Golden table for partition detection output.
- **Important symbols/config:** Header `NR START END SECTORS SIZE NAME UUID`; 3 rows with starts/ends and DOS-style UUID suffixes; trailing `OK`.
- **Dependencies:** Column formatting, sector math, UUID rendering, fixed locale/units.
- **Integration role:** Validates discovery correctness and formatter stability.
- **Risks:** Width/alignment changes, SIZE rounding differences, locale drift.
- **Study notes:** Combines structured table validation with explicit success token.

## `sources/base-system/util-linux/tests/expected/partx/partx-image-atari-primary`
- **Purpose:** Expected parse result for Atari primary partition image.
- **Important symbols/config:** Single-row table; empty NAME/UUID fields.
- **Dependencies:** Atari label parser and common table formatter.
- **Integration role:** Confirms non-PC partition table support.
- **Risks:** Legacy format handling may regress silently without this fixture.
- **Study notes:** Demonstrates acceptable blank metadata columns.

## `sources/base-system/util-linux/tests/expected/partx/partx-image-atari-xgm`
- **Purpose:** Golden output for Atari XGM variant image.
- **Important symbols/config:** Two partitions, including tiny first partition (`4.5K`).
- **Dependencies:** Atari/XGM interpretation logic and size unit formatting.
- **Integration role:** Exercises multi-entry Atari edge layout.
- **Risks:** Small-size rounding/format may differ by implementation tweaks.
- **Study notes:** Good case for verifying non-aligned small partitions.

## `sources/base-system/util-linux/tests/expected/partx/partx-image-bsd`
- **Purpose:** Expected table for BSD disklabel parsing.
- **Important symbols/config:** Rows 1 and 2 with overlapping broader range context.
- **Dependencies:** BSD parser integration and output normalization.
- **Integration role:** Ensures BSD labels remain supported in `partx` detection.
- **Risks:** BSD handling often optional/less-used; prone to drift.
- **Study notes:** Empty NAME/UUID suggests metadata source limitations.

## `sources/base-system/util-linux/tests/expected/partx/partx-image-dasd-cdl`
- **Purpose:** Golden output for DASD CDL format image.
- **Important symbols/config:** Named partitions (`LINUX.V0X3726.PART0001/2`), blank UUID.
- **Dependencies:** DASD-specific parsers and EBCDIC/label decoding paths.
- **Integration role:** Validates IBM mainframe disk format compatibility.
- **Risks:** Platform-specific parsing bugs may appear only here.
- **Study notes:** NAME column becomes primary identity signal for this format.

## `sources/base-system/util-linux/tests/expected/partx/partx-image-dasd-ldl`
- **Purpose:** Expected output for DASD LDL format.
- **Important symbols/config:** Single very large partition (`6.9G`), empty NAME/UUID.
- **Dependencies:** DASD LDL interpretation and large-sector arithmetic.
- **Integration role:** Confirms alternate DASD scheme support.
- **Risks:** 64-bit math/formatting regressions would surface here.
- **Study notes:** Contrasts CDL by lacking explicit partition names.

## `sources/base-system/util-linux/tests/expected/partx/partx-image-dos+bsd`
- **Purpose:** Fixture for hybrid DOS plus BSD partition interpretation.
- **Important symbols/config:** DOS entries (`1`,`2`) with UUID suffixes and BSD logical entries (`5`,`6`) without UUID.
- **Dependencies:** Multi-label probing precedence and mixed-table merge logic.
- **Integration role:** Verifies coexistence handling and numbering consistency.
- **Risks:** Parser precedence changes can drop or duplicate subtable entries.
- **Study notes:** Strong integration test for layered partition schemes.

## `sources/base-system/util-linux/tests/expected/partx/partx-image-gpt`
- **Purpose:** Golden GPT parsing output.
- **Important symbols/config:** 5 entries, full GUID UUIDs, explicit names (`ThisIsName`, `ThisIsOtherName`, `primary`).
- **Dependencies:** GPT parser, UTF-16 name decode, GUID formatting.
- **Integration role:** Core validation for modern partition table support.
- **Risks:** Name decoding, GUID case/format, and alignment may change.
- **Study notes:** Best reference fixture for full metadata richness.

## `sources/base-system/util-linux/tests/expected/partx/partx-image-sgi`
- **Purpose:** Expected output for SGI label image.
- **Important symbols/config:** Partitions `1`,`2`,`9`,`11`; includes volume/header-like full-disk entries.
- **Dependencies:** SGI partition parser and special slot semantics.
- **Integration role:** Guards uncommon but supported UNIX disklabel format.
- **Risks:** Misinterpreting reserved entries can alter row set.
- **Study notes:** Presence of start `0` entries is format-specific and intentional.

## `sources/base-system/util-linux/tests/expected/partx/partx-image-sun`
- **Purpose:** Golden output for Sun disklabel image.
- **Important symbols/config:** Two contiguous partitions starting at sector `0`.
- **Dependencies:** Sun label parser and sector-to-size conversion logic.
- **Integration role:** Confirms Solaris/Sun-style compatibility path.
- **Risks:** Off-by-one boundary issues are likely failure mode.
- **Study notes:** Clean contiguous ranges make this a good arithmetic sanity case.

## `sources/base-system/util-linux/tests/expected/partx/partx-update-one`
- **Purpose:** Expected message for updating one partition mapping.
- **Important symbols/config:** Exact `partitions updated`.
- **Dependencies:** Update operation status text.
- **Integration role:** Verifies non-add/delete mutation reporting.
- **Risks:** Could be conflated with add/delete in refactors.
- **Study notes:** Completes CRUD-like status coverage across fixtures.

