# Research: `sources/arch-packaging/pacman/doc/asciidoc.conf`

## Purpose
Custom AsciiDoc configuration for pacman docs, primarily adding `linkman:` macro behavior across manpage and HTML outputs.

## Important Symbols / Config
- Defines macro regex for `linkman:command[section]`
- Entity attributes for escaping special characters (`asterisk`, `backtick`, `litdd`, etc.)
- Backend-specific macro rendering:
- `backend-docbook`: emits `<citerefentry>` structure
- `backend-xhtml11`: emits `command.section.html` links
- Manpage docbook header template injects pacman metadata (`source`, `version`, `manual`)
- Compatibility workaround for older `docbook-xsl` versions in listing blocks

## Dependencies
- Consumed by `asciidoc` and `a2x` invocations in `doc/meson.build`.

## Integration Role
Ensures consistent cross-manpage linking and metadata injection in generated docs.

## Risks
- Backend-condition branches are fragile if build backend changes.
- Custom regex macro parsing can break with syntax drift.

## Study Notes
- This file is core to all doc generation; link breakage often traces here first.
