# Research: sources/base-system/systemd/test/test-fstab-generator/test-12-dev-sdx.expected/initrd-root-fs.target.requires/sysroot.mount

Source group: `group-009059-9df00c1e8e40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-12-dev-sdx.expected/initrd-root-fs.target.requires/sysroot.mount`

### Purpose
Expected unit output for a `systemd-fstab-generator` test case in initrd context. It verifies that kernel-cmdline-derived root mount configuration is translated into a correct `sysroot.mount` unit.

### Important symbols / configuration
- `SourcePath=/proc/cmdline`: indicates generation input came from kernel command line, not static `/etc/fstab`.
- `Before=initrd-root-fs.target`: ensures `/sysroot` mount is ready before initrd root-fs target completes.
- `After=imports.target`: orders mount after import-related setup in initrd.
- `Requires=systemd-fsck-root.service` + `After=systemd-fsck-root.service`: enforces and orders root fsck before mounting.
- `After=blockdev@dev-sdx1.target`: waits for block device availability.
- `[Mount]`:
  - `What=/dev/sdx1`
  - `Where=/sysroot`
  - `Options=ro` (read-only root mount expectation in this scenario)

### Dependencies
- Runtime ordering/requirement links to:
  - `initrd-root-fs.target`
  - `imports.target`
  - `systemd-fsck-root.service`
  - `blockdev@dev-sdx1.target`
- Documentation references:
  - `fstab(5)`
  - `systemd-fstab-generator(8)`

### Integration role
Acts as a golden expected artifact for generator tests. The test harness compares generated unit content against this file to catch regressions in initrd root-device handling, fsck wiring, and unit ordering.

### Risks
- Device naming fragility (`/dev/sdx1`) can be less stable than UUID/LABEL-based addressing in real systems.
- Ordering assumptions (`imports.target`, block device target naming) may change if generator or initrd dependency model evolves.
- Small formatting/ordering differences in generated units can cause brittle test failures even when behavior is equivalent.

### Study notes
- This case is specifically about initrd-time root mount at `/sysroot`, not normal runtime mounts.
- Key behavior under test: generator adds both correctness dependencies (fsck/device) and boot-order constraints.
- Compare with sibling expected files to see variations for UUID/LABEL paths, rw vs ro, and fsck/no-fsck scenarios.

