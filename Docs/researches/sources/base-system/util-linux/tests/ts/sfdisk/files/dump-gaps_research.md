# Research: sources/base-system/util-linux/tests/ts/sfdisk/files/dump-gaps

Source group: `group-009496-6c99a483466c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/util-linux/tests/ts/sfdisk/files/dump-gaps`

**Purpose**
- Static test fixture representing an `sfdisk`-style partition table dump for `/dev/sdc` with non-contiguous used partitions (a gap exists before `sdc3`).

**Important symbols/configuration**
- Header metadata:
  - `# partition table of /dev/sdc`
  - `unit: sectors`
- Partition rows in legacy dump syntax:
  - `/dev/sdc1`: `start=2048`, `size=49999`, `Id=83`, `bootable`
  - `/dev/sdc2`: zeroed placeholder (`start=0,size=0,Id=0`)
  - `/dev/sdc3`: `start=52048`, `size=49999`, `Id=83`
  - `/dev/sdc4`: zeroed placeholder
- `Id=83` indicates Linux partition type in MBR-style notation.

**Dependencies**
- Consumed by `util-linux` test scripts under `tests/ts/sfdisk` as expected input/output text.
- Depends on parser/comparison logic that is sensitive to this exact line-oriented format.

**Integration role**
- Baseline fixture for cases validating dump/read behavior when partition slots are sparse and a gap is present between active partitions.

**Risks**
- Brittle to formatting changes (spacing, commas, field order).
- Hard-coded device name (`/dev/sdc`) can be misleading if interpreted as runtime binding rather than fixture text.
- Gap semantics are implicit; tests may fail if logic around empty sectors changes.

**Study notes**
- `sdc1` ends at sector `52046`; `sdc3` starts at `52048`, leaving at least one unused sector (`52047`) between them.
- Presence of zeroed `sdc2`/`sdc4` suggests explicit unused MBR entries are part of expected output.

---

### FILE: `sources/base-system/util-linux/tests/ts/sfdisk/files/dump-old`

**Purpose**
- Static test fixture for an older/minimal partition dump shape where only the first primary partition is defined and remaining entries are empty.

**Important symbols/configuration**
- Same header and unit declaration as above (`/dev/sdc`, `unit: sectors`).
- Only `/dev/sdc1` is active (`start=2048,size=49999,Id=83,bootable`).
- `/dev/sdc2`, `/dev/sdc3`, `/dev/sdc4` are all zeroed placeholders.

**Dependencies**
- Used by `tests/ts/sfdisk` regression checks expecting legacy textual dump compatibility.
- Relies on exact textual matching conventions in the test harness.

**Integration role**
- Reference fixture for “old” output behavior and for scenarios where unused partition slots remain explicitly listed.

**Risks**
- Same formatting fragility as other fixtures.
- If upstream output normalization changes (e.g., omission of zeroed entries), this fixture may become stale.

**Study notes**
- Useful contrast fixture against `dump-gaps`: identical first partition, but no later active partition entries.
- Indicates tests likely differentiate between “single active partition” and “sparse multi-partition with gaps” outputs.

