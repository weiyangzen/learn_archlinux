# Research: sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/modules-load.d/mdadm-workaround.conf

Source group: `group-008495-07472989f872`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.extra/usr/lib/modules-load.d/mdadm-workaround.conf`

### Purpose
Forces early loading of the kernel `md_mod` module to avoid an `mdadm-4.5` + `linux-6.18` failure where `mdadm --create` cannot access `legacy_async_del_gendisk` and aborts module parameter init.

### Important symbols / configuration
- `md_mod` (only active line): module name consumed by `systemd-modules-load`.
- Inline comments document:
  - Repro symptom (`mdadm: init md module parameters fail`)
  - Debian bug: `#1125390`
  - Upstream fix PR: `mdadm` PR `#228`

### Dependencies
- `systemd-modules-load` reading `*.conf` under `/usr/lib/modules-load.d/`.
- Kernel providing `md_mod`.
- `mdadm` userspace behavior around RAID creation.

### Integration role
This file sits in mkosi “extra” image content, so built images pre-load `md_mod` during boot, making RAID setup workflows resilient on affected mdadm/kernel combinations.

### Risks
- Workaround may become stale after mdadm with PR `#228` is widely shipped.
- Unconditional module load adds minor boot/module footprint.
- If `md_mod` is unavailable in a target kernel, boot logs may contain module-load warnings.

### Study notes
- Track distro mdadm version adoption of PR `#228`; remove workaround when no longer needed.
- Validate by testing `mdadm --create` on affected and fixed versions with/without this file.
- Keep the bug/PR references: they are the key provenance for future cleanup.

