# Research: `asciidoc.conf`

## Source Metadata
- Path: `sources/arch-packaging/arch-install-scripts/doc/asciidoc.conf`
- Size: 858 bytes
- Type: text (Asciidoc configuration)

## Purpose
Defines documentation build-time Asciidoc behavior for manpage linking and character escaping, mainly via a custom `linkman:` inline macro used across the docs.

## Important Symbols / Config
- Macro pattern registration:
  - `(?su)[\\]?(?P<name>linkman):(?P<target>\\S*?)\\[(?P<attrlist>.*?)\\]=`
- Attribute escapes:
  - Includes escaped values for `asterisk`, `plus`, `caret`, square brackets, backslash, tilde, apostrophe, backtick, and literal double-dash (`litdd`).
- Backend-specific rendering:
  - `backend-docbook`: emits `<citerefentry>` structure.
  - `backend-xhtml11`: emits `<a href=\"{target}.{0}.html\">...`.

## Dependencies
- Consumed by Asciidoc toolchain during documentation rendering.
- Coupled to source docs that invoke `linkman:command[section]` (for example, command man pages in the same folder).

## Integration Role
- Central formatting glue for cross-manpage references in this doc set.
- Keeps output consistent across at least two backends (`docbook` and `xhtml11`).

## Risks / Caveats
- Regex/macro changes can silently break link generation across all man pages.
- Backend-specific blocks mean unsupported/new backends may lose correct `linkman` rendering unless extended.

## Study Notes
- This file is low size but high leverage: tiny changes have broad documentation impact.
- Good candidate for snapshot tests in documentation CI (macro expansion checks by backend).
