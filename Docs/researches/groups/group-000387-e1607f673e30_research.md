# Group Research: group-000387-e1607f673e30

## Scope Summary
This group covers mkinitcpio udev packaging components for early-boot block-device handling:
- A memdisk-specific udev rule for stable symlink generation.
- An LVM/DM/MD/loop-aware udev rule for controlled PV scanning and activation.
- The Meson sub-build file that installs these rules into mkinitcpio’s udev directory.

## Cross-File Integration
- `udev/meson.build` is the build-time entry point that installs both rule files into `initcpio_libdir/udev`.
- `01-memdisk.rules` addresses specialized memdisk block devices at early rule priority.
- `69-dm-lvm.rules` handles higher-level storage activation logic later in rule ordering, relying on blkid and LVM tooling.
- Together, they contribute to initramfs device readiness and deterministic naming for boot workflows.

## Per-File Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/udev/01-memdisk.rules_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio/udev/69-dm-lvm.rules_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio/udev/meson.build_research.md`

## Notes
All manifest-listed files were readable text files; no binary/unreadable provenance-only report was needed.
