# Research: sources/arch-packaging/archinstall/docs/help/discord.rst

## Purpose
This RST help page documents the official `archinstall` Discord community entry point, expected conduct, and two notable role workflows (`@Party Animals` and `@Contributors`).

## Important Symbols / Config
- RST anchor: `.. _help.discord:` for internal docs cross-referencing.
- External links:
  - Contributors graph on GitHub.
  - Invite URL: `https://discord.gg/aDeMffrxNg`.
- Role commands/process:
  - Release notifications via `@Party Animals` and `#Release Party`.
  - Contributor role verification via `!verify`.

## Dependencies
- Depends on Sphinx/reStructuredText rendering conventions used by Archinstall docs.
- Operationally depends on Discord server availability and stable invite link.
- Social-process dependency on maintainers/moderators handling role verification.

## Integration Role
- Fits into the `docs/help/` documentation set as a support-onramp page.
- Complements issue-reporting documentation by routing quick-help traffic to chat support.

## Risks
- Invite link or channel/role names can drift and become stale.
- The documented verification command (`!verify`) may change if bot tooling changes.
- Social support expectations may exceed available contributor bandwidth.

## Study Notes
- Content scope is intentionally narrow: discoverability and etiquette, not troubleshooting.
- Keep synchronized with Discord governance changes to avoid onboarding friction.
