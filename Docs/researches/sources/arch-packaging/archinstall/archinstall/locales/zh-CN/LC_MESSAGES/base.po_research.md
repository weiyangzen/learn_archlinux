# Research: sources/arch-packaging/archinstall/archinstall/locales/zh-CN/LC_MESSAGES/base.po

## Purpose
Human-editable Simplified Chinese gettext source catalog for Archinstall’s installer UI, prompts, validation errors, and workflow messaging.

## Important Symbols / Config
- Header metadata:
  - `Language: zh_CN`
  - `Last-Translator: clsty <celestial.y@outlook.com>`
  - `X-Generator: Poedit 3.3.2`
  - UTF-8 content transfer config
- Scale:
  - `1679` lines
  - `511` `msgid` entries (including metadata header block)
  - `511` `msgstr` entries
- Formatting-sensitive entries present:
  - Positional placeholders: `{}`
  - Named placeholder: `{max_downloads}`
  - Python brace-format marker: `#, python-brace-format`
- Domain/source relationship: feeds `base.mo` through gettext compile pipeline.

## Dependencies
- Update/merge/compile pipeline in `archinstall/locales/locales_generator.sh`:
  - `xgettext` -> regenerate `locales/base.pot`
  - `msgmerge` -> refresh this PO
  - `msgfmt` -> compile adjacent `base.mo`
- Runtime consumer: `archinstall/lib/translationhandler.py` loads compiled `base.mo` for selected locale (`zh-CN` exists in `locales/languages.json`).

## Integration Role
- Primary translation source for many installer surfaces:
  - Disk partitioning and encryption flows
  - User/account/authentication prompts
  - Mirror/repository configuration
  - Profile/desktop/server selections
  - Post-install and TUI help prompts
- Affects user-facing behavior quality directly; placeholder integrity is required for safe string formatting.

## Risks
- `6` fuzzy entries at file tail (`~1657-1678`) indicate unresolved translations for newly added credential/repository strings.
- Placeholder mismatches detected in fuzzy translations:
  - `"Do you want to encrypt the user_credentials.json file?"` translated with an extra `{}` placeholder.
  - `"Repositories: {}"` translated without required `{}` placeholder.
- While these fuzzy lines currently do not appear compiled into MO, accepting them without correction would introduce runtime formatting risk.
- Minor terminology consistency drift across older/newer strings (e.g., wording variants for NetworkManager/internet phrasing).

## Study Notes
- Catalog is broadly complete and high-coverage for current installer flows.
- Security-sensitive guidance is localized (password strength, encryption prompts), so fuzzy credential messages should be prioritized for cleanup.
- Translation includes newer desktop seat-access prompts (Hyprland/labwc/niri), indicating active maintenance.
