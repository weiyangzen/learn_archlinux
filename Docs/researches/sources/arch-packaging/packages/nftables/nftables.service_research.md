# Research: sources/arch-packaging/packages/nftables/nftables.service

## Purpose
Systemd unit that applies nftables rules from `/etc/nftables.conf` during boot/service start.

## Important Symbols / Config
- Unit ordering: `Wants=network-pre.target`, `Before=network-pre.target`.
- Service mode: `Type=oneshot`.
- Start command: `ExecStart=/usr/bin/nft -f /etc/nftables.conf`.
- Enablement target: `WantedBy=multi-user.target`.

## Dependencies
- Requires `systemd`, nft executable path, and valid `/etc/nftables.conf` syntax.
- Config file provided by this package as backup-managed file.

## Integration Role
Boot-time firewall activation point; ties packaged default config and nft binary into system lifecycle.

## Risks
- Syntax/runtime errors in config can fail service startup and leave expected policy unapplied.
- No dedicated reload command in unit; operational model depends on re-running oneshot start.

## Study Notes
- Minimal unit design aligns with install-script note that reload behavior was removed.
