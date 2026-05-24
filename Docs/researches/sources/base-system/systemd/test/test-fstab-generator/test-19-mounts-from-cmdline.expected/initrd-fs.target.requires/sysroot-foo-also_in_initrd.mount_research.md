# Research: sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-fs.target.requires/sysroot-foo-also_in_initrd.mount

Source group: `group-009106-d7e0bbc868aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sysroot-foo-also_in_initrd.mount](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-fs.target.requires/sysroot-foo-also_in_initrd.mount)
- **Purpose:** Expected mount unit output from `systemd-fstab-generator` for an initrd-time mount derived from kernel cmdline (`SourcePath=/proc/cmdline`).
- **Important symbols/config:**
  - `Before=initrd-fs.target` makes this mount part of early initrd filesystem setup.
  - `What=/dev/sdx6` mount source device.
  - `Where=/sysroot/foo/also_in_initrd` target path inside future root; comment notes canonicalization from `/foo/also_in_initrd`.
  - `Options=x-initrd.mount` marks mount semantics for initrd handling.
  - `Requires=` and `After=` on `systemd-fsck@dev-sdx6.service` enforce fsck before mount.
  - `After=blockdev@dev-sdx6.target` waits for device readiness.
- **Dependencies:** `systemd-fsck@dev-sdx6.service`, `blockdev@dev-sdx6.target`, and ordering against `initrd-fs.target`.
- **Integration role:** Validates generator behavior that cmdline-specified mountpoints are relocated under `/sysroot` in initrd and wired into boot ordering/device checks.
- **Risks/edge cases:** Device-node naming (`/dev/sdx6`) is brittle in real systems; ordering failures or missing fsck service would break early boot. Canonicalization correctness is critical to avoid wrong target paths.
- **Study notes:** Compare with related expected files for non-initrd mounts to understand when `x-initrd.mount` and `/sysroot/...` rewriting are applied.

### [sysroot-usr.mount](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/test-fstab-generator/test-19-mounts-from-cmdline.expected/initrd-fs.target.requires/sysroot-usr.mount)
- **Purpose:** Expected generated unit for binding `/sysusr/usr` onto `/sysroot/usr` during initrd stage.
- **Important symbols/config:**
  - `Before=initrd-fs.target` keeps it in early initrd filesystem graph.
  - `What=/sysusr/usr`, `Where=/sysroot/usr`.
  - `Options=bind` indicates bind mount, not a block-backed filesystem mount.
  - No explicit `Requires=systemd-fsck@...` since source is a path, not a raw fs device needing fsck hookup here.
- **Dependencies:** Implicitly depends on source path availability (`/sysusr/usr`) and initrd ordering via `initrd-fs.target`.
- **Integration role:** Ensures `/usr` is available in sysroot via bind mount, supporting split initrd/root layouts tested by fstab-generator cmdline parsing.
- **Risks/edge cases:** If `/sysusr/usr` is absent or late, boot may continue with missing `/sysroot/usr`; bind semantics can hide underlying target contents, so ordering and source correctness matter.
- **Study notes:** Useful contrast case against device-backed mount units: same generator path, different dependency graph due to bind source type.

