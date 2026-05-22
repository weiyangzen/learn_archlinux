# Research: sources/arch-packaging/packages/nftables/nftables.install

## Purpose
Pacman install-script hook used to display post-upgrade operator guidance for behavior changes.

## Important Symbols / Config
- Defines `post_upgrade()` with `vercmp` gate against `1:0.9.9-1`.
- Emits multi-line notice explaining:
  - restart no longer flushes ruleset,
  - config needs delete/flush directives,
  - reload action removal due to restart equivalence.

## Dependencies
- Executes in pacman hook context with `vercmp` available.
- Operationally coupled to service semantics and expected `nftables.conf` structure.

## Integration Role
Mitigates upgrade surprises by surfacing a one-time migration warning to administrators.

## Risks
- Message only appears during qualifying upgrades; fresh installs/users may miss behavioral context.
- Future semantic changes require updating this threshold/message or it becomes stale.

## Study Notes
- Script is intentionally informational; it does not mutate rules or service state.
