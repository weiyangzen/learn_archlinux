# Research: sources/arch-packaging/aurweb/po/nl.po

## Purpose
Dutch gettext catalog (`nl`) for `aurweb`, covering user interface and operational strings across account, package, request, and moderation flows.

## Important symbols/config
- File type: GNU gettext PO.
- Header config:
  - `Project-Id-Version: aurweb`
  - `Language: nl`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Last-Translator: Heimen Stoffels <vistausss@fastmail.com>, 2021-2022`
- Structure/volume:
  - ~527 translation entries.
  - 5 pluralized msgids.
  - `msgctxt`: none.
  - `msgfmt --statistics`: `499 translated`, `27 untranslated`.

## Dependencies
- Runtime: aurweb gettext machinery (`.po` -> `.mo` compile/load).
- Referenced by strings emitted from `html/*`, `template/*`, `lib/*`, and `scripts/notify.py`.
- Depends on translator discipline for format specifiers and HTML-markup placeholders embedded in msgids.

## Integration role
High-coverage locale for Dutch users; likely near-production quality localization for most common flows (dashboard, package search/details, requests, comments, account management).

## Risks
- Remaining untranslated entries (27) cluster around governance/role wording and some long guidance texts, which can cause mixed-language pages.
- Legacy header revision timestamp (`PO-Revision-Date: 2011`) does not reflect actual active maintenance period.
- Placeholder fidelity remains a standing risk in long interpolated strings with `%s` pairs.

## Study notes
- Compared to other files in this group, `nl` has the best completion and appears actively curated most recently.
- Common untranslated leftovers include Package Maintainer phrase variants and select policy/help paragraphs.
- Good baseline locale for terminology reference when filling missing strings in lower-coverage catalogs.
