# Research: sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-usr-fs.target.requires/sysusr-usr.mount

Source group: `group-009083-dd242c468d12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-usr-fs.target.requires/sysroot.mount`

**Purpose**
- Expected generated mount unit for initrd stage, mounting root-like device at `/sysroot` from `/etc/fstab` input.
- Used by `test-fstab-generator` to verify `systemd-fstab-generator` output and ordering semantics.

**Important symbols / configuration**
- `[Unit]`
- `SourcePath=/etc/fstab`: traces generation origin.
- `Before=initrd-root-fs.target`: ensures `/sysroot` mount is ready before root-fs target in initrd flow.
- `Requires=systemd-fsck-root.service` + `After=systemd-fsck-root.service`: hard dependency and ordering on root fs check.
- `After=blockdev@dev-sdx1.target`: waits for block device availability.
- `[Mount]`
- `What=/dev/sdx1`
- `Where=/sysroot`

**Dependencies**
- Explicit: `systemd-fsck-root.service`, `blockdev@dev-sdx1.target`.
- Implicit: initrd target graph (`initrd-root-fs.target`) and fstab-generator behavior.

**Integration role**
- Connects fstab parsing to early-boot unit graph.
- Validates that root mount in initrd gets both fsck coupling and correct pre-target ordering.

**Risks / edge cases**
- Device-path coupling (`/dev/sdx1`) is brittle outside controlled test contexts.
- Ordering regressions could break initrd boot sequencing (mount too late/too early).
- Missing/renamed fsck service behavior would invalidate expected dependency shape.

**Study notes**
- Compare with non-initrd generator tests to isolate initrd-specific ordering rules.
- Track why root mount gets `Requires=systemd-fsck-root.service` while other mounts may not.
- Useful anchor for understanding generator translation from fstab entry to mount+target orchestration.

---

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-usr-fs.target.requires/sysusr-usr.mount`

**Purpose**
- Expected generated mount unit for initrd `/usr`-related mount (`/sysusr/usr`) in the same test fixture.
- Verifies generator output for initrd-usr target requirements.

**Important symbols / configuration**
- `[Unit]`
- `SourcePath=/etc/fstab`
- `Before=initrd-usr-fs.target`: mount must be established before initrd usr-fs target.
- `After=blockdev@dev-sdx2.target`: waits for backing block device.
- `[Mount]`
- `What=/dev/sdx2`
- `Where=/sysusr/usr`

**Dependencies**
- Explicit: `blockdev@dev-sdx2.target`.
- Target coupling: ordered before `initrd-usr-fs.target`.

**Integration role**
- Models generator behavior for usr filesystem availability during initrd.
- Complements `sysroot.mount` by covering separate device/mountpoint and target (`initrd-usr-fs.target` vs `initrd-root-fs.target`).

**Risks / edge cases**
- Same synthetic device-name brittleness (`/dev/sdx2`) if reused outside test harness.
- If ordering against `initrd-usr-fs.target` regresses, usr availability in initrd could fail.

**Study notes**
- Notably lacks fsck dependency in this expected output; useful for studying generator policy differences between root and usr mounts in this scenario.
- Good comparison point with `sysroot.mount` for dependency asymmetry and boot-graph minimality.

