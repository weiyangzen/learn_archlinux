# Research: sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-11-absolute-move-resize

Source group: `group-009375-104d0e0ae4cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-activate`
- Purpose: Golden stdout for toggling DOS bootable flag on partition 1.
- Key symbols/config: `Boot` `*` appears on `<removed>1`; DOS types `83/82/5`; mixed primary+extended+logical layout.
- Dependencies/integration/risks/study: Depends on `sfdisk` DOS label mutation and kernel re-read (`ioctl`). Regression risk is boot-flag not persisted or table print format drift.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-default-vs-gap1`
- Purpose: Verifies DOS default placement when gaps exist, with only two created partitions.
- Key symbols/config: Starts at `6144` then `16384`, showing gap-aware placement rather than first aligned LBA.
- Dependencies/integration/risks/study: Tests allocator heuristics in `sfdisk`; risk is changed default gap policy breaking deterministic expected starts.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-default-vs-gap2`
- Purpose: Confirms partition creation with explicit gaps leading to unsorted table entries.
- Key symbols/config: Four primaries, non-disk-order starts (`8192`, `26624`, `14336`, `2048`), and explicit warning line.
- Dependencies/integration/risks/study: Exercises DOS entry ordering behavior; risk is auto-sorting changes removing warning and altering entry order.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-dump-gaps`
- Purpose: Checks replay of dump script where some partition lines are ignored.
- Key symbols/config: “Script header accepted”, “Ignoring partition” for slots 2/4; resulting partitions 1 and 3 only.
- Dependencies/integration/risks/study: Validates parser tolerance for sparse script content; risk is stricter parser rejecting ignored entries.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-dump-old`
- Purpose: Verifies legacy/sparse DOS dump import where only first partition is materialized.
- Key symbols/config: Slots 2–4 ignored; bootable partition 1 retained.
- Dependencies/integration/risks/study: Guards backward compatibility with older dump style; risk is compatibility regressions in script import.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-explicit-size`
- Purpose: Expected stdout for explicitly sized DOS partitions including extended/logical chain.
- Key symbols/config: Sector-precise starts/sizes (`1..1000`, etc.), type `5` extended, logical partitions 5–7.
- Dependencies/integration/risks/study: Exercises exact-size parser and layout math; risk is off-by-one/start-gap differences.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-explicit-size.err`
- Purpose: Expected stderr alignment warnings for explicit tiny-sector starts.
- Key symbols/config: Repeated “does not start on physical sector boundary” for partitions 1–7.
- Dependencies/integration/risks/study: Coupled to 4K physical sector model in test disk; risk is warning policy changes.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-read-dump`
- Purpose: Validates reading and applying DOS dump script into disk state.
- Key symbols/config: Double “Script header accepted”; resulting extended+logical layout with logical start misalignment (`20481`, `26626`).
- Dependencies/integration/risks/study: Confirms round-trip dump-read semantics; risk is canonicalization changes altering logical starts.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-read-dump-case`
- Purpose: Tests case/format handling for DOS dump read with minimal output.
- Key symbols/config: Only partition 1 created and bootable, second partition line ends with “Done.”
- Dependencies/integration/risks/study: Parser normalization test; risk is case-sensitivity regressions.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-read-dump.err`
- Purpose: Captures stderr warnings from `dos-read-dump` scenario.
- Key symbols/config: Physical boundary warnings for partitions 5 and 6 only.
- Dependencies/integration/risks/study: Confirms selective warning emission; risk is warning count drift.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-reduce-empty-extended`
- Purpose: Tests shrinking an empty DOS extended partition.
- Key symbols/config: Partition 2 reduced from end `14335` to `10239`; no logicals inside.
- Dependencies/integration/risks/study: Exercises safe boundary recompute for empty containers; risk is refusal to shrink or wrong end sector.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-resize`
- Purpose: Verifies simple DOS partition enlarge to near full disk.
- Key symbols/config: Swap partition 1 grows from 10M to 49M while keeping start and boot flag.
- Dependencies/integration/risks/study: Resize engine baseline; risk is end-LBA cap miscalculation.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-resize-empty-extended`
- Purpose: Checks expansion of empty extended container to disk tail.
- Key symbols/config: Extended partition 2 grows from 2M to 48M.
- Dependencies/integration/risks/study: DOS extended-specific resize path; risk is reserved-sector handling mistakes.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-resize-extended`
- Purpose: Tests resizing non-empty extended partition while preserving logicals.
- Key symbols/config: Partition 4 extends to end of disk; logicals 5 and 6 unchanged.
- Dependencies/integration/risks/study: Validates container growth without moving children; risk is accidental logical relocation/corruption.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-resize-logical`
- Purpose: Verifies growth of a logical partition inside fixed extended boundary.
- Key symbols/config: Logical 6 grows to extended end (`28671`), extended 4 unchanged.
- Dependencies/integration/risks/study: Tests logical-end computation with EBR layout constraints; risk is overlap with sibling logicals.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-simple-commas`
- Purpose: Expected output for comma-separated DOS script syntax.
- Key symbols/config: Standard 3 primary + extended + 2 logical layout.
- Dependencies/integration/risks/study: Parser syntax variant coverage; risk is delimiter parsing regressions.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-simple-space`
- Purpose: Expected output for space-separated DOS script syntax.
- Key symbols/config: Three partitions only; partition 3 consumes remaining space.
- Dependencies/integration/risks/study: Alternative tokenization path; risk is whitespace parser drift.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-sizes-vs-gaps`
- Purpose: Tests precedence/interaction of explicit sizes and gap placement.
- Key symbols/config: Non-power-of-two sector counts (`1023`, `4095`, `8191`) and intentional starts (`2048`, `4096`, `8192`).
- Dependencies/integration/risks/study: Sensitive to size parser rounding rules; risk is changed unit conversion.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-write-dump`
- Purpose: Golden text dump serialization for DOS table.
- Key symbols/config: Header keys (`label`, `label-id`, `unit`, `sector-size`); partition lines with `start`, `size`, `type`, `bootable`.
- Dependencies/integration/risks/study: Used for round-trip tests and diffing; risk is serialization format changes.

