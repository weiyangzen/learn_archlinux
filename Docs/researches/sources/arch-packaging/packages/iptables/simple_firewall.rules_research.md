# Research: sources/arch-packaging/packages/iptables/simple_firewall.rules

## Purpose
Example conservative IPv4 filter policy template intended as a quick starting firewall.

## Important symbols/config
- Base policies: `INPUT DROP`, `FORWARD DROP`, `OUTPUT ACCEPT`.
- Explicit allows: ICMP, `RELATED,ESTABLISHED`, and loopback traffic.
- Reject behavior: TCP reset for TCP, ICMP port/proto unreachable for UDP/other.

## Dependencies
Distributed in `/usr/share/iptables` and symlinked into `/etc/iptables` as an optional sample, not auto-enabled by units.

## Integration role
Documentation-grade operational scaffold users can copy/adapt into active `/etc/iptables/iptables.rules`.

## Risks
No explicit IPv6 equivalent and limited service allowances; adopting unchanged can block required inbound services.

## Study notes
Useful as pedagogical baseline showing chain policy + explicit stateful exceptions + protocol-specific reject semantics.
