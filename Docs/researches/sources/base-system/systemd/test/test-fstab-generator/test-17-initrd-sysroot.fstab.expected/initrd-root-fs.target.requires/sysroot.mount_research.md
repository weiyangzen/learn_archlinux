# Research: sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-root-fs.target.requires/sysroot.mount

Source group: `group-009082-0a81e044bb4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-fstab-generator/test-17-initrd-sysroot.fstab.expected/initrd-root-fs.target.requires/sysroot.mount`

**Purpose**
- Expected generated mount unit for initrd stage: mounts root device (`/dev/sdx1`) at `/sysroot` before switching to real root.
- Serves as a golden test artifact for `systemd-fstab-generator` behavior with initrd sysroot handling.

**Important symbols / configuration**
- `[Unit]`
  - `Documentation=man:fstab(5) man:systemd-fstab-generator(8)`: links provenance and generator semantics.
  - `SourcePath=/etc/fstab`: ties generated content to fstab origin.
  - `Before=initrd-root-fs.target`: mount must complete before initrd root-fs target.
  - `Requires=systemd-fsck-root.service` + `After=systemd-fsck-root.service`: enforces fsck dependency and ordering.
  - `After=blockdev@dev-sdx1.target`: waits for block device availability.
- `[Mount]`
  - `What=/dev/sdx1`: source block device.
  - `Where=/sysroot`: initrd mountpoint for future pivot/switch-root.

**Dependencies**
- Hard runtime dependency: `systemd-fsck-root.service`.
- Ordering dependency on `blockdev@dev-sdx1.target`.
- Lifecycle integration with `initrd-root-fs.target` via `Before=` and location under `initrd-root-fs.target.requires/`.

**Integration role**
- Validates that generator emits correct mount unit wiring in initrd context, including fsck and block-device ordering.
- Ensures boot graph correctness for early root mount in test suite.

**Risks / edge considerations**
- Uses static device path (`/dev/sdx1`), which is test-friendly but not resilient in real deployments vs UUID/PARTUUID.
- Missing explicit fs type/options in this expected output may hide behavior differences if generator defaults change.
- Tight coupling to unit naming (`blockdev@dev-sdx1.target`) can be brittle if escaping/naming rules evolve.

**Study notes**
- This file reflects expected generator output, not hand-authored production config.
- Useful for tracing how `/etc/fstab` entries become initrd mount units and how systemd encodes boot-time ordering/requirements.

