# Folder Research: sources/arch-packaging/archinstall/archinstall/locales

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 81
- Direct child folders: 38

## Direct Child Folders

- `sources/arch-packaging/archinstall/archinstall/locales/ar`
- `sources/arch-packaging/archinstall/archinstall/locales/ca`
- `sources/arch-packaging/archinstall/archinstall/locales/cs`
- `sources/arch-packaging/archinstall/archinstall/locales/da`
- `sources/arch-packaging/archinstall/archinstall/locales/de`
- `sources/arch-packaging/archinstall/archinstall/locales/el`
- `sources/arch-packaging/archinstall/archinstall/locales/en`
- `sources/arch-packaging/archinstall/archinstall/locales/es`
- `sources/arch-packaging/archinstall/archinstall/locales/et`
- `sources/arch-packaging/archinstall/archinstall/locales/fi`
- `sources/arch-packaging/archinstall/archinstall/locales/fr`
- `sources/arch-packaging/archinstall/archinstall/locales/ga`
- `sources/arch-packaging/archinstall/archinstall/locales/gl`
- `sources/arch-packaging/archinstall/archinstall/locales/he`
- `sources/arch-packaging/archinstall/archinstall/locales/hi`
- `sources/arch-packaging/archinstall/archinstall/locales/hu`
- `sources/arch-packaging/archinstall/archinstall/locales/id`
- `sources/arch-packaging/archinstall/archinstall/locales/it`
- `sources/arch-packaging/archinstall/archinstall/locales/ja`
- `sources/arch-packaging/archinstall/archinstall/locales/ka`
- `sources/arch-packaging/archinstall/archinstall/locales/ko`
- `sources/arch-packaging/archinstall/archinstall/locales/ku`
- `sources/arch-packaging/archinstall/archinstall/locales/lt`
- `sources/arch-packaging/archinstall/archinstall/locales/ne`
- `sources/arch-packaging/archinstall/archinstall/locales/nl`
- `sources/arch-packaging/archinstall/archinstall/locales/pl`
- `sources/arch-packaging/archinstall/archinstall/locales/pt`
- `sources/arch-packaging/archinstall/archinstall/locales/pt_BR`
- `sources/arch-packaging/archinstall/archinstall/locales/ro`
- `sources/arch-packaging/archinstall/archinstall/locales/ru`
- `sources/arch-packaging/archinstall/archinstall/locales/sv`
- `sources/arch-packaging/archinstall/archinstall/locales/ta`
- `sources/arch-packaging/archinstall/archinstall/locales/tr`
- `sources/arch-packaging/archinstall/archinstall/locales/uk`
- `sources/arch-packaging/archinstall/archinstall/locales/ur`
- `sources/arch-packaging/archinstall/archinstall/locales/uz`
- `sources/arch-packaging/archinstall/archinstall/locales/zh-CN`
- `sources/arch-packaging/archinstall/archinstall/locales/zh-TW`

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/locales/README.md`

- Status: `OK`
- Contributor guide for Archinstall localization workflow. It explains translation constraints on Arch ISO console environments, how to add a language, how to update catalogs, and how to compile `.mo` artifacts.
- - Key commands documented:

### `sources/arch-packaging/archinstall/archinstall/locales/base.pot`

- Status: `OK`
- Primary gettext template (`.pot`) for Archinstall UI and workflow strings. Translators merge this file into per-language `base.po` files, then compile to `base.mo`.
- - File shape: 2,465 lines, 736 `msgid` entries, 736 `msgstr` placeholders.

### `sources/arch-packaging/archinstall/archinstall/locales/languages.json`

- Status: `OK`
- Language registry for Archinstall locale selection. Maps language abbreviations to display names and optional per-language metadata used by locale UX and compatibility handling.
- - JSON array with 186 language objects (`"abbr"` count).

### `sources/arch-packaging/archinstall/archinstall/locales/locales_generator.sh`

- Status: `OK`
- Build and validation utility for Archinstall localization assets. It regenerates `base.pot`, merges updates into `base.po`, compiles `base.mo`, and runs translation hygiene checks.
- - Safety flags: `set -euo pipefail`.

### `sources/arch-packaging/archinstall/archinstall/locales/messages.mo`

- Status: `OK`
- Compiled GNU gettext message catalog used by Archinstall localization runtime. This binary is consumed directly by gettext APIs for translated UI strings.
- - Path: `sources/arch-packaging/archinstall/archinstall/locales/messages.mo`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
