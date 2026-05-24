# Research: sources/base-system/exfatprogs/tests/bad_num_chain/exfat.img.tar.xz

Source group: `group-002035-75dc590d9d5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/exfatprogs/tests/bad_num_chain/config`
- **Purpose**: Per-test metadata marker for the `bad_num_chain` fixture directory.
- **Important symbols/configuration**: Single directive `#OPTS: -s`.
- **Dependencies**: No in-repo parser was found for `#OPTS`; `tests/test_fsck.sh` hardcodes repair options as `FSCK_OPTS="-y -s"` instead of reading this file.
- **Integration role**: Lives beside `exfat.img.tar.xz` in the testcase folder; likely intended for harness-level option overrides, but in this tree it appears inert.
- **Risks**: Potential config drift/confusion because the file suggests per-case options, while the active runner ignores it.
- **Study notes**: Same content exists in `tests/loop_chain/config`, suggesting a convention that may be used by external/upstream tooling rather than this local script.

### FILE: `sources/base-system/exfatprogs/tests/bad_num_chain/exfat.img.tar.xz`
- **Purpose**: Corrupted exFAT disk image fixture used to validate `fsck.exfat` detection + repair behavior for the `bad_num_chain` scenario.
- **Important symbols/configuration**:
  - Format: XZ-compressed tar archive (`CRC64` check).
  - Archive contents: one file, `exfat.img`.
  - Extracted `exfat.img` size: `5,242,880` bytes (5 MiB).
  - Compressed size: about `4064` bytes (very high compression ratio).
- **Dependencies**:
  - Extracted by `tar -xf` in [`test_fsck.sh`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh).
  - Then checked/repaired by `fsck.exfat` (and optionally loop-mounted if harness requests loopdev).
- **Integration role**: Auto-discovered via `find ... -name exfat.img.tar.xz`; this file is the testcase payload that drives the fsck pipeline (`detect corruption` -> `repair` -> `recheck clean`).
- **Risks**:
  - Binary fixture is opaque in code review; semantic intent (“bad_num_chain”) is not self-describing from bytes alone.
  - Large reliance on exact `fsck.exfat` output matching (`ERROR:`/`corrupted`) can make tests brittle across wording changes.
- **Study notes**: For deeper analysis, extract `exfat.img` and inspect with exFAT metadata tools (`dump.exfat`, `exfat2img`) to map the exact chain-count corruption pattern.

