# Research: sources/arch-packaging/aurweb/po/id_ID.po

## Purpose
Region-specific Indonesian (`id_ID`) gettext catalog for aurweb. Intended to localize the same message domain as `id.po`, but scoped to Indonesia locale code.

## Important Symbols And Config
- PO header:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Language: id_ID`
  - `Plural-Forms: nplurals=1; plural=0;`
- Header metadata still has template defaults:
  - `Last-Translator: FULL NAME <EMAIL@ADDRESS>` (not curated).
- Standard gettext entry forms present (`msgid`, `msgstr`, `msgid_plural`).
- `#, php-format` flags appear throughout and must be kept intact when translated.

## Dependencies
- Consumed by aurweb gettext runtime if locale resolution selects `id_ID`.
- Extracted from mixed application layers (PHP/Python/Jinja paths in comments).
- `msgfmt -c` reports warning on default translator header value; no compilation failure.

## Integration Role
Acts as a locale-specific override/alternative to `id.po`. In practice, with zero translated strings, it currently behaves as an English fallback pointer rather than a usable Indonesian localization.

## Risks
- Zero translation coverage means no effective localization for users mapped to `id_ID`.
- Default header metadata indicates inactive onboarding and weak ownership.
- Divergence risk with `id.po`: if app resolves `id_ID` first, users may see less localization than expected.
- Ongoing template/code extraction updates will keep adding untranslated debt.

## Study Notes
- Size/shape: 2369 lines, ASCII gettext catalog.
- Catalog scale: 526 messages total (`msgfmt --statistics`: 0 translated, 526 untranslated).
- Structural scan: 5 plural groups, 0 fuzzy markers, no obsolete blocks.
- Functionally this file is a scaffold catalog and should be treated as incomplete localization inventory.
