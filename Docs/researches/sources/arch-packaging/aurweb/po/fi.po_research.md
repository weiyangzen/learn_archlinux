# Research: sources/arch-packaging/aurweb/po/fi.po

## Purpose
Finnish (`fi`) GNU gettext catalog for `aurweb` UI and backend-facing user messages. It localizes strings across legacy PHP pages, Jinja templates, and newer Python/FastAPI modules.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: aurweb`
  - `Language: fi`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Last-Translator: Nikolay Korotkiy <sikmir@disroot.org>, 2018-2019`
- Catalog structure: 527 entries including header, 526 translatable units.
- Completion snapshot: 360 translated, 166 untranslated (~68.4% complete).
- Format-sensitive strings: 66 entries flagged `php-format`; 5 pluralized entries (`msgid_plural`).

## Dependencies
- Runtime i18n stack: GNU gettext-compatible loader in `aurweb`.
- Source references indicate dependency on mixed app layers:
  - `html/*` and `lib/*` (older PHP portions)
  - `templates/*` and `template/*` (templating layer)
  - `aurweb/*` Python modules (routers, scripts, ASGI error paths)

## Integration Role
Acts as an active but incomplete Finnish locale. It is sufficient for partial Finnish UX while still falling back to source language for untranslated strings, especially in newer account/request/error flows near the catalog tail.

## Risks
- Incomplete localization (166 missing translations) causes inconsistent bilingual UI.
- `php-format` entries require placeholder parity; translation updates must preserve specifier order/count.
- One source reference typo is embedded in catalog comments (`templaets/partials/packages/package_metadata.html`), signaling upstream extraction/reference hygiene issues.
- Header `PO-Revision-Date` is very old relative to content, reducing metadata trust for recency auditing.

## Study Notes
- File is UTF-8 text and includes Finnish diacritics normally.
- No `fuzzy` entries detected; untranslated items are explicit empty `msgstr` values.
- Coverage includes both web page chrome and operational notifications (proposal reminders, server errors), so missing strings affect both UI and email/ops-visible messages.
