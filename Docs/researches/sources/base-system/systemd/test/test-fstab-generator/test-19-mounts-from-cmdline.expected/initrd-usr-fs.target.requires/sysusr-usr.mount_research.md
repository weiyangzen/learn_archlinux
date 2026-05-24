# Research: sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-usr-fs.target.requires/sysusr-usr.mount

Source group: `group-009109-37e9fd34a7c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-usr-fs.target.requires/sysroot.mount`

- **Purpose**: Expected generator output for an initrd mount unit that mounts the root filesystem at `/sysroot`, derived from kernel cmdline (`SourcePath=/proc/cmdline`).
- **Important symbols / configuration**:
  - `[Unit]`:
    - `Before=initrd-root-fs.target` ensures root mount is ready before initrd root-fs target.
    - `Requires=systemd-fsck-root.service` + `After=systemd-fsck-root.service` forces fsck ordering and requirement.
    - `After=blockdev@dev-sdx1.target` ties start ordering to device readiness.
  - `[Mount]`:
    - `What=/dev/sdx1`
    - `Where=/sysroot`
- **Dependencies**:
  - Hard requirement on `systemd-fsck-root.service`.
  - Ordering dependency on `blockdev@dev-sdx1.target`.
  - Consumed by initrd boot targets (`initrd-root-fs.target` path).
- **Integration role**:
  - Acts as a golden expected file in `test-fstab-generator` validating `systemd-fstab-generator` behavior for cmdline-provided root device in initrd context.
- **Risks / edge cases**:
  - Device names like `/dev/sdx1` are non-persistent in real deployments (tests intentionally use stable fixture text).
  - Small ordering changes in generator logic can break fixture-based tests.
  - Missing options (`Type=`, `Options=`) implies defaults; test scope is focused on dependency graph, not mount tuning.
- **Study notes**:
  - Compare with sibling expected units to understand root vs usr target ordering conventions.
  - Cross-check with `systemd-fstab-generator(8)` semantics for cmdline parsing and initrd target wiring.

### `sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-usr-fs.target.requires/sysusr-usr.mount`

- **Purpose**: Expected generator output for a `/usr` mount unit in initrd, mounting to `/sysusr/usr` from cmdline-derived source.
- **Important symbols / configuration**:
  - `[Unit]`:
    - `Before=initrd-usr-fs.target` aligns with early `/usr` availability requirements.
    - `Requires=systemd-fsck-usr.service` + `After=systemd-fsck-usr.service` enforces fsck gate for usr filesystem.
    - `After=blockdev@dev-sdx5.target` waits for the underlying block device.
  - `[Mount]`:
    - `What=/dev/sdx5`
    - `Where=/sysusr/usr`
- **Dependencies**:
  - Mandatory dependency on `systemd-fsck-usr.service`.
  - Device ordering via `blockdev@dev-sdx5.target`.
  - Participates in `initrd-usr-fs.target` dependency closure.
- **Integration role**:
  - Golden fixture ensuring generator emits correct initrd `/usr` mount unit and dependency ordering when mount info comes from kernel cmdline.
- **Risks / edge cases**:
  - Test brittleness if unit naming or dependency style in generator changes.
  - Assumes split `/usr` layout; behavior differs on merged-root systems.
  - Same non-persistent device naming caveat as above, acceptable for deterministic tests.
- **Study notes**:
  - Useful paired reading with `sysroot.mount` fixture to see parallel structure (`root` vs `usr` fsck service, target, and mountpoint differences).
  - Validate expected ordering constraints against initrd boot transaction design in systemd docs/tests.

