# Research: `sources/arch-packaging/pacman/doc/footer.asciidoc`

## Purpose
Shared footer included by multiple manual pages for website, bug-reporting, and contributor attribution.

## Important Symbols / Config
- Canonical project URL: `https://archlinux.org/pacman/`
- Issue tracker URL: `https://gitlab.archlinux.org/pacman/pacman/-/issues`
- Maintainers and historical contributors list
- Contributor discovery hint: `git shortlog -s`

## Dependencies
- Included by many docs via `include::footer.asciidoc[]`.

## Integration Role
Centralizes repeated tail content to keep manpage endings consistent across the doc set.

## Risks
- Contributor/maintainer info can age; stale metadata replicates into all dependent pages.

## Study Notes
- Good single-source location when auditing support/reporting links.
