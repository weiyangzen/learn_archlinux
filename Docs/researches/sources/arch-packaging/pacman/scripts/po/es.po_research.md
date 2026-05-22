# Research: sources/arch-packaging/pacman/scripts/po/es.po

## Purpose
Spanish (`Language: es`) gettext catalog for pacman script messages. It provides Castilian Spanish localization for build/package management script output and CLI help text.

## Important Symbols / Config
- File type: UTF-8 gettext `.po` text.
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language-Team: Spanish (.../language/es/)`
  - `Plural-Forms: nplurals=3; plural=n == 1 ? 0 : n != 0 && n % 1000000 == 0 ? 1 : 2;`
- Extensive use of `#, sh-printf-format` indicates many interpolated shell messages.
- Contains plural message sections and broad option/help translation coverage.

## Dependencies
- Consumed by gettext at runtime from pacman shell scripts.
- Bound to message IDs extracted from:
  - `scripts/makepkg.sh.in`
  - `scripts/pacman-key.sh.in`
  - `scripts/repo-add.sh.in`
  - multiple `scripts/libmakepkg/*` modules.

## Integration Role
- Serves as the primary Spanish locale layer for script-side UX.
- Ensures users running in `es` locale receive translated diagnostics, progress logs, prompts, and usage/help strings.
- Tracks upstream POT evolution for pacman scripts.

## Risks
- Near-complete but not perfect coverage (`376 translated`, `1 untranslated` from `msgfmt --statistics`); parsed entry-level check still shows a limited untranslated tail in this snapshot, mostly help/options sections.
- Metadata staleness: `PO-Revision-Date` appears historically old compared with recent template date.
- Placeholder integrity remains critical across many `sh-printf-format` messages.

## Study Notes
- Size/shape: 70,069 bytes, 2,028 lines (largest of this group).
- No fuzzy entries found.
- Compared with `es_419`, this file is materially more complete and includes many translated strings that remain empty in the Latin American catalog.
- Source-reference distribution mirrors other locale files, with `makepkg` entries dominating.
