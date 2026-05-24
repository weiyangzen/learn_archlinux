# Research: sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/initrd-usr-fs.target.requires/sysroot.mount

Source group: `group-009118-acfedddc79cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-20-swap-from-cmdline.expected/initrd-usr-fs.target.requires/sysroot.mount`

- **Purpose**
  - Zero-byte expected artifact used by `test-fstab-generator` for the `test-20-swap-from-cmdline` scenario.
  - Represents a preserved dependency entry path under `initrd-usr-fs.target.requires/` without unit payload content.

- **Important symbols/configuration**
  - File content is empty (`0` bytes).
  - The parent test input (`test-20-swap-from-cmdline.input`) is cmdline-driven swap config (`rd.systemd.mount-extra`, `rd.systemd.swap-extra`, `systemd.swap-extra`), so this file is structural expectation, not a generated `.mount` unit body.

- **Dependencies**
  - Validated by `sources/base-system/systemd/test/test-fstab-generator.sh`.
  - Depends on `systemd-fstab-generator` output shape and the harness rule that stores empty files in place of dead symlinks.

- **Integration role**
  - Participates in filename-set comparison for expected trees (`find ... | sort` diff), ensuring generator link topology is preserved in tests even when target content is absent.
  - Fits the suite-wide pattern: many `initrd-usr-fs.target.requires/sysroot.mount` fixtures are empty placeholders.

- **Risks**
  - High risk of accidental “cleanup” (removing empty file) causing false test failures.
  - Converting this to a real unit file or removing directory structure would change semantics from “placeholder for dead symlink/expected path” to “material unit,” masking regressions.

- **Study notes**
  - In `test-fstab-generator.sh`, comments and logic explicitly explain this convention:
    - empty files are stored instead of dead symlinks for packaging stability,
    - filename lists are compared before content.
  - Treat this file as metadata for expected graph shape, not as executable/systemd unit definition.

