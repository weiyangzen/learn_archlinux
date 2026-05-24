# Research: sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-fs.target.requires/sysroot-usr.mount

Source group: `group-009080-daff5f25243c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-fs.target.requires/sysroot-usr.mount`

### Purpose
Expected generated `systemd` mount unit for initrd stage, validating that an `/etc/fstab` entry becomes a bind mount of `/sysusr/usr` onto `/sysroot/usr` before `initrd-fs.target`.

### Important Symbols / Configuration
- Header comment: indicates unit is generator output (`systemd-fstab-generator`).
- `[Unit]`
  - `Documentation=man:fstab(5) man:systemd-fstab-generator(8)`: traceability to source semantics.
  - `SourcePath=/etc/fstab`: links generated unit to input file.
  - `Before=initrd-fs.target`: ordering requirement in early boot.
- `[Mount]`
  - `What=/sysusr/usr`: source path.
  - `Where=/sysroot/usr`: mount target under future root.
  - `Options=bind`: bind-mount semantics (same filesystem subtree re-exposed).

### Dependencies
- `systemd-fstab-generator` behavior.
- `initrd-fs.target` boot transaction ordering.
- Presence/validity of `/sysusr/usr` and `/sysroot/usr` paths in initrd environment.
- Implied `.mount` unit activation via `initrd-fs.target.requires/` placement.

### Integration Role
Acts as a golden expected artifact in a generator test case (`test-17-initrd-sysroot.fstab.expected`), ensuring stable unit content and ordering for initrd sysroot `/usr` setup logic.

### Risks / Fragility
- String-exact expectation can break on benign generator output changes (ordering/format tweaks).
- Hardcoded paths make test sensitive to initrd layout assumptions.
- If generator defaults evolve (extra directives/options), expectation may drift.

### Study Notes
- This file is not runtime config; it is a test oracle.
- Key behavior under test: fstab-to-mount-unit translation plus correct early-boot ordering.
- Compare with neighboring expected units in same test directory to infer full scenario coverage (e.g., root, usr split, requires/wants relationships).