### `sources/base-system/util-linux/tests/expected/sfdisk/dos-write-json`
- Purpose: Golden JSON serialization for DOS partition table.
- Key symbols/config: `partitiontable` object, `partitions[]`, boolean `bootable`.
- Dependencies/integration/risks/study: Validates machine-readable output stability; risk is key renaming/order or type changes.

### `sources/base-system/util-linux/tests/expected/sfdisk/dump`
- Purpose: Empty expected output sentinel for `dump` scenario.
- Key symbols/config: Intentionally blank stdout.
- Dependencies/integration/risks/study: Ensures command path emits nothing under this case; risk is accidental logging/noise.

### `sources/base-system/util-linux/tests/expected/sfdisk/dump-current`
- Purpose: Full GPT dump-and-apply transcript for current behavior.
- Key symbols/config: Multiple “Script header accepted”; GPT creation then human-readable listing with UUIDs.
- Dependencies/integration/risks/study: Captures contemporary output contract; risk is version-dependent message count/format drift.

### `sources/base-system/util-linux/tests/expected/sfdisk/dump-no-device-names`
- Purpose: Tests dump mode omitting concrete device node names.
- Key symbols/config: Partition nodes `1..4` instead of `/dev/...`; GPT GUID types and UUIDs preserved.
- Dependencies/integration/risks/study: Important for portable scripts; risk is accidental reintroduction of device-specific names.

### `sources/base-system/util-linux/tests/expected/sfdisk/dump-no-device-names-json`
- Purpose: JSON equivalent of no-device-name dump.
- Key symbols/config: `"node": "1"` etc., GPT `firstlba/lastlba`.
- Dependencies/integration/risks/study: Machine-consumable portability test; risk is serialization mismatch with text mode.

