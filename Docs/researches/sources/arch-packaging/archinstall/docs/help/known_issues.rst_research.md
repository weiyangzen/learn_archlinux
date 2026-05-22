# Research: sources/arch-packaging/archinstall/docs/help/known_issues.rst

## Purpose
This page enumerates recurring `archinstall` failure patterns that are mostly external to the installer itself (network/time sync, keyring sync, architecture constraints, AUR policy boundaries), and provides practical workarounds plus policy context.

## Important Symbols / Config
- RST anchor: `.. _help.known_issues:`.
- Major issue sections and references:
  - Time sync stall (`#2144`) and `--skip-ntp` bypass.
  - Keyring WKD sync stall (`#2679`) and `--skip-wkd` bypass.
  - Nvidia package gaps (`#2002`) with `linux-headers` + `nvidia-dkms` guidance.
  - Non-`x86_64` limitations (`#1686`, `#2185`).
  - Outdated keyring behavior (`#2213`).
  - AUR unsupported policy + plugin-based opt-in examples.
- Key operational commands/config called out:
  - `timedatectl show`
  - `systemctl show ... archlinux-keyring-wkd-sync.*`
  - keyring recovery commands (`pacman-key --init`, `--populate`, `pacman -Sy archlinux-keyring`)
  - `/etc/systemd/timesyncd.conf`

## Dependencies
- Runtime dependencies outside archinstall:
  - `systemd-timesyncd` service health and network reachability.
  - GPG key infrastructure and keyservers.
  - Arch ISO freshness relative to key expiry timeline.
  - Arch package ecosystem policy (official repos vs AUR).
- Documentation dependencies:
  - Linked GitHub issues and Arch/ArchWiki package references.

## Integration Role
- Serves as a high-value triage map for predictable installer support incidents.
- Bridges user expectations with project scope boundaries (what archinstall can and cannot fix).
- Connects to plugin extensibility (`archinstall --plugin`) as controlled escape hatch for unsupported AUR usage.

## Risks
- Workarounds involving `--skip-ntp` / `--skip-wkd` can mask root causes and lead to signature or trust failures later.
- Referenced upstream service behavior may change, making command guidance stale.
- Plugin/AUR examples can encourage unsupported paths that increase installation variance.
- Links to exact source lines or issue threads can age quickly.

## Study Notes
- The document is both technical and governance-oriented; policy statements are as important as commands.
- Re-check this page whenever upstream keyring/timesync behavior changes, since many failures are timing/network dependent.
- Strong indicator of installer support philosophy: prefer exposing constraints over embedding brittle automated workarounds.
