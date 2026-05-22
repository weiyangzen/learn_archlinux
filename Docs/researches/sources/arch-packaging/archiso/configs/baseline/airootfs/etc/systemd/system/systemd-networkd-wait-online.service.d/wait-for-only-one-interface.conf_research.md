# Research: sources/arch-packaging/archiso/configs/baseline/airootfs/etc/systemd/system/systemd-networkd-wait-online.service.d/wait-for-only-one-interface.conf

## Purpose
This file is a `systemd` drop-in override for `systemd-networkd-wait-online.service` in the ArchISO baseline airootfs. Its role is to reduce boot-time blocking by making the wait-online phase succeed when at least one network interface is online, instead of requiring all managed links.

## Important Symbols / Configuration
- Service drop-in location:
  - `.../systemd-networkd-wait-online.service.d/wait-for-only-one-interface.conf`
- Unit override mechanics (expected structure in this class of override):
  - `[Service]`
  - `ExecStart=` to clear the original command
  - replacement `ExecStart=...systemd-networkd-wait-online --any` (semantics implied by filename and directory role)
- The filename (`wait-for-only-one-interface`) documents the intent directly.

## Dependencies
- `systemd`
- `systemd-networkd-wait-online.service`
- `systemd-networkd` link state behavior and network unit configuration
- ArchISO boot pipeline (this file is packaged into the live environment rootfs)

## Integration Role
- Lives in ArchISO baseline config under `airootfs`, so it is injected into built ISO images.
- Applies as a drop-in rather than editing the upstream unit file, preserving maintainability and upgrade compatibility.
- Affects early boot ordering for units that depend on `network-online.target`.

## Risks / Caveats
- If downstream consumers assume multiple specific interfaces are up, `--any`-style semantics can mark network online too early.
- In mixed environments (ethernet + wifi + VPN), the first online link may not be the desired route, which can surface race conditions in network-dependent services.
- Behavior can drift if upstream unit defaults change and the override is not reviewed during ArchISO/systemd updates.

## Study Notes
- This is a reliability/performance tradeoff: faster, less fragile boot in live/rescue contexts versus stricter multi-interface readiness guarantees.
- Drop-in design is the correct pattern for packaging-level overrides in systemd-managed images.
- File is small (manifest size: 334 bytes), consistent with a targeted single-purpose override.
