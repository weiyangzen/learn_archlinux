# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/resolved.conf.d/archiso.conf

## Purpose
Provides an Archiso-specific drop-in for `systemd-resolved` in the releng live environment. The file sets resolver behavior for the generated live ISO rootfs (`airootfs`) without replacing the upstream base config.

## Important Symbols / Config
- Section: `[Resolve]`
- Key: `MulticastDNS=yes`
- Comment header indicates intent: default `systemd-resolved` tuning for Archiso.

## Dependencies
- Runtime dependency on `systemd-resolved` reading drop-ins from `resolved.conf.d`.
- Depends on Archiso build layout where files under `configs/releng/airootfs/etc/...` are copied into the live filesystem.

## Integration Role
- Acts as a narrow override layer in the releng profile.
- Influences hostname/service discovery on local networks in live sessions by enabling mDNS.
- Minimal-scope config: only one resolver option is overridden, leaving other defaults to upstream/system presets.

## Risks
- Enabling mDNS can increase local network exposure (service discovery traffic) in untrusted LANs.
- Behavior differences versus installations that do not enable mDNS may confuse users when moving from live ISO to installed systems.
- If other drop-ins set conflicting `MulticastDNS` values, final behavior depends on drop-in ordering.

## Study Notes
- File is intentionally small (81 bytes) and focused; this suggests deliberate least-change policy.
- Placement under `resolved.conf.d` follows systemd best practice for composable config, avoiding direct edits to main `resolved.conf`.
- For deeper traceability, inspect releng profile packaging scripts that include this `airootfs` tree into the final ISO image.
