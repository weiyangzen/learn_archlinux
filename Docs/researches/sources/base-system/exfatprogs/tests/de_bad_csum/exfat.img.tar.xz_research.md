# Research: sources/base-system/exfatprogs/tests/de_bad_csum/exfat.img.tar.xz

Source group: `group-002038-4dcca269cc4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/exfatprogs/tests/de_bad_csum/exfat.img.tar.xz`

- **Purpose**
  - Binary test fixture for `exfatprogs` fsck regression coverage.
  - Based on naming and neighboring cases (`bs_bad_csum`, `bad_dentries`), this case is very likely targeting a **directory-entry-set checksum** corruption (`de_bad_csum`) rather than boot checksum.

- **What is concretely known**
  - Archive type: XZ (`CRC64`), single stream/block.
  - Compressed size: `3196 B`.
  - Contains one member: `exfat.img` (tar listing shows size `5,242,880` bytes, mtime `2020-07-08 08:24`, owner `hyunchul/hyunchul`).
  - SHA-256 of fixture: `58b7fc40acf198aeb8c2ebe3d132cea76839c878500e2c181b7eb14cd63ef282`.

- **Important symbols/configuration (integration points)**
  - Test discovery in [`test_fsck.sh`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh): finds `*/exfat.img.tar.xz`, extracts to `exfat.img`, runs `fsck.exfat`.
  - Corruption detection gate: output must match `ERROR:` or `corrupted`.
  - Repair path uses `FSCK_OPTS="-y -s"` and accepts exit code `0` or `1`, then requires a clean second fsck pass.
  - Relevant fsck logic for this scenario is in [`fsck.c`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/fsck/fsck.c) around file dentry checksum validation (`file_calc_checksum`, `read_file_dentry_set`) and error code `ER_DE_CHECKSUM` (also mapped in [`repair.h`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/fsck/repair.h), [`repair.c`](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/fsck/repair.c)).

- **Dependencies**
  - Runtime test deps: `tar` with xz support, `fsck.exfat` binary, optional loop device setup depending on harness mode.
  - Fixture-only: no per-case `config` file in this directory; behavior relies entirely on the embedded image content.

- **Integration role**
  - Acts as immutable input data for automated fsck corruption-detect/repair regression tests.
  - Serves as a data-driven case in the common harness, not a standalone script/test.

- **Risks**
  - Opaque binary fixture: intent is inferred from name; exact on-disk corruption is not self-describing.
  - No local generator/provenance script in this case directory; harder to regenerate or audit if fixture drifts/corrupts.
  - Harness detection depends on log text patterns (`ERROR:`/`corrupted`), which can be brittle across message wording changes.

- **Study notes**
  - For deeper validation, extract and inspect with `dump.exfat` to confirm which dentry set has invalid checksum and whether repair rewrites checksum vs deletes entry.
  - Consider adding a short README per fixture family documenting expected fsck error class (e.g., `ER_DE_CHECKSUM`) to reduce ambiguity.

