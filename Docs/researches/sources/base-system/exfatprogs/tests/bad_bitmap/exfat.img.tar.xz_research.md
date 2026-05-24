# Research: sources/base-system/exfatprogs/tests/bad_bitmap/exfat.img.tar.xz

Source group: `group-002029-c2b7d0d8510d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/exfatprogs/tests/bad_bitmap/exfat.img.tar.xz](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/bad_bitmap/exfat.img.tar.xz)

- **Purpose**: Binary test fixture for `exfatprogs` fsck tests; provides a prebuilt corrupted exFAT image for the `bad_bitmap` scenario.
- **Important symbols/configuration**:
  - Archive type: XZ-compressed tar (`CRC64`), single payload file: `exfat.img`.
  - Payload size: `5,242,880` bytes (5 MiB); compressed archive size: `4,056` bytes.
  - Image starts with `EXFAT` boot-sector signature (DOS/MBR-style boot sector container).
  - No per-case `config` file exists in `bad_bitmap/` (unlike a few other test dirs), so this case uses default test harness behavior.
- **Dependencies**:
  - Consumed by test runner [test_fsck.sh](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh), which expects `${TESTCASE}/exfat.img.tar.xz`.
  - Requires `tar`/`xz` extraction and `fsck.exfat` execution in the harness.
  - Optional loop-device path is controlled by runner argument (`NEED_LOOPDEV`), not by this fixture.
- **Integration role**:
  - `test_fsck.sh` extracts this archive to `./exfat.img`, runs corruption detection (`grep "ERROR:|corrupted"`), runs repair (`-y -s` defaults), then re-runs fsck expecting clean exit.
  - This artifact is one of many sibling corruption fixtures under `tests/`, enabling deterministic regression coverage for specific metadata-damage classes.
- **Risks**:
  - Binary fixture opacity: corruption specifics are not self-documenting in-repo, so intent can drift from test name (`bad_bitmap`) over time.
  - Harness coupling to fixed filename `exfat.img`; renaming payload breaks discovery/execution.
  - Very high compression ratio suggests mostly sparse/repetitive data; accidental regeneration with different tool defaults may change behavior.
- **Study notes**:
  - Fast verification commands:
    - `tar -tJf .../bad_bitmap/exfat.img.tar.xz`
    - `xz -lv .../bad_bitmap/exfat.img.tar.xz`
    - `tar -xJf ... && file exfat.img && hexdump -C -n 256 exfat.img`
  - To understand exact “bad bitmap” mutation, correlate runtime fsck diagnostics from this case with bitmap validation logic in exfatprogs code paths (e.g., bitmap size/start-cluster checks).

