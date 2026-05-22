# Research: sources/arch-packaging/archinstall/archinstall/locales/README.md

## Purpose
Contributor guide for Archinstall localization workflow. It explains translation constraints on Arch ISO console environments, how to add a language, how to update catalogs, and how to compile `.mo` artifacts.

## Important Symbols / Config
- Key commands documented:
  - `mkdir -p <abbr>/LC_MESSAGES/ && touch <abbr>/LC_MESSAGES/base.po`
  - `./locales_generator.sh <lang_abbr>`
  - `setfont LatGrkCyr-8x16`
- References `languages.json` as the source of valid language abbreviations.
- Distinguishes gettext fields:
  - `msgid`: source/default string identifier.
  - `msgstr`: translated value.
- Notes boot-time/password constraints for ASCII-limited contexts (notably GRUB/LUKS input paths).

## Dependencies
- Operational dependency on gettext pipeline driven by `locales_generator.sh`.
- Runtime dependency on available console fonts under `/usr/share/kbd/consolefonts` for non-Latin scripts.
- Mentions optional translation tooling (`poedit`).

## Integration Role
This file is the human-process contract between contributors and the locale build system (`base.pot`, `base.po`, `base.mo`). It reduces translation drift by prescribing regeneration before and after edits.

## Risks
- "Nationalization" heading appears to be a typo for "Internationalization"/"Localization", which may confuse contributors.
- Manual editing of `.po` can introduce syntax/format mismatches if generator/check steps are skipped.
- Non-Latin locales may appear broken on ISO without explicit font setup, causing false bug reports.

## Study Notes
- The doc aligns with the current `locales_generator.sh` workflow (regenerate template, merge, compile).
- Operationally, locale usability depends on both translation content and console/boot input capability.
