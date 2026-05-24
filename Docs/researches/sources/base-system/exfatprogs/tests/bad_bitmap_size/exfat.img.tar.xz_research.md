# Research: sources/base-system/exfatprogs/tests/bad_bitmap_size/exfat.img.tar.xz

Source group: `group-002030-91be1f569d1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/exfatprogs/tests/bad_bitmap_size/exfat.img.tar.xz`

- **Purpose**
  - Binary test fixture archive for the `bad_bitmap_size` fsck scenario in exfatprogs tests.
  - Expands to a single corrupted disk image (`exfat.img`) used to verify corruption detection and repair.

- **Important symbols/configuration**
  - No source symbols inside this file (compressed binary artifact).
  - Archive format: `xz`-compressed tar.
  - Payload: `exfat.img` (5,242,880 bytes), identified as a DOS/MBR boot-sector style disk image.
  - This test case has no local `config` script; behavior is driven by the generic harness in `tests/test_fsck.sh`.

- **Dependencies**
  - Test runtime depends on `tar`/`xz` to unpack.
  - Consumed by `fsck.exfat` (or overridden `FSCK1`/`FSCK2`) via `tests/test_fsck.sh`.
  - Optional loop device path when harness is run with loop mode enabled.

- **Integration role**
  - `test_fsck.sh` auto-discovers `*/exfat.img.tar.xz`, extracts this archive into `./exfat.img`, and runs:
    1. Detection pass: expects output matching `ERROR:` or `corrupted`.
    2. Repair pass: runs `fsck.exfat -y -s`.
    3. Verification pass: expects clean exit (`0`) after repair.
  - This fixture specifically contributes coverage for bitmap-size corruption handling in fsck.

- **Risks**
  - Opaque binary fixture: corruption intent is not self-documenting without external generation notes.
  - Fragile expectation on diagnostic text (`grep "ERROR:\|corrupted"`); wording changes in fsck could fail test without behavior regression.
  - Large binary artifacts can drift from source-of-truth if regeneration process is undocumented.

- **Study notes**
  - For deeper analysis, unpack and inspect `exfat.img` with exFAT-aware forensic tools to identify exact bitmap-size inconsistency.
  - If maintaining long-term, consider adding a minimal metadata note (how this image was crafted, expected corruption class, expected fsck message family).

