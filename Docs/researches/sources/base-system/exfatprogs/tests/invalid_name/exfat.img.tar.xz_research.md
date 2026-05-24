# Research: sources/base-system/exfatprogs/tests/invalid_name/exfat.img.tar.xz

Source group: `group-002042-fa0c07baab5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/exfatprogs/tests/invalid_name/exfat.img.tar.xz`

**Purpose**
- Binary test fixture for `exfatprogs` fsck tests, specifically the `invalid_name` corruption scenario.
- Stores a prebuilt disk image so tests are deterministic and do not regenerate corruption logic at runtime.

**Important symbols/configuration**
- Archive format: XZ-compressed tar (`CRC64`), single member `exfat.img`.
- Image payload size: `8,388,608` bytes (8 MiB).
- Test runner convention from [`test_fsck.sh`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh): looks for `exfat.img.tar.xz`, extracts `exfat.img`, runs `fsck.exfat` detect -> repair (`-y -s`) -> verify clean pass.

**Dependencies**
- Consumed by shell tooling (`tar`, `xz`) via test harness.
- Semantically tied to invalid-name repair flow in fsck code:
  - [`repair.c`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/fsck/repair.c) (`exfat_repair_rename_ask`, auto-name generation `FILE%07d.CHK`)
  - [`exfat_dir.h`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/include/exfat_dir.h) (`INVALID_NAME_NUM_MAX`, `invalid_name_num`)
  - [`exfat_dir.c`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/lib/exfat_dir.c) iterator init resets `invalid_name_num`.

**Integration role**
- Acts as a repository-managed “known bad” filesystem image for the `invalid_name` testcase under `tests/`.
- Participates in repository-wide fsck regression sweeps when `test_fsck.sh` auto-discovers `*/exfat.img.tar.xz`.

**Risks**
- Opaque binary fixture: corruption details are not inspectable in review diffs.
- Portability/repro risk if fixture origin/build steps are undocumented (none present in this directory).
- Test sensitivity to external tool behavior (`tar` extraction, loop-device setup depending on runner mode).

**Study notes**
- This file is data-only (no callable symbols).
- Safe conclusion: it is infrastructure for validating invalid filename detection/repair paths; exact on-disk invalid-name pattern cannot be derived from this artifact alone without deeper filesystem forensics.

