# Group Research: group-000034-b45cfb6d1a7d

## Scope Summary
This group covers Archinstall localization infrastructure in `archinstall/locales`: contributor guidance, template catalog, language metadata registry, locale generation/check automation, and one compiled binary message catalog.

## Cross-File Integration
- `locales_generator.sh` is the operational center: extracts `tr(...)` strings from Python, refreshes `base.pot`, merges into `base.po`, and compiles `base.mo`.
- `base.pot` is the canonical translation template consumed by all language-specific `.po` files.
- `languages.json` provides UI-facing language metadata and compatibility hints (native labels, optional console font/dependency markers).
- `README.md` documents the human workflow and console/boot constraints translators must account for.
- `messages.mo` is a compiled gettext artifact in the root locale directory; together with per-language catalogs, it forms runtime translation payloads.

## Major Risks
- Translation drift when `base.pot` or generated `.mo` files are not regenerated after source changes.
- Placeholder-format breakage in translated strings (`python-brace-format` entries) if translators alter format tokens.
- Console font/input limitations for non-Latin scripts can produce usability gaps despite correct translations.
- Root-level `messages.mo` role is less explicit than per-language catalogs and may warrant documentation clarification.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/README.md_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/base.pot_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/languages.json_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/locales_generator.sh_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/locales/messages.mo_research.md`
