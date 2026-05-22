# Research: sources/base-system/bash/po/el.gmo

## Purpose
`el.gmo` is the compiled GNU gettext message catalog for Bash Greek (`el`) localization. It supplies translated runtime strings for command errors, shell builtin output, and interactive/session messages under Greek locale settings.

## File Metadata / Provenance
- Path: `sources/base-system/bash/po/el.gmo`
- Size: `77549` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Catalog count (detected): `482 messages`
- SHA-256: `4e7a21f92e762cd729a81916d2c61e5b9e30492883c8e73234b0e6a525ae2973`
- Header snapshot from catalog:
- `Project-Id-Version: bash-5.1`
- `PO-Revision-Date: 2021-04-12 10:35+0300`
- `Language: el`
- `Plural-Forms: nplurals=2; plural=(n != 1);`

## Important Symbols / Config
- Core content is `msgid` to `msgstr` mapping for Bash translatable strings; this file contains no executable symbols.
- Important embedded locale parameters:
- UTF-8 content encoding metadata.
- Greek pluralization expression via `Plural-Forms`.
- Representative translated domains include invocation help fragments, substitution/parser diagnostics, allocation failure messages, and job/process messaging.

## Dependencies
- Upstream source dependency: `sources/base-system/bash/po/el.po`.
- Build dependency: GNU gettext (`msgfmt` creates `.gmo`; `msgunfmt` used for inspection).
- Runtime dependency: Bash localization loader using system locale + gettext message domain resolution.

## Integration Role
- Participates in the Bash translation bundle in `sources/base-system/bash/po`.
- Intended packaging target is Greek locale message directory for Bash at install time.
- Affects CLI UX only; command semantics and execution logic are unchanged.

## Risks
- Notable staleness risk: header identifies `bash-5.1` and 2021 revision date, older than nearby locale artifacts; this can lead to untranslated newer strings.
- Placeholder safety risk remains for formatted strings (`%s`, `%d`, etc.) if catalog updates are edited incorrectly.
- Missing/partial translations may cause mixed-language output in diagnostics, impacting supportability for Greek users.

## Study Notes
- Size and message-count are substantially lower than `de.gmo`, indicating either older sync point or narrower coverage.
- Sample extraction shows some entries still effectively English or minimally adapted; this aligns with potential template drift.
- Maintenance workflows should prioritize `.po` updates and recompilation rather than direct binary manipulation.
