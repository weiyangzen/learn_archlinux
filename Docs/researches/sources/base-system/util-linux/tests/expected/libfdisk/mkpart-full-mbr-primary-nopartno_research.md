# Research: sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-primary-nopartno

Source group: `group-009337-c8d676b6f55c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/libfdisk/gpt-all-defaults`
- Purpose: Golden stdout for GPT script-driven partitioning using default behaviors.
- Important symbols/config: `Disklabel type: gpt`, two partitions (`5M`, `3M`), 512-byte sectors, duplicated `Script header accepted`.
- Dependencies: `libfdisk` GPT label creation path plus test harness output normalization (`<removed>` placeholders).
- Integration role: Verifies end-to-end “parse script -> create label -> create partitions -> print final table” flow.
- Risks/study notes: Sensitive to wording/order changes in fdisk messages; duplicate header acceptance is intentional and should not be “cleaned up” without test update.

### `sources/base-system/util-linux/tests/expected/libfdisk/gpt-all-defaults-with-typo`
- Purpose: Alternate expected output fixture for same GPT-default scenario (likely for typo-tolerant input variant).
- Important symbols/config: Output is effectively identical to `gpt-all-defaults`.
- Dependencies: Same `libfdisk` GPT script parser/creator path.
- Integration role: Guards parser behavior when script text variant still resolves to same partition result.
- Risks/study notes: Looks redundant; if kept, it documents compatibility expectations for imperfect input tokens.

### `sources/base-system/util-linux/tests/expected/libfdisk/gpt-getattr`
- Purpose: Expected output for GPT attribute read operation.
- Important symbols/config: Raw attribute masks per partition: `1: 0x0001000000000001`, `2: 0x4030000000000000`.
- Dependencies: GPT attribute bitfield API in `libfdisk`.
- Integration role: Confirms attribute retrieval and formatting as 64-bit hex.
- Risks/study notes: Any change in bit assignment/print format breaks this immediately; useful for catching ABI/semantic drift.

