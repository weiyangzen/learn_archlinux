# Research: sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/ref_count_mismatch_false_alert.img

## Purpose
False-alert regression fixture for reference-count mismatch detection, intended to ensure fsck does not raise incorrect mismatch errors.

## Provenance & Metadata
- Path: `sources/base-system/btrfs-progs/tests/fsck-tests/020-extent-ref-cases/ref_count_mismatch_false_alert.img`
- Size: 4,096 bytes
- Type: `data`
- SHA-256: `26124cb5e01d7f72a80c3da28dd58125c392053f77f5f0adf396b5b3ec397dff`
- Signature bytes: `head16=8b669572e2255cbd0000000000000000`, `tail16=00000000000000000000000000000000`

## Important Symbols/Config
- Executed under custom test harness in local `test.sh` using plain `btrfs check`.
- `.img` implies restore through `btrfs-image -r` before checking.
- Name explicitly encodes a prior false-positive class (`ref_count_mismatch_false_alert`).

## Dependencies
- `tests/common` extraction/check helpers.
- `btrfs-image`, `btrfs`.

## Integration Role
Provides narrow regression coverage for fsck reference-count validation heuristics.

## Risks
- If fixture assumptions diverge from evolving on-disk semantics, the case can flip between pass/fail without obvious root cause.
- Lack of textual fixture schema complicates forensic debugging.

## Study Notes
- Works as a pair conceptually with `block_group_item_false_alert.raw.xz`, both aimed at preventing false alarms rather than detecting corruption.
