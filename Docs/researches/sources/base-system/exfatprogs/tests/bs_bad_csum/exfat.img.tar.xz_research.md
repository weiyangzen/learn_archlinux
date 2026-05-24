# Research: sources/base-system/exfatprogs/tests/bs_bad_csum/exfat.img.tar.xz

Source group: `group-002037-b541a435ea63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/exfatprogs/tests/bs_bad_csum/exfat.img.tar.xz`

- **Purpose**
  - Binary test fixture archive for an exFAT corruption scenario; based on directory name `bs_bad_csum`, this case is intended to exercise a “bad checksum” condition in boot-sector-related metadata (inference from naming only).
  - The archive is not human-readable source; it packages an `exfat.img` image used by fsck tests.

- **Important symbols/configuration**
  - Fixture path selector: `tests/bs_bad_csum/exfat.img.tar.xz`.
  - Test harness discovery key: file name must be exactly `exfat.img.tar.xz`.
  - Execution config comes from [`test_fsck.sh`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh):
    - `IMAGE_FILE=exfat.img`
    - `FSCK1` / `FSCK2` env overrides (`fsck.exfat` default)
    - repair options `-y -s`
    - corruption detection grep: `ERROR:` or `corrupted`.
  - Observed artifact metadata:
    - XZ stream contains `exfat.img` tar member.
    - Compressed size: ~3036 bytes.
    - Tar member recorded size: `5242880` bytes (`exfat.img`).

- **Dependencies**
  - Runtime tools: `tar`, `xz` (or compatible tar auto-xz support), `fsck.exfat`.
  - Optional block-device dependency when loop mode is enabled in harness: `losetup`.
  - Depends on fsck output wording (`ERROR:`/`corrupted`) for pass/fail detection.

- **Integration role**
  - Included in the repository-wide fsck fixture suite; auto-discovered when running the test harness without explicit testcase args.
  - Flow in harness: extract image -> run fsck to detect corruption -> run fsck repair -> re-run fsck expecting clean exit.

- **Risks**
  - Opaque binary fixture: corruption details are not reviewable via normal diff.
  - Tooling sensitivity: extraction behavior depends on host `tar`/`xz` compatibility.
  - Assertion fragility: detection step is string-match-based, so message wording changes in `fsck.exfat` can break test semantics without actual behavior regression.

- **Study notes**
  - To inspect quickly: `xz -l .../exfat.img.tar.xz`, `tar -tvf .../exfat.img.tar.xz`.
  - To run this case directly:  
    `bash /home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh /home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/bs_bad_csum`
  - For deeper semantics, correlate with exfat boot checksum logic in [`libexfat.c`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/lib/libexfat.c) (`boot_calc_checksum`, checksum-sector update paths).

