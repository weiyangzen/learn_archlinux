# Research: `sources/arch-packaging/archinstall/archinstall/locales/ka/LC_MESSAGES/base.po`

## Purpose
Primary editable Georgian translation catalog for `archinstall` “base” domain. Defines localized text for installer UX prompts, warnings, menu labels, and workflow guidance.

## Important Symbols / Config
- File format: GNU gettext PO, UTF-8.
- Header config:
  - `Language: ka`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - `X-Generator: Poedit 3.3.2`
  - Translator metadata present (`Last-Translator`, `Language-Team`).
- Placeholder-sensitive entries:
  - Multiple `python-brace-format` entries (`{}` / named braces) require exact placeholder parity.
  - Newline-sensitive and multi-line prompts used in TUI flows.
- Observed coverage stats from file content:
  - Total entries (`msgid`): `572`
  - Entries with empty `msgstr`: `88`
  - Entries marked `#, fuzzy`: `94`
  - Entries marked `python-brace-format`: `24`

## Dependencies
- Upstream source strings from archinstall codebase (prompt text, errors, labels).
- Build toolchain compiles this file into `base.mo` (typically via `msgfmt`).
- Runtime consumers: archinstall gettext/i18n layer and any terminal/font stack capable of Georgian glyph output.

## Integration Role
- Governs Georgian user-facing text across:
  - interactive install wizard (disk layout, filesystems, encryption, users, locale, mirrors),
  - profile/environment selection,
  - network and time sync steps,
  - runtime error and support guidance.
- Acts as canonical editable source; package/runtime should consume compiled `.mo` generated from this file.

## Risks
- Translation completeness risk: non-trivial untranslated (`88`) and fuzzy (`94`) counts can produce fallback English strings or uncertain wording.
- Formatting risk: brace-format and newline-heavy strings can break rendering if placeholders diverge from source or punctuation/whitespace mutates semantics.
- Consistency risk: visible typos/inconsistencies in certain strings (e.g., occasional naming variants like `Hyperland`/`Hyprland`, mixed terminology) may reduce UX clarity.
- Sync risk: if `.mo` is not regenerated after PO changes, runtime language output lags source updates.

## Study Notes
- Content breadth is wide and includes both legacy and newer prompts (e.g., LVM, UKI, parallel downloads, HSM/FIDO2).
- The file includes duplicated/near-duplicated semantic messages with small textual differences; regression review should compare source msgids before cleanup.
- Recommended follow-up for maintainers: run placeholder consistency checks and compile-time lint (`msgfmt --check`) in CI for this locale.
