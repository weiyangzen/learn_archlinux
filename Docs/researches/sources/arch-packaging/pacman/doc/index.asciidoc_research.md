# Research: `sources/arch-packaging/pacman/doc/index.asciidoc`

## Purpose
Project homepage document for pacman, covering history, release timeline, documentation index, development workflow, and contribution paths.

## Important Symbols / Config
- Page attributes: `:stylesheet: stylesheets/asciidoc.css`, `:toc:`
- Historical milestones through pacman 7.x (including download sandboxing in 7.0)
- Comprehensive release table from 1.0 through 7.1.0
- Build-from-source quickstart: `meson`, `ninja`, install steps
- Pointers to gitlab repo, mailing list, NEWS, HACKING, translation/help docs

## Dependencies
- Uses `linkman:` macro and regular AsciiDoc links.
- Built as HTML site page by `doc/meson.build`.

## Integration Role
Top-level orientation entry for users and contributors; anchors navigation to manpages and development resources.

## Risks
- Release timeline and links require ongoing maintenance; stale data can mislead users.

## Study Notes
- This file is effectively the narrative index for the entire `doc/` subtree.
