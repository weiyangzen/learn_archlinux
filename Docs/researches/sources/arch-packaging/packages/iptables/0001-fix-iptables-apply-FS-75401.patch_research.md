# Research: sources/arch-packaging/packages/iptables/0001-fix-iptables-apply-FS-75401.patch

## Purpose
Downstream patch adapting `iptables-apply` defaults to Arch filesystem paths (FS#75401).

## Important symbols/config
- Rewrites defaults from `/etc/network/*` to `/etc/iptables/*` for IPv4 and IPv6 rules and optional run scripts.
- Touches both runtime script `iptables/iptables-apply` and manpage source `iptables/iptables-apply.8.in`.
- Commit metadata: authored by Felix Yan on 2022-07-25.

## Dependencies
Applied in `PKGBUILD::prepare()` via `git apply -3`; build must include this patch in source array.

## Integration role
Keeps helper tooling and docs consistent with packaged systemd units/rules locations.

## Risks
Upstream context drift can cause patch fuzz/failure; path assumptions may diverge if Arch packaging conventions change.

## Study notes
This patch is policy glue, not feature logic; review whenever default rules file locations are revisited.
