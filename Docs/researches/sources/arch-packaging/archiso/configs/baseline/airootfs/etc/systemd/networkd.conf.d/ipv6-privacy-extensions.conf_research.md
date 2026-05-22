# Research: sources/arch-packaging/archiso/configs/baseline/airootfs/etc/systemd/networkd.conf.d/ipv6-privacy-extensions.conf

## Purpose
Provides a drop-in `systemd-networkd` baseline setting that enables IPv6 privacy extension addressing in the live Archiso environment.

## Important Symbols / Config
- `[Network]`: section targeting global network defaults interpreted by `networkd`.
- `IPv6PrivacyExtensions=yes`: requests use of temporary IPv6 addresses (RFC 4941 style) for outbound connections, reducing stable interface identifier exposure.

## Dependencies
- Consumed by `systemd-networkd` via drop-in directory `networkd.conf.d`.
- Effective behavior depends on kernel IPv6 support and interfaces managed by networkd.
- Final runtime result can be influenced by per-link `.network` files or other drop-ins with higher lexical precedence.

## Integration Role
- Part of `archiso/configs/baseline` airootfs defaults; applied in the live ISO root filesystem before first boot.
- Contributes to network privacy posture of baseline media without changing specific per-interface definitions.

## Risks
- Temporary IPv6 addressing can complicate host-based allowlists, auditing, or troubleshooting that expects stable source addresses.
- If another drop-in overrides `IPv6PrivacyExtensions`, expected privacy behavior may silently differ from this file.
- Some networks or tooling may behave unexpectedly when source addresses rotate.

## Study Notes
- File is intentionally minimal (single setting) and high leverage.
- For behavior verification, inspect merged `systemd-networkd` config order and runtime address flags on active interfaces.