### `sources/base-system/util-linux/tests/expected/sfdisk/dump-v2.32`
- Purpose: Compatibility fixture for util-linux v2.32-style dump transcript.
- Key symbols/config: Six “Script header accepted” lines; GPT creation and listing.
- Dependencies/integration/risks/study: Guards historical behavior comparisons; risk is cross-version normalization losing coverage.

### `sources/base-system/util-linux/tests/expected/sfdisk/dump-v2.35`
- Purpose: Compatibility fixture for v2.35-style output.
- Key symbols/config: Seven “Script header accepted” lines (not v2.32 count).
- Dependencies/integration/risks/study: Detects subtle version output deltas; risk is brittle counts if parser changes.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-all-defaults`
- Purpose: GPT default assignment test with minimal script detail.
- Key symbols/config: Auto-selected GPT types include Linux swap and Linux root (x86-64), plus trailing fill partition.
- Dependencies/integration/risks/study: Exercises default-type inference; risk is defaults remapping across releases.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs`
- Purpose: Validates setting GPT attributes and verifying at binary level.
- Key symbols/config: Printed attrs `RequiredPartition NoBlockIOProtocol GUID:48,51`; `fdisk` expert hex dump of PMBR/GPT headers/entries.
- Dependencies/integration/risks/study: Depends on both `sfdisk` and `fdisk` output stability; high brittleness to formatting/CRC changes.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-broken-guid`
- Purpose: Empty stdout for broken GUID-attribute input path.
- Key symbols/config: No normal success messages expected.
- Dependencies/integration/risks/study: Paired with `.err` asserting failure; risk is accidental partial success output.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-broken-guid.err`
- Purpose: Error fixture for malformed GUID attribute string.
- Key symbols/config: “unsupported GPT attribute bit …” then partition-level set failure.
- Dependencies/integration/risks/study: Parser validation coverage; risk is typo-tolerant parser masking errors.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-broken-nosep`
- Purpose: Empty stdout when attr tokens are concatenated without separator.
- Key symbols/config: No success path output.
- Dependencies/integration/risks/study: Ensures strict token separation; risk is ambiguous parser accepting malformed strings.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-broken-nosep.err`
- Purpose: Error expectation for missing separators in GPT attr string.
- Key symbols/config: “failed to parse GPT attribute string …” and partition failure.
- Dependencies/integration/risks/study: Input grammar guardrail; risk is regression to poor diagnostics.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-guid`
- Purpose: Tests setting GUID-range attributes and confirms bit layout via hex dump.
- Key symbols/config: Printed `GUID:48,51,52,63`; entry attribute bytes differ from baseline.
- Dependencies/integration/risks/study: Verifies numeric GUID bit mapping and persistence; risk is incorrect bit index translation.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-guid.err`
- Purpose: Empty stderr sentinel for successful GUID-attr scenario.
- Key symbols/config: No warnings/errors expected.
- Dependencies/integration/risks/study: Ensures clean success path; risk is new benign warnings breaking strict tests.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-numeric-hex`
- Purpose: Confirms numeric-hex attribute input maps to named attr output.
- Key symbols/config: Final printed attr `LegacyBIOSBootable`.
- Dependencies/integration/risks/study: Parser flexibility test (hex numeric); risk is mismatch between numeric and symbolic names.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-numeric-hex.err`
- Purpose: Empty stderr for numeric-hex success.
- Key symbols/config: No parse failures expected.
- Dependencies/integration/risks/study: Clean-path assertion for numeric grammar.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-numeric-mixed`
- Purpose: Mixed named+numeric GPT attribute parse test.
- Key symbols/config: Output `LegacyBIOSBootable GUID:60`.
- Dependencies/integration/risks/study: Ensures mixed token parser ordering/normalization; risk is dropped tokens.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-numeric-mixed.err`
- Purpose: Empty stderr for mixed numeric success.
- Key symbols/config: No errors expected.
- Dependencies/integration/risks/study: Protects mixed-mode parser stability.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-numeric-named`
- Purpose: Numeric bits mapped fully to known symbolic names.
- Key symbols/config: `RequiredPartition NoBlockIOProtocol LegacyBIOSBootable`.
- Dependencies/integration/risks/study: Canonical-name projection test; risk is name table changes.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-numeric-named.err`
- Purpose: Empty stderr for numeric-to-name success case.
- Key symbols/config: No warnings expected.
- Dependencies/integration/risks/study: Confirms no false-positive parse diagnostics.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-reserved`
- Purpose: Empty stdout for reserved-bit rejection path.
- Key symbols/config: Success output intentionally absent.
- Dependencies/integration/risks/study: Paired with `.err`; ensures hard failure on prohibited bits.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-reserved.err`
- Purpose: Reserved GPT attribute error fixture.
- Key symbols/config: “unsupported GPT attribute bit '5'”.
- Dependencies/integration/risks/study: Enforces spec compliance around reserved bit space.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-space`
- Purpose: Same semantic attr test as `gpt-attrs` but with space-separated attribute syntax.
- Key symbols/config: Prints `RequiredPartition NoBlockIOProtocol GUID:48,51`; identical binary dump structure.
- Dependencies/integration/risks/study: Token separator compatibility; risk is separator-specific parser divergence.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-space.err`
- Purpose: Empty stderr for space-separated attr success.
- Key symbols/config: No parse errors expected.
- Dependencies/integration/risks/study: Guards against whitespace handling regressions.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-unsupported`
- Purpose: Empty stdout for unsupported token failure path.
- Key symbols/config: No success messages.
- Dependencies/integration/risks/study: Paired with `.err`; confirms parser rejects unknown names.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-unsupported.err`
- Purpose: Error fixture for unknown attribute tokens.
- Key symbols/config: “unsupported GPT attribute bit 'FooBar 48 51'”.
- Dependencies/integration/risks/study: Diagnostic quality test; risk is less specific error messages.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-with-typo`
- Purpose: Tolerant parsing test where input includes typo but effective attrs still applied.
- Key symbols/config: Same resulting attrs/hex dump as baseline (`RequiredPartition NoBlockIOProtocol GUID:48,51`).
- Dependencies/integration/risks/study: Indicates parser may ignore/normalize typo elements; risk is silent acceptance of operator mistakes.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs-with-typo.err`
- Purpose: Empty stderr for typo-containing but accepted scenario.
- Key symbols/config: No error despite typo context.
- Dependencies/integration/risks/study: Worth deeper study: where typo is tolerated and whether unsafe.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-attrs.err`
- Purpose: Empty stderr companion for `gpt-attrs`.
- Key symbols/config: No warnings expected.
- Dependencies/integration/risks/study: Keeps success path strict.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-label`
- Purpose: Tests GPT partition name mutation.
- Key symbols/config: Message “Partition name changed … 'EFI system'”; final printed label `EFI system`.
- Dependencies/integration/risks/study: Covers UTF-16LE GPT name write/read path (displayed as text); risk is name encoding/display mismatch.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-list-pmbr`
- Purpose: Lists PMBR-only/protective MBR view of GPT disk.
- Key symbols/config: DOS label shown with single `ee` partition from sector `1`.
- Dependencies/integration/risks/study: Integration with protective MBR interpretation; risk is mis-detection between GPT and PMBR-only listing.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-list-pmbr.err`
- Purpose: Alignment warning expected in PMBR listing.
- Key symbols/config: “Partition 1 does not start on physical sector boundary.”
- Dependencies/integration/risks/study: Reflects PMBR start at sector 1; warning policy stability risk.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-read-dump`
- Purpose: GPT dump import + verification listing.
- Key symbols/config: Type mix includes `Linux root (x86)` and named partition `GPT is the best`.
- Dependencies/integration/risks/study: Round-trip fidelity test for type UUID mapping and name preservation.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-reorder`
- Purpose: Verifies GPT partition entry reordering functionality.
- Key symbols/config: Initial “entries are not in disk order” then “Partitions order fixed.” and normalized final order.
- Dependencies/integration/risks/study: Tests reorder command integration; risk is data-preserving reorder failures or wrong numbering expectations.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-resize`
- Purpose: Baseline GPT single-partition growth test.
- Key symbols/config: Partition expands from 10M to 49M, end at `102366` (GPT last usable LBA).
- Dependencies/integration/risks/study: Validates GPT-specific usable-LBA limits; risk is off-by-one versus backup header area.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-type`
- Purpose: Confirms GPT type UUID mutation/readback.
- Key symbols/config: Output `C12A7328-F81F-11D2-BA4B-00A0C93EC93B` (EFI System Partition GUID).
- Dependencies/integration/risks/study: Tests type GUID parser/formatter; risk is case/format normalization changes.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-uuid`
- Purpose: Verifies partition UUID retrieval/output.
- Key symbols/config: Single UUID line.
- Dependencies/integration/risks/study: Stability of UUID generation/persistence output.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-write-dump`
- Purpose: Golden text dump for GPT layout with type/uuid/name fields.
- Key symbols/config: Includes `first-lba/last-lba`, per-partition GUID types, and quoted name.
- Dependencies/integration/risks/study: Core serialization contract for GPT round-trip tests.

