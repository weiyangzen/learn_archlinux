# Research: sources/arch-packaging/archinstall/archinstall/locales/ca/LC_MESSAGES/base.po

## Purpose
Catalan gettext source catalog for Archinstall UI text. This file is the editable translation source from which runtime `.mo` catalogs are built.

## Important Symbols / Config
- File type/encoding: UTF-8 gettext PO.
- Header fields present: `Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, `Language: ca`, `X-Generator: Poedit 3.8`.
- Size/shape: `65131` bytes, `2216` lines.
- Entry statistics from local parse:
- `675` `msgid` entries and `675` `msgstr` entries.
- `26` fuzzy entries (`#, fuzzy`).
- `36` entries with empty translation strings.
- Frequent format-sensitive entries include `python-brace-format` and `{}` placeholders.

## Dependencies
- Depends on gettext toolchain for validation/compilation (`msgfmt`, `msgunfmt`).
- Depends on Archinstall source message IDs remaining stable enough for translation matching.
- Translation quality depends on contributor/editor workflow (Poedit, manual edits, sync with upstream POT).

## Integration Role
Primary localization source for Catalan installer UX: disk partitioning, encryption, network setup, mirror/repository controls, bootloader prompts, profile management, help/navigation keybind labels, and post-install actions.

## Risks
- Coverage gaps: untranslated `msgstr ""` remain in navigation/help and newer feature areas (for example fonts/KDE flavor strings), leading to mixed-language UI.
- Fuzzy mappings include semantically weak reuse (e.g., some UI labels mapped to unrelated prior strings), which can mislead users.
- Terminology consistency issues (e.g., mixed wording for hardware/seat/network labels and some grammar inconsistencies) may reduce clarity in critical installer steps.
- Compilation drift likely: paired `.mo` contains fewer entries than this `.po`, suggesting runtime may not include latest translations.
- Format safety risk: brace placeholders and punctuation must match source exactly to avoid runtime interpolation issues.

## Study Notes
- Run `msgfmt --check --check-format` during QA to catch formatting mistakes.
- Prioritize fixing fuzzy/empty strings in high-impact flows: storage, encryption, bootloader, credentials, and help/navigation controls.
- After updates, rebuild `.mo` and verify entry-count parity with expected release scope.