### `sources/base-system/util-linux/tests/expected/libfdisk/gpt-setattr`
- Purpose: Expected output for GPT attribute set operation.
- Important symbols/config: `GUID:56,57,58,59,60,61,62,63` and `LegacyBIOSBootable`.
- Dependencies: GPT attribute-name mapping and GUID-bit range handling.
- Integration role: Verifies symbolic decoding after attribute writes.
- Risks/study notes: Attribute naming changes or localization can break fixture despite same underlying bits.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart`
- Purpose: Empty expected stdout for a mkpart test case where no normal output is expected.
- Important symbols/config: Intentionally blank file.
- Dependencies: Harness must treat empty expected output as success condition.
- Integration role: Ensures silent-path behavior remains silent.
- Risks/study notes: Easy to misread as missing fixture; check paired `.err` or exit status in test driver.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full`
- Purpose: Empty expected stdout for full-spec mkpart scenario that emits nothing on stdout.
- Important symbols/config: Intentionally blank.
- Dependencies: Test driver routing of stdout/stderr.
- Integration role: Baseline for no-output branch in full-spec tool behavior.
- Risks/study notes: Distinguish from test failure by checking error channel and return code.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-gpt`
- Purpose: Full positive GPT partition creation with explicit `partno/start/size` sequence.
- Important symbols/config: Seven 1MiB partitions from sector `2048` to `16383`; explicit `Requested partition: <partno=N,...>`.
- Dependencies: GPT allocator, explicit-number mapping, and table printer.
- Integration role: Canonical success fixture for dense non-overlapping GPT requests.
- Risks/study notes: Assumes deterministic numbering and layout; alignment policy changes would require fixture refresh.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-gpt-err-overlap`
- Purpose: Stdout side of overlapping GPT request failure.
- Important symbols/config: Fourth request at `start=5000` conflicts with prior allocation.
- Dependencies: GPT space-occupancy check before commit.
- Integration role: Confirms partial progress is shown up to failing request.
- Risks/study notes: Must be validated with paired `.err`; stdout alone does not expose exact failure text.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-gpt-err-overlap.err`
- Purpose: Stderr fixture for GPT overlap rejection.
- Important symbols/config: `Sector 5000 already used.` and failure index `#4`.
- Dependencies: Conflict detection and consistent human-readable error formatting.
- Integration role: Ensures precise diagnostic emission for overlap path.
- Risks/study notes: Indexing (`#4`) encodes request order; off-by-one bugs show up here quickly.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-gpt-nopartno`
- Purpose: GPT full-spec creation where partition number is implicit (`<default>`).
- Important symbols/config: `partno=<default>` for all requests; final numbering contiguous 1..7.
- Dependencies: Auto-assignment logic in GPT backend.
- Integration role: Verifies deterministic automatic partition numbering.
- Risks/study notes: If allocator starts filling holes differently, this fixture will catch policy changes.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-gpt-partno-gap`
- Purpose: GPT creation with explicit partition-number gaps.
- Important symbols/config: Requests skip numbers (`0,1,3,4,6,7,8`), final device names preserve gaps (`1,2,4,5,7,8,9`).
- Dependencies: GPT entry index mapping independent of spatial continuity.
- Integration role: Tests non-contiguous numbering semantics.
- Risks/study notes: Clarifies distinction between partition table index and on-disk extent ordering.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-gpt-space-gap`
- Purpose: GPT creation with intentional free-space gaps between extents.
- Important symbols/config: Starts at `2048,6144,8192,12288,14336` leaving holes.
- Dependencies: Allocator must accept explicit sparse placements when non-overlapping.
- Integration role: Confirms no forced compaction/auto-fill of gaps.
- Risks/study notes: Good reference when debugging “unexpected gap fill” behavior.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-err-logical`
- Purpose: Stdout for DOS/MBR scenario failing during logical partition addition.
- Important symbols/config: Primary 1..4 created (with `#4` extended-sized), attempt to add further logical at conflicting/invalid position.
- Dependencies: MBR extended/logical chain builder.
- Integration role: Captures sequence leading to logical-add failure.
- Risks/study notes: Must be read with paired `.err` to know exact cause.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-err-logical.err`
- Purpose: Stderr for logical partition insertion failure.
- Important symbols/config: `failed to add #6 partition`.
- Dependencies: Error propagation from logical insertion path to sample tool.
- Integration role: Validates failure indexing and reporting.
- Risks/study notes: Message is generic; root-cause detail is not included here.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-err-nospace`
- Purpose: Stdout for MBR failure when requested start is invalid/out-of-range.
- Important symbols/config: Third request duplicates `start=4096` after partition already occupies that span.
- Dependencies: MBR range validator and occupancy checks.
- Integration role: Shows partial creation prior to failure.
- Risks/study notes: Pairs with `.err` where actual reason text is asserted.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-err-nospace.err`
- Purpose: Stderr asserting MBR out-of-range failure text.
- Important symbols/config: `Start sector 4096 out of range.` and failure index `#3`.
- Dependencies: Boundary/range-check messaging in DOS label code.
- Integration role: Ensures correct diagnostic for impossible start placement.
- Risks/study notes: Wording may differ across implementations; this fixture pins exact phrase.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-err-primary`
- Purpose: Stdout for MBR failure when requesting a logical partition without extended partition context.
- Important symbols/config: Request uses `partno=6` after only two primaries.
- Dependencies: MBR rule enforcement for logical partitions (must live in extended).
- Integration role: Covers invalid numbering class in DOS mode.
- Risks/study notes: Useful to differentiate “bad index” vs “missing extended container”.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-err-primary.err`
- Purpose: Stderr for missing-extended logical partition attempt.
- Important symbols/config: `Extended partition does not exists. Failed to add logical partition.` and `failed to add #7 partition`.
- Dependencies: DOS logical-creation precondition checks.
- Integration role: Ensures specific precondition error reaches user space.
- Risks/study notes: Grammar typo (`does not exists`) is part of fixture; changing text requires synchronized test update.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-logical`
- Purpose: Successful MBR full-spec case with primaries + extended + logicals.
- Important symbols/config: Partition 4 type `5 Extended`; logicals 5..7 created at specified starts.
- Dependencies: DOS label builder, EBR chain creation, printer formatting (`Id Type` columns).
- Integration role: Canonical success for mixed primary/logical topology.
- Risks/study notes: High-value regression target for EBR math and logical numbering.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-nopartno`
- Purpose: Same logical MBR success path with implicit partition numbering.
- Important symbols/config: All requests use `partno=<default>`, yet final layout matches explicit-case topology.
- Dependencies: MBR auto-partno assignment with automatic extended/logical progression.
- Integration role: Verifies default numbering policy in mixed mode.
- Risks/study notes: Any allocator preference change (which slot becomes extended) breaks expectations.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-partno-gap`
- Purpose: MBR case with explicit numbering gaps and mixed output phrasing.
- Important symbols/config: Requests include missing primary index (`partno=1` absent); resulting table has `1,3,4,5,6`.
- Dependencies: DOS partition slot addressing by explicit index rather than compaction.
- Integration role: Tests sparse index handling and logical continuation.
- Risks/study notes: Fixture includes shorter `Created a new <removed>.` strings, so message-format normalization differs from sibling files.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-primary`
- Purpose: Successful MBR primary-only full-spec creation (no extended/logical).
- Important symbols/config: Four partitions, all `Id 83 Linux`, with #4 consuming remaining space.
- Dependencies: DOS primary partition creation limit and size calculations.
- Integration role: Baseline for primary-only MBR behavior.
- Risks/study notes: Distinguishes plain primary #4 (`83`) from extended #4 (`5`) in logical scenarios.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-primary-nopartno`
- Purpose: Primary-only MBR success with implicit numbering.
- Important symbols/config: `partno=<default>` resolves to sequential 1..4.
- Dependencies: DOS default slot selection for primaries.
- Integration role: Confirms parity between explicit and implicit numbering in simple MBR case.
- Risks/study notes: Good comparator against `...mbr-primary` to isolate numbering policy effects.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-full-mbr-space-gap`
- Purpose: MBR success with deliberate spatial gaps and only primaries.
- Important symbols/config: Starts at `2048`, `6144`, `8192`; unused sectors preserved.
- Dependencies: DOS allocator acceptance of sparse explicit starts.
- Integration role: Validates no automatic space-filling on explicit requests.
- Risks/study notes: Helps detect accidental auto-pack behavior in future allocator changes.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-gpt`
- Purpose: High-level GPT mkpart success without verbose request echo.
- Important symbols/config: Seven partitions; last one larger (`7M`) filling remaining tested span.
- Dependencies: Default mkpart policy for GPT when repeatedly adding partitions.
- Integration role: Serves as compact canonical GPT creation output for sample utility.
- Risks/study notes: Last-partition sizing behavior is policy-sensitive (depends on “use remaining space” logic).

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-mbr`
- Purpose: High-level MBR mkpart success with four primaries.
- Important symbols/config: `Disklabel type: dos`, partitions 1..4 with #4 as large Linux primary.
- Dependencies: Default MBR mkpart path without logical partitioning.
- Integration role: Baseline DOS creation fixture for non-fullspec tool mode.
- Risks/study notes: Acts as comparator against `mkpart-mbr-logic` to confirm extended/logical branch activation.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-mbr-logic`
- Purpose: High-level MBR success including logical partitions.
- Important symbols/config: Extended partition at #4 plus logical #5-#7; explicit “Adding logical partition N” messages.
- Dependencies: MBR extended partition conversion path and logical chain insertion.
- Integration role: Verifies user-visible progression when logical partitions are added in simple mkpart mode.
- Risks/study notes: Message ordering is part of contract here, not just final table.

### `sources/base-system/util-linux/tests/expected/libfdisk/mkpart-mbr-nopartno`
- Purpose: Same logical MBR scenario as above but with implicit partition numbering.
- Important symbols/config: Output matches `mkpart-mbr-logic` final layout despite omitted explicit part numbers in input path.
- Dependencies: Auto numbering and automatic logical sequencing.
- Integration role: Regression check for default numbering parity in DOS logical mode.
- Risks/study notes: Redundant-by-design fixture; useful for catching parser/input-mode differences even when final geometry matches.

