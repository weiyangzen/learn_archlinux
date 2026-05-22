# Research: `sources/arch-packaging/archinstall/archinstall/locales/el/LC_MESSAGES/base.po`

## Purpose
Greek translation source catalog for `archinstall` (`gettext` PO format). Maintainers edit this file; build tooling merges from `base.pot` and compiles it into `base.mo`.

## Important Symbols / Config
- Header fields:
  - `Language: el`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.1`
- Domain/file naming contract: must remain `base.po` under `el/LC_MESSAGES/` for generator/runtime conventions.
- Message style convention in repo: `tr('...{}').format(...)` (generator `check` command explicitly rejects `tr(f'...')`).

## Structural Findings (full-file parse)
- File size: `77093` bytes (`2395` lines).
- Parsed message blocks with `msgid`: `674` total (1 header + 673 active messages).
- Translation state:
  - Non-empty translations: ~`479`
  - Empty `msgstr`: `194`
  - `#, fuzzy` flagged entries: `209`
- Plurals: no `msgid_plural` entries detected in this file snapshot.
- Source reference comments (`#:`) are absent, consistent with repo generation option `xgettext --no-location`.

## Dependencies
- Upstream extractor/template: `sources/arch-packaging/archinstall/archinstall/locales/base.pot`.
- Build/update script: `sources/arch-packaging/archinstall/archinstall/locales/locales_generator.sh`.
  - Uses `msgmerge` for updates and `msgfmt` for compilation.
- Runtime consumer: `sources/arch-packaging/archinstall/archinstall/lib/translationhandler.py` (loads compiled `.mo`, computes translation coverage).

## Integration Role
- Authoring layer for Greek localization across installer flows (disk, bootloader, networking, audio, locale/timezone, profile selection, etc.).
- Indirectly determines language completion percentage shown in UI once compiled and loaded.
- Enables Greek rendering path together with language metadata (`languages.json`) and optional console font mapping.

## Risks
- Coverage gap: `194` untranslated entries plus `209` fuzzy entries can cause fallback to English or inconsistent phrasing.
- Placeholder consistency issues: automated scan found `35` entries where placeholder tokens differ between `msgid` and `msgstr` (examples include missing `{}` or added `{}`), creating runtime formatting-risk surface.
- Context loss for translators: no `#:` source locations, so ambiguous strings are harder to disambiguate and keep semantically correct.
- Silent semantic regressions: `msgfmt --check` validates syntax, not correctness of token semantics or installer-specific terminology.

## Study Notes
- Validation run: `msgfmt --check` passed for this file.
- Recompiled output size matched checked-in binary (`40162` bytes), indicating current `.po` and `.mo` are in sync at artifact level.
- High-impact terms present include hardware access prompts (Hyprland/Sway), partitioning/LVM/Btrfs flows, bootloader choice, encryption prompts, and locale/timezone/network settings.
