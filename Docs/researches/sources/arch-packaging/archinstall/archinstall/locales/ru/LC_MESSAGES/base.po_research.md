# Research: sources/arch-packaging/archinstall/archinstall/locales/ru/LC_MESSAGES/base.po

## Purpose
Authoritative Russian translation source for `archinstall` gettext domain `base`. Maintainers edit this text catalog; build scripts merge it with `base.pot` and compile `base.mo` for runtime use.

## Important Symbols / Config
- Header fields:
- `Language: ru`
- Russian plural rule: `nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<12 || n%100>14) ? 1 : 2);`
- Generator metadata: `X-Generator: Poedit 3.5`
- Catalog structure stats (full-file parse + gettext checks):
- Size: `77172` bytes, `1929` lines
- `msgid`: `572`, `msgstr`: `572`
- `fuzzy` entries: `53`
- `untranslated` entries: `2`
- `python-brace-format` flagged entries: `24`
- SHA-256: `2803e702bebf2396a20a83a22f63e0cf34cca01c11ec4959832c1d90f3c2df83`

## Dependencies
- Build/update pipeline: `sources/arch-packaging/archinstall/archinstall/locales/locales_generator.sh`
- `msgmerge` updates against `locales/base.pot`
- `msgfmt` compiles to `LC_MESSAGES/base.mo`
- Runtime loader: `archinstall/lib/translationhandler.py` (`gettext.translation('base', ...)`).
- Upstream source strings: all Python `tr('...')` calls extracted by `xgettext`.

## Integration Role
- Central locale input for Russian UX across menus, disk/network prompts, profiles, and post-install options.
- Directly impacts translation completeness percentage shown in language selection.
- Acts as the human-reviewable diff surface during i18n updates.

## Risks
- Quality drift from fuzzy carry-overs: many fuzzy entries map to older semantics (e.g., repository/server, wifi, credential prompts), so UI wording can be inaccurate until reviewed.
- Placeholder safety risk in some entries; heuristic brace-count mismatches found around:
- `Select which mode to configure for "{}"` (`base.po:1730`)
- `Do you want to encrypt the user_credentials.json file?` (`base.po:1746`)
- `Repositories: {}` (`base.po:1754`)
- `Setting up U2F device for user: {}` (`base.po:1829`)
- Coverage gap risk: untranslated strings at `base.po:1707` (`Package group:`) and `base.po:1722` (`Installation completed`).

## Study Notes
- `msgfmt --check-format --check-header` passes; file is syntactically valid.
- `msgattrib` confirms no obsolete blocks currently emitted, but fuzzy count is non-trivial (`53`) and should be a maintenance focus.
- This file is the editable source of truth; compiled `.mo` should be regenerated whenever this file changes.
