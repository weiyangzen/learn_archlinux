# Research: sources/base-system/exfatprogs/tests/duplicate_clu/exfat.img.tar.xz

Source group: `group-002039-3f6a274c3c3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/exfatprogs/tests/duplicate_clu/exfat.img.tar.xz`

- **Purpose**
  - Binary test fixture for `exfatprogs` fsck tests. Archive contains one file: `exfat.img`.
  - Based on testcase name `duplicate_clu` and fsck error code paths, this fixture is intended to exercise duplicate/shared cluster-chain handling.

- **Important symbols/configuration**
  - Test discovery is generic via [`tests/test_fsck.sh`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh): finds `exfat.img.tar.xz` fixtures and runs fsck detect/repair/recheck flow.
  - `IMAGE_FILE=exfat.img`, `FSCK_OPTS="-y -s"` are key harness defaults.
  - Relevant fsck logic and error code:
    - [`fsck/fsck.c`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/fsck/fsck.c) `check_clus_chain()` checks for already-allocated clusters.
    - [`fsck/repair.h`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/fsck/repair.h) defines `ER_FILE_DUPLICATED_CLUS`.
    - [`fsck/repair.c`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/fsck/repair.c) maps this to truncate repair policy.

- **Dependencies**
  - Runtime tools: `tar` with xz support (`tar -xJf`), `fsck.exfat` (or overridden `FSCK1/FSCK2`), optional `losetup` when loopdev mode is enabled.
  - Fixture format dependency: exFAT image parser/repair behavior in `fsck.exfat`.

- **Integration role**
  - This file is auto-included in repository-wide fsck regression runs; no per-test script/config exists in this directory.
  - Provides deterministic corrupted-media input for validating detection + repair + post-repair cleanliness.

- **Observed artifact facts**
  - Archive type: XZ (CRC64), size `4048 B`.
  - Uncompressed payload: `exfat.img`, size `5,242,880 B` (5 MiB), identified as DOS/MBR boot sector with `EXFAT` signature.
  - SHA-256 (`.tar.xz`): `64497dc5cb3e16e1e3ac40656c4e09490e568e651b347786835055e6a8c5a135`.

- **Risks**
  - Opaque binary fixture: corruption details are not self-documenting in text form.
  - If fsck diagnostics change wording/exit behavior, generic harness grep checks may become fragile.
  - Without local `fsck.exfat` binary, fixture-specific runtime behavior cannot be verified in this environment.

- **Study notes**
  - Fast inspection commands:
    - `xz -l .../exfat.img.tar.xz`
    - `tar -tJf .../exfat.img.tar.xz`
    - `tar -xJf ... && file exfat.img && xxd -l 256 exfat.img`
  - To confirm expected failure mode, run this fixture through built `fsck.exfat` and capture first-pass error lines before repair.