### `sources/base-system/util-linux/tests/expected/sfdisk/gpt-write-json`
- Purpose: JSON serialization fixture for GPT table.
- Key symbols/config: `partitiontable` with GPT metadata plus per-partition `type`, `uuid`, optional `name`.
- Dependencies/integration/risks/study: Machine API stability test; risk is schema drift.

### `sources/base-system/util-linux/tests/expected/sfdisk/movedata-down`
- Purpose: Tests data-moving resize when partition start shifts downward (left).
- Key symbols/config: “Data move” block with from/to sectors `3048 -> 2548`, `step size: 1048576`.
- Dependencies/integration/risks/study: Depends on move-data implementation and temp script file path; risk is corruption if copy direction logic wrong.

### `sources/base-system/util-linux/tests/expected/sfdisk/movedata-non-overlay`
- Purpose: Tests data move where source/destination do not overlap.
- Key symbols/config: Large jump `2548 -> 63988`; same sector count.
- Dependencies/integration/risks/study: Validates non-overlap fast path correctness and reporting.

### `sources/base-system/util-linux/tests/expected/sfdisk/movedata-up`
- Purpose: Tests moving partition/data upward (right shift).
- Key symbols/config: From/to `2048 -> 3048` with unchanged size.
- Dependencies/integration/risks/study: Overlap-sensitive copy order case; risk is overwrite if move algorithm direction is wrong.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-0-move-up-absolute`
- Purpose: DOS resize grammar test, absolute start move only.
- Key symbols/config: Input echo `3000,`; start changes to `3000`, size fixed.
- Dependencies/integration/risks/study: Verifies command parser echo + absolute addressing semantics.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-1-move-down-absolute`
- Purpose: Reverse of previous absolute move.
- Key symbols/config: Input `2048,`; start returns to aligned baseline.
- Dependencies/integration/risks/study: Checks idempotent round-trip move behavior.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-10-down-enlarge`
- Purpose: Combined move-down and enlarge with boot flag set.
- Key symbols/config: Input `-10M,+10M,,*`; resulting start `2048`, size `99M`, bootable.
- Dependencies/integration/risks/study: Multi-field parser and operation ordering test; risk is wrong precedence.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-11-absolute-move-resize`
- Purpose: Absolute move+resize+type token case.
- Key symbols/config: Input `2048,10M,L`; final fixed 10M partition.
- Dependencies/integration/risks/study: Validates combined absolute size with type shorthand handling.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-12-reduce-midle`
- Purpose: Middle partition shrink without touching neighbors.
- Key symbols/config: Input `,-5M`; partition 2 shrinks from 10M to 5M.
- Dependencies/integration/risks/study: Non-terminal partition resize constraints; risk is unintended shifts of adjacent partitions.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-13-max-last`
- Purpose: Grow last partition to max after earlier shrink.
- Key symbols/config: Input `-5M,+`; partition 3 moved left then expanded to disk end.
- Dependencies/integration/risks/study: Tests `+` (fill-rest) semantics and relocation order.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-2-move-up-relative`
- Purpose: Relative move-up by `+1M`.
- Key symbols/config: Start shifts `2048 -> 4096`, size constant.
- Dependencies/integration/risks/study: Relative offset unit conversion test.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-3-move-down-relative`
- Purpose: Relative move-down by `-1M`.
- Key symbols/config: Start shifts back `4096 -> 2048`.
- Dependencies/integration/risks/study: Complements previous test for signed-relative parsing.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-4-enlarge-absolute`
- Purpose: Absolute size increase with unchanged start.
- Key symbols/config: Input `-,15M`; size grows from 10M to 15M.
- Dependencies/integration/risks/study: Tests `-` placeholder for start + absolute size value.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-5-reduce-absolute`
- Purpose: Absolute size reduction.
- Key symbols/config: Input `,5M,`; shrinks 15M -> 5M.
- Dependencies/integration/risks/study: Verifies fixed-size parsing and end-sector recompute.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-6-enlarge-relative`
- Purpose: Relative size increase.
- Key symbols/config: Input `, +10M`; size 5M -> 15M.
- Dependencies/integration/risks/study: Tests whitespace-tolerant token parsing and relative delta application.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-7-reduce-relative`
- Purpose: Relative size decrease.
- Key symbols/config: Input `, -10M`; size 15M -> 5M.
- Dependencies/integration/risks/study: Complements enlarge-relative case; risk is underflow handling.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-8-enlarge-all`
- Purpose: Expand partition to maximum available.
- Key symbols/config: Input `,+`; end reaches disk last sector.
- Dependencies/integration/risks/study: Tests “consume rest” shorthand semantics.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-9-up-preduce`
- Purpose: Move up and reduce size together.
- Key symbols/config: Input `+10M,-10M`; start `2048 -> 22528`, size `99M -> 89M`.
- Dependencies/integration/risks/study: Operation composition ordering/rounding test.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-dos-unsorted`
- Purpose: Stress test for DOS unsorted entries + subsequent resize in unsorted table.
- Key symbols/config: Initial warning “entries are not in disk order”; extended/logical plus primary 4 later resized to 47M.
- Dependencies/integration/risks/study: High-risk path where entry index != on-disk order; critical for avoiding wrong-target edits.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-0-move-up-absolute`
- Purpose: GPT analogue of absolute start move.
- Key symbols/config: Input `3000,`; start to `3000`, size unchanged.
- Dependencies/integration/risks/study: Cross-label parity check vs DOS behavior.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-1-move-down-absolute`
- Purpose: Reverse GPT absolute move.
- Key symbols/config: Input `2048,`; returns to aligned baseline.
- Dependencies/integration/risks/study: Ensures stable reversible edits on GPT.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-10-down-enlarge`
- Purpose: Combined move-down/enlarge on GPT.
- Key symbols/config: Input `-10M,+10M,,*`; partition becomes 99M span to `lastlba`.
- Dependencies/integration/risks/study: Parity with DOS syntax, GPT end constraints.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-11-absolute-move-resize`
- Purpose: GPT absolute move+resize combo.
- Key symbols/config: Input `2048,10M,L`; final 10M filesystem partition.
- Dependencies/integration/risks/study: Mixed-token parse coverage on GPT label.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-12-reduce-midle`
- Purpose: Shrink middle GPT partition.
- Key symbols/config: Input `,-5M`; second partition 10M -> 5M.
- Dependencies/integration/risks/study: Non-tail GPT resizing without neighbor movement.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-13-max-last`
- Purpose: Grow last GPT partition to maximum after shift.
- Key symbols/config: Input `-5M,+`; partition 3 start moved then expanded.
- Dependencies/integration/risks/study: Tests GPT `+` behavior at last usable LBA.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-2-move-up-relative`
- Purpose: GPT relative move-up.
- Key symbols/config: `+1M` shifts start `2048 -> 4096`.
- Dependencies/integration/risks/study: Unit conversion/parity with DOS path.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-3-move-down-relative`
- Purpose: GPT relative move-down.
- Key symbols/config: `-1M` restores start `4096 -> 2048`.
- Dependencies/integration/risks/study: Signed delta parser coverage.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-4-enlarge-absolute`
- Purpose: GPT absolute growth.
- Key symbols/config: `-,15M` extends to 15M.
- Dependencies/integration/risks/study: Placeholder + absolute size semantics.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-5-reduce-absolute`
- Purpose: GPT absolute reduction.
- Key symbols/config: `,5M,` shrinks to 5M.
- Dependencies/integration/risks/study: End-sector recompute correctness.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-6-enlarge-relative`
- Purpose: GPT relative enlarge.
- Key symbols/config: `, +10M` size 5M -> 15M.
- Dependencies/integration/risks/study: Relative size parser and spacing robustness.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-7-reduce-relative`
- Purpose: GPT relative shrink.
- Key symbols/config: `, -10M` size 15M -> 5M.
- Dependencies/integration/risks/study: Underflow/negative delta handling.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-8-enlarge-all`
- Purpose: GPT grow-to-max command test.
- Key symbols/config: `,+` reaches end `204766`.
- Dependencies/integration/risks/study: Last-usable-LBA bound enforcement.

