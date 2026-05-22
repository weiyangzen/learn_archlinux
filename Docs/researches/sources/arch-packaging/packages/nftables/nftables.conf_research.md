# Research: sources/arch-packaging/packages/nftables/nftables.conf

## Purpose
Default nftables ruleset shipped as a conservative baseline firewall configuration.

## Important Symbols / Config
- Shebang executes via nft interpreter: `#!/usr/bin/nft -f`.
- Resets pre-existing `inet filter` table via `destroy table inet filter`.
- `input` chain:
  - `policy drop` by default.
  - Accepts established/related traffic, loopback, ICMP/ICMPv6, and SSH (`tcp dport ssh`).
  - Rate-limited reject for host packets; trailing counter rule.
- `forward` chain defaults to `policy drop`.

## Dependencies
- Requires `nft` binary and kernel netfilter support.
- Loaded by packaged systemd unit `nftables.service`.

## Integration Role
Provides out-of-box network filtering policy and serves as the file loaded on service start.

## Risks
- Explicit `destroy table` can remove existing custom table state if reused without adjustment.
- Default policy may block non-SSH inbound services until admins extend rules.
- Mis-edits can lock out remote access.

## Study Notes
- Comments point users to richer examples in `/usr/share/nftables/` and docs examples path.
