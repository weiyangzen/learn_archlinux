# Research: sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/encrypted-var.repart.d/00-root.conf

Source group: `group-008532-ebd12c12c3fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/mkosi/mkosi.initrd.conf/mkosi.extra/usr/lib/encrypted-var.repart.d/00-root.conf`

### Purpose
Defines a `systemd-repart` partition recipe for a `var` partition that is formatted as `ext4` and encrypted, intended for an encrypted `/var` layout in this mkosi/initrd setup.

### Important Symbols / Configuration
- `[Partition]`: `systemd-repart` partition definition section.
- `Type=var`: Marks partition type as `/var`-oriented.
- `Label=varcrypt`: GPT partition label (distinct from filesystem label).
- `UUID=deadbeef-dead-dead-beef-000000000000`: Declared decrypted partition UUID.
  - Inline comments explain this is *not* the same as LUKS UUID and note a derived LUKS UUID: `0d318174-56b0-4d6e-a324-ac1e7e7d235d`.
- `Format=ext4`: Filesystem for decrypted volume.
- `Encrypt=key-file`: Encryption enabled, unlock expected via key file.
- `SizeMinBytes=1G`: Minimum partition size floor.

### Dependencies
- `systemd-repart` semantics for partition creation.
- LUKS-capable tooling/stack for `Encrypt=key-file`.
- Availability/provisioning of the referenced key-file mechanism at boot/build time.
- mkosi image build flow that installs and applies repart drop-ins from this path.

### Integration Role
This file is a repart drop-in under `.../encrypted-var.repart.d/`, so it contributes one partition policy fragment to the image build/initrd pipeline. It encodes the expected encrypted `/var` partition identity and size constraints used by tests/boot logic described in comments.

### Risks / Gotchas
- Static UUID (`deadbeef...`) may be test-specific; reuse outside controlled scenarios can cause identity conflicts.
- Confusion between decrypted partition UUID vs LUKS UUID can break discovery logic.
- `Encrypt=key-file` introduces key material handling risk (placement, permissions, lifecycle).
- `SizeMinBytes=1G` may be insufficient depending on `/var` workload growth.
- `Format=ext4` is fixed; changing filesystem later may require migration logic.

### Study Notes
- The comments are key: they document UUID resolution order and why LUKS UUID matters earlier than decrypted partition UUID.
- Verify how adjacent `.repart.d` files and mkosi config assemble final disk layout, especially naming/UUID expectations in tests and boot-time mount units.