### `sources/base-system/util-linux/tests/expected/sfdisk/resize-gpt-9-up-preduce`
- Purpose: GPT move-up + reduce combo.
- Key symbols/config: `+10M,-10M` yields start `22528`, size `89M`.
- Dependencies/integration/risks/study: Combined operation ordering parity with DOS.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-broken-1`
- Purpose: Stdout for malformed script command handling.
- Key symbols/config: Script headers accepted, then blank command and “Leaving.”
- Dependencies/integration/risks/study: Pairs with `.err` line-number error; ensures graceful abort messaging.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-broken-1.err`
- Purpose: Error line fixture for broken script #1.
- Key symbols/config: `line 5: unsupported command`.
- Dependencies/integration/risks/study: Parser diagnostics consistency.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-broken-2`
- Purpose: Same abort stdout pattern for second malformed variant.
- Key symbols/config: Identical control-flow output to broken-1.
- Dependencies/integration/risks/study: Different bad input paths converging on same user-facing behavior.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-broken-2.err`
- Purpose: Error fixture for broken script #2.
- Key symbols/config: Same unsupported-command line 5 message.
- Dependencies/integration/risks/study: Keeps diagnostics deterministic across malformed constructs.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-broken-3`
- Purpose: Third malformed-script stdout behavior.
- Key symbols/config: Accept headers then leave without applying changes.
- Dependencies/integration/risks/study: No partial write side effects expected.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-broken-3.err`
- Purpose: Error output for broken script #3.
- Key symbols/config: `line 5` unsupported command.
- Dependencies/integration/risks/study: Error reporting stability.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-broken-4`
- Purpose: Fourth malformed-script stdout.
- Key symbols/config: Same “New situation: Leaving.”
- Dependencies/integration/risks/study: Ensures robust failure path.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-broken-4.err`
- Purpose: Broken script #4 stderr.
- Key symbols/config: Unsupported command at line 5.
- Dependencies/integration/risks/study: Regression check for consistent line accounting.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-broken-5`
- Purpose: Fifth malformed-script stdout fixture.
- Key symbols/config: Header acceptance then no table changes.
- Dependencies/integration/risks/study: Ensures parser exits cleanly on unsupported directive.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-broken-5.err`
- Purpose: Broken script #5 stderr fixture.
- Key symbols/config: Same line-5 unsupported command message.
- Dependencies/integration/risks/study: Confirms uniform error behavior.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-quotes`
- Purpose: Tests script parsing with quoted fields/names.
- Key symbols/config: GPT partitions created and listed; final listing includes UUID/type columns.
- Dependencies/integration/risks/study: Quote handling in script tokenizer; risk is escaping bugs.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-separator`
- Purpose: Tests alternative key/value separators in script.
- Key symbols/config: One partition typed `Linux root (x86)` among filesystem defaults.
- Dependencies/integration/risks/study: Parser separator flexibility; risk is separator ambiguity affecting type assignment.

