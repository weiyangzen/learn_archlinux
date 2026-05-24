# Research: sources/base-system/exfatprogs/tests/unused-dentries/exfat.img.tar.xz

Source group: `group-002046-46c6f9a46642`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/exfatprogs/tests/unused-dentries/exfat.img.tar.xz`

- **Purpose**: Prebuilt corrupted exFAT test fixture for the `unused-dentries` fsck scenario. This is data-only (no executable logic), used to reproduce a specific on-disk corruption state.
- **Observed format/content**:
  - XZ-compressed tar archive (`CRC64`).
  - Archive contains exactly one file: `exfat.img`.
  - `exfat.img` size is `33,554,432` bytes (`32 MiB`).
  - Boot sector bytes include `EXFAT` signature (`xxd` confirms).
- **Important symbols/configuration (integration-facing)**:
  - The test harness uses fixed image name `IMAGE_FILE=exfat.img` in [test_fsck.sh](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh:5).
  - Any directory containing `exfat.img.tar.xz` is auto-discovered as a testcase in [test_fsck.sh](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh:21).
  - Fixture is extracted via `tar -xf` before running fsck in [test_fsck.sh](/home/sansha/Github/learn_archlinux/sources/base-system/exfatprogs/tests/test_fsck.sh:39).
- **Dependencies**:
  - Runtime tools: `tar` with xz support, shell environment, `fsck.exfat`; optional `losetup` path if loop devices are enabled in harness.
  - No code-level imports; dependency is purely on external test runner behavior.
- **Integration role**:
  - Acts as deterministic input for repository-wide fsck regression tests alongside peer fixtures (`bad_*`, `loop_chain`, etc.).
  - Enables reproducible corruption detection/repair validation in the shared harness flow.
- **Risks / maintenance concerns**:
  - Binary fixture is opaque in code review; corruption semantics are not self-describing.
  - Any accidental re-generation can silently change behavior; should be guarded by checksum tracking.
  - Tooling variability (`tar`/xz support) can break extraction in minimal environments.
- **Study notes**:
  - File metadata: about `13 KiB` compressed, `32 MiB` uncompressed (`xz -l`), SHA-256: `2a3b95e257734754a698421c5834e083301ff3414a16d6c9ef908b89b0d14ead`.
  - Local folder currently contains only this fixture file, so scenario semantics likely live in upstream test naming (`unused-dentries`) and fsck behavior rather than companion scripts.

