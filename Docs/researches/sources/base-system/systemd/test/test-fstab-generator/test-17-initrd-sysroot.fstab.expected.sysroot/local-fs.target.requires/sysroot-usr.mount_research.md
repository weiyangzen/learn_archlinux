# Research: sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/local-fs.target.requires/sysroot-usr.mount

Source group: `group-009078-c9cc59b62d08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/local-fs.target.requires/sysroot-usr.mount`

- **Purpose**
  - Expected generated mount unit for `/sysroot/usr` in initrd/sysroot test scenario.
  - Verifies `systemd-fstab-generator` output shape for a secondary mount under sysroot.

- **Important symbols / configuration**
  - `[Unit]`
    - `Documentation=man:fstab(5) man:systemd-fstab-generator(8)` ties origin to fstab generator behavior.
    - `SourcePath=/etc/fstab` marks source of generation.
    - `Before=local-fs.target` ensures mount is pulled in before local filesystems target completes.
    - `After=blockdev@dev-sdx2.target` waits for block device availability.
  - `[Mount]`
    - `What=/dev/sdx2`
    - `Where=/sysroot/usr`

- **Dependencies**
  - Explicit ordering on `blockdev@dev-sdx2.target`.
  - No explicit `Requires=` or `fsck` unit here in this expected output.

- **Integration role**
  - Participates in `local-fs.target.requires` set, so it is expected to be required by local-fs path in this test fixture.
  - Complements root sysroot mount by mounting `/usr` inside the sysroot tree.

- **Risks / edge observations**
  - Device path `/dev/sdx2` is test-stable but real-world fragile (naming volatility).
  - Absence of explicit fsck dependency for this mount may be intentional from fstab fields, but could be a boot-risk if assumptions differ.

- **Study notes**
  - Compare with generator rules for when `systemd-fsck@...` is emitted.
  - Check whether ordering against `sysroot.mount` is implied elsewhere in the full expected tree.

---

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected.sysroot/local-fs.target.requires/sysroot.mount`

- **Purpose**
  - Expected generated mount unit for initrd sysroot root mount (`/sysroot`).
  - Validates fsck + block-device ordering for the primary sysroot filesystem.

- **Important symbols / configuration**
  - `[Unit]`
    - `Documentation=...` and `SourcePath=/etc/fstab` indicate generated provenance.
    - `Before=local-fs.target` positions mount in early local-fs sequence.
    - `Requires=systemd-fsck@dev-sdx1.service` makes fsck a hard dependency.
    - `After=systemd-fsck@dev-sdx1.service` enforces fsck completion before mount attempt.
    - `After=blockdev@dev-sdx1.target` ensures device readiness.
  - `[Mount]`
    - `What=/dev/sdx1`
    - `Where=/sysroot`

- **Dependencies**
  - Hard dependency on fsck service for `dev-sdx1`.
  - Ordering dependency on both fsck service and blockdev target.

- **Integration role**
  - Core sysroot mount unit in initrd flow; likely foundational for additional mounts under `/sysroot` (such as `/sysroot/usr`).
  - Being under `local-fs.target.requires` means boot progression expects this mount to succeed.

- **Risks / edge observations**
  - If fsck unit naming or escaping changes, this expectation can fail even if behavior is close.
  - `/dev/sdx1` direct naming is deterministic for test fixtures but not ideal outside controlled environments.

- **Study notes**
  - This file is a good reference for generator logic that adds `Requires+After` for fsck, unlike the sibling `sysroot-usr.mount`.
  - Useful test anchor for initrd boot ordering semantics around sysroot preparation.