### `sources/base-system/util-linux/tests/expected/sfdisk/script-type-and-id`
- Purpose: Validates precedence/compatibility of script `type` and `id` style inputs.
- Key symbols/config: All partitions resolve to `Linux root (x86)`.
- Dependencies/integration/risks/study: Important for backward-compatible field aliases; risk is conflicting field resolution.

### `sources/base-system/util-linux/tests/expected/sfdisk/wipe-fs-to-dos`
- Purpose: End-to-end test converting filesystem-signature disk to DOS label and checking signature.
- Key symbols/config: Step banners, final `OFFSET TYPE` shows `0x1fe dos`.
- Dependencies/integration/risks/study: Integrates wipe logic plus signature probing; risk is stale FS signatures not removed.

### `sources/base-system/util-linux/tests/expected/sfdisk/wipe-fs-to-dos.err`
- Purpose: Warning fixture when swap signatures are present during DOS write.
- Key symbols/config: Repeated advisory about `swap` signature and `--wipe`.
- Dependencies/integration/risks/study: User-safety messaging contract; risk is warning suppression.

### `sources/base-system/util-linux/tests/expected/sfdisk/wipe-gpt-to-dos`
- Purpose: Tests explicit GPT creation then conversion to DOS.
- Key symbols/config: Shows GPT “Old situation” before relabel; final content check confirms DOS signature.
- Dependencies/integration/risks/study: Cross-label migration flow; risk is incomplete metadata wipe.

