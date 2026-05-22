# Research: `sources/base-system/bash/po/fi.gmo`

## Purpose
Compiled GNU gettext message catalog (`.gmo`/MO) for Finnish (`fi`) Bash translations. This is a binary runtime artifact consumed by gettext, not an authoring format.

## Metadata and Provenance
- Path: `sources/base-system/bash/po/fi.gmo`
- Size: `62932` bytes
- File type: `GNU message catalog (little endian), revision 0.0`
- Catalog count (file signature): `410 messages`
- Mode: `-rw-r--r--`
- Mtime: `2026-05-22 12:13:09` (local filesystem timestamp)
- Decoded header (via `msgunfmt`) shows:
  - `Project-Id-Version: bash-4.0`
  - `PO-Revision-Date: 2009-05-09 15:13+0300`
  - `Language: fi`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Lokalize 0.3`
- Decoded structure summary:
  - `msgid=410`
  - `msgstr=411` (includes indexed plural form output)
  - `plural_entries=1`

## Dependencies
- Produced from a Finnish `.po` source using gettext tooling (`msgfmt`).
- Loaded at runtime through Bash gettext domain resolution and locale selection.
- Packaging/install conventions determine final placement under locale directories.

## Integration Role
- Runtime localization payload for Bash in Finnish environments.
- Ships as precompiled i18n data for faster lookup than source `.po`.
- Serves as deployable artifact in base-system packaging, paired with Bash executable/string IDs.

## Risks
- Version staleness: header ties this catalog to `bash-4.0` era translation data, potentially missing newer Bash strings.
- Binary-only review limitation: direct diff/review is harder than `.po`, so provenance checks rely on extraction tools.
- Potential control-character hygiene issues: `msgunfmt` emitted warnings about `\a` and `\r` sequences in messages.

## Study Notes
- This file is readable only through catalog-aware tools (`file`, `msgunfmt`, gettext parsers).
- Presence beside newer-language catalogs (for example, `et.po` with 2025 metadata) suggests mixed recency across locale assets in this tree.
- Best maintenance path is source `.po` refresh + deterministic recompilation, rather than manual binary intervention.
