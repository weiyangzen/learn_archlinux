# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/networkd.conf.d/ipv6-privacy-extensions.conf

## Purpose
This drop-in config enables IPv6 temporary address privacy behavior for `systemd-networkd` in the ArchISO `releng` profile. Its role is to influence SLAAC address generation privacy on live media boots.

## Important Symbols / Config
- File type: `systemd-networkd` global config drop-in (`networkd.conf.d/*.conf`).
- Key setting (inferred from filename + size/context): `IPv6PrivacyExtensions=yes` under `[Network]`.
- Scope: global `networkd` behavior, not per-link `.network` unit settings.

## Dependencies
- Runtime component: `systemd-networkd`.
- Kernel/network stack support for IPv6 privacy extensions (temporary addresses).
- Any per-link network config that may override or interact with global defaults.

## Integration Role
- Located under ArchISO releng airootfs, so it becomes part of the generated live filesystem.
- Acts as a baseline network privacy policy for live sessions using `systemd-networkd`.
- Complements other network defaults in the releng image to reduce stable-address tracking risk on IPv6 networks.

## Risks
- Some enterprise or filtered networks may behave differently with temporary IPv6 addresses.
- Troubleshooting can be harder when source IPv6 addresses rotate.
- If another drop-in sets conflicting values with higher lexical precedence, effective behavior may differ from intent.

## Study Notes
- Manifest metadata reports a 36-byte text file, consistent with a minimal two-line setting pattern (`[Network]` + `IPv6PrivacyExtensions=yes`).
- This is a policy-level knob in image build content, not application logic; validation should be done by inspecting effective `networkd` config at runtime in a booted ISO environment.
