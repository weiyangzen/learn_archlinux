# Research: sources/base-system/bash/po/de.gmo

## Purpose
`de.gmo` is the compiled GNU gettext message catalog for Bash German (`de`) localization. It provides runtime translations for shell diagnostics, help text, and interactive prompts when the process locale resolves to German.

## File Metadata / Provenance
- Path: `sources/base-system/bash/po/de.gmo`
- Size: `182342` bytes
- Type: `GNU message catalog (little endian), revision 0.0`
- Catalog count (detected): `582 messages`
- SHA-256: `e5f534536b7a2a8f84f66a62fe32240a6d7d22873db56d84ba69cef93ddaecf8`
- Header snapshot from catalog:
- `Project-Id-Version: bash 5.3-rc2`
- `PO-Revision-Date: 2025-06-07 21:16+0200`
- `Language: de`
- `Plural-Forms: nplurals=2; plural=(n != 1)`

## Important Symbols / Config
- This binary catalog maps `msgid` source strings to German `msgstr` translations used across Bash subsystems (parser errors, builtins, job control, readline-related messages, malloc/assert diagnostics).
- High-impact locale config embedded in header:
- `Content-Type: text/plain; charset=UTF-8`
- `Plural-Forms` rule for German pluralization.
- Runtime symbol linkage is string-key based through gettext domains; no callable code symbols are defined in this artifact.

## Dependencies
- Upstream source dependency: `sources/base-system/bash/po/de.po` (human-edited translation source compiled into this `.gmo`).
- Build/tooling dependency: GNU gettext toolchain (`msgfmt` for compilation; `msgunfmt` for reverse inspection).
- Runtime dependency: Bash i18n integration (`gettext`/locale resolution, message domain loading under locale directories during packaging/install).

## Integration Role
- Part of Bash `po/` translation set alongside many sibling locales (`*.po` and `*.gmo`).
- Expected to be installed as locale message data in package layout (typically under `.../locale/de/LC_MESSAGES/` with Bash text domain naming).
- Operationally non-executable; it influences only user-facing text and localization behavior.

## Risks
- Version skew risk: header indicates `bash 5.3-rc2`; if runtime Bash sources diverge, untranslated or stale strings can appear.
- Placeholder integrity risk: translated strings containing format specifiers (`%s`, `%d`, `%lu`) must remain structurally correct to avoid malformed output.
- Packaging risk: incorrect install path or domain naming causes silent fallback to untranslated English text.

## Study Notes
- Compared with `el.gmo`, this catalog is larger and contains more messages (582 vs 482), suggesting broader translation coverage or newer template sync.
- Quick spot checks show mixed translation completeness (some English fallbacks still present), which is typical for large catalogs and worth validating during release QA.
- Because this is a binary catalog, review and diff workflows should operate on the paired `.po` source for maintainability.
