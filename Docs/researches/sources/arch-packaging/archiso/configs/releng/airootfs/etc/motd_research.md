# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/motd

## Purpose
Displays login-time guidance for installing Arch Linux in the live ISO environment.

## Important Symbols / Config
- Text includes:
  - Installation guide URL: `https://wiki.archlinux.org/title/Installation_guide`
  - Network hints: `iwctl` (Wi-Fi), `mmcli` (WWAN), DHCP auto behavior note
  - Convenience command mention: `Installation_guide`
- Contains ANSI escape sequences for colored branding/output.
- File type: ASCII text with escape sequences
- Size: 748 bytes

## Dependencies
- Displayed by login/session stack honoring `/etc/motd`.
- Assumes referenced commands/utilities are present in releng image.
- Relies on terminal ANSI color support for intended visual rendering.

## Integration Role
Acts as immediate operator onboarding in the live shell, reducing install friction and directing users to canonical docs.

## Risks
- If utilities or workflow change, message can become stale and misleading.
- Escape-sequence-heavy formatting may render poorly in limited terminals or logs.
- External URL dependency requires network access for full guide.

## Study Notes
- Strongly curated first-run UX artifact, not just decorative text.
- Prioritizes connectivity and documentation access as first installation steps.
