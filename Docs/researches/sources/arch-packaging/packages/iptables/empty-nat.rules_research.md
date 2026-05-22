# Research: sources/arch-packaging/packages/iptables/empty-nat.rules

## Purpose
Canonical empty `nat` table definition for flush workflows.

## Important symbols/config
- Chains: `PREROUTING`, `INPUT`, `OUTPUT`, `POSTROUTING`, all policy `ACCEPT`.
- Formatted for direct `iptables-restore` ingestion.

## Dependencies
Referenced by flush scripts via `/usr/share/iptables/empty-nat.rules` when NAT table is present.

## Integration role
Ensures NAT rules are explicitly cleared during service stop instead of leaving residual translation state.

## Risks
Unexpected use wipes DNAT/SNAT/masquerade policy and can break connectivity.

## Study notes
Pairs with runtime table discovery in flush scripts, so only active families are reset.
