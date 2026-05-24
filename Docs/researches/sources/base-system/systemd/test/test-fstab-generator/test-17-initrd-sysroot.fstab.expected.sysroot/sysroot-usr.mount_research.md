# Research: sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/sysroot-usr.mount

Source group: `group-009077-f7985fb86e71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sysroot-usr.mount` (test-17 initrd sysroot expected output)

- **Purpose**
  - Expected generated mount unit for `/usr` inside initrd sysroot flow: mounts `/dev/sdx2` at `/sysroot/usr`.
  - Verifies `systemd-fstab-generator` transforms an `/etc/fstab` entry into a `.mount` unit with correct ordering.

- **Important symbols/configuration**
  - `[Unit]`
    - `Documentation=man:fstab(5) man:systemd-fstab-generator(8)` links provenance.
    - `SourcePath=/etc/fstab` ties unit to original config source.
    - `Before=local-fs.target` ensures mount is ready before local filesystems target.
    - `After=blockdev@dev-sdx2.target` waits for block device availability.
  - `[Mount]`
    - `What=/dev/sdx2`
    - `Where=/sysroot/usr`

- **Dependencies**
  - Explicit ordering dependency on `blockdev@dev-sdx2.target`.
  - No explicit `Requires=` or fsck unit here, unlike root sysroot mount.

- **Integration role**
  - Part of test fixture asserting generator behavior for split sysroot + `/usr` mounts during early boot/initrd.

- **Risks**
  - Uses unstable device path (`/dev/sdx2`) in fixture terms; real systems typically rely on UUID/LABEL.
  - Missing explicit fsck dependency may be intentional but could be fragile if assumptions change in generator logic.

- **Study notes**
  - Compare with `sysroot.mount` to understand when generator adds `systemd-fsck@...` and `Requires=`.
  - Check corresponding input fstab in test to map exact rule triggers.

---

### `sysroot.mount` (test-17 initrd sysroot expected output)

- **Purpose**
  - Expected generated mount unit for initrd sysroot root mount: mounts `/dev/sdx1` at `/sysroot`.
  - Validates root-like sysroot entry gets fsck integration and device ordering.

- **Important symbols/configuration**
  - `[Unit]`
    - `SourcePath=/etc/fstab`
    - `Before=local-fs.target`
    - `Requires=systemd-fsck@dev-sdx1.service`
    - `After=systemd-fsck@dev-sdx1.service`
    - `After=blockdev@dev-sdx1.target`
  - `[Mount]`
    - `What=/dev/sdx1`
    - `Where=/sysroot`

- **Dependencies**
  - Hard dependency on `systemd-fsck@dev-sdx1.service`.
  - Ordered after both fsck service and block device target.

- **Integration role**
  - Core expected output for initrd handoff path where sysroot must be checked and mounted before progressing to local filesystem target.

- **Risks**
  - Test can regress if naming/escaping rules for `systemd-fsck@...` units change.
  - Ordering subtleties (`Requires` + `After`) are critical; small generator changes can alter boot semantics.

- **Study notes**
  - This file demonstrates generator policy difference between primary sysroot and nested `/usr`.
  - Useful reference when auditing early-boot mount ordering and fsck coupling in generator tests.