### `sources/base-system/util-linux/tests/expected/sfdisk/wipe-gpt-to-dos-auto`
- Purpose: Auto-wipe scenario toggling DOS->GPT->DOS in one test.
- Key symbols/config: Includes initial old DOS situation, then GPT, then DOS, with final `0x1fe dos`.
- Dependencies/integration/risks/study: Tests automatic wipe policy defaults; risk is behavior change by default wipe mode.

### `sources/base-system/util-linux/tests/expected/sfdisk/wipe-gpt-to-dos-auto.err`
- Purpose: Empty stderr for auto-wipe success path.
- Key symbols/config: No warnings/errors expected.
- Dependencies/integration/risks/study: Detects unexpected advisory noise.

### `sources/base-system/util-linux/tests/expected/sfdisk/wipe-gpt-to-dos.err`
- Purpose: Empty stderr for explicit GPT->DOS conversion success.
- Key symbols/config: No errors expected.
- Dependencies/integration/risks/study: Confirms clean conversion path.

### `sources/base-system/util-linux/tests/expected/sfdisk/wipe-partition`
- Purpose: Verifies wiping signatures on partitions while preserving/recreating GPT disk structures.
- Key symbols/config: Warns partition 1 signature removal on write; disk check shows GPT headers+PMBR offsets.
- Dependencies/integration/risks/study: Integrates partition-signature detection, whole-disk wipe, and reprobe; risk is residual signatures on child partitions.

### `sources/base-system/util-linux/tests/expected/sfdisk/wipe-partition.err`
- Purpose: Warning fixture for detected swap signature in partition.
- Key symbols/config: `Partition #1 contains a swap signature.`
- Dependencies/integration/risks/study: Safety warning contract around destructive ops.

### `sources/base-system/util-linux/tests/expected/sfdisk/wipe.err`
- Purpose: Empty stderr sentinel for generic wipe test set.
- Key symbols/config: No output expected.
- Dependencies/integration/risks/study: Baseline that successful wipe paths stay quiet unless signatures trigger warnings.

