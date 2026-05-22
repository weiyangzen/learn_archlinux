# Research: sources/arch-packaging/pacman/src/pacman/po/de.po

## Purpose
German (`de`) GNU gettext catalog for the `pacman` CLI suite. It localizes command help, diagnostics, prompts, and operational messages emitted by `pacman`, `pacman-conf`, and related utilities.

## Important Symbols / Config
- File type: UTF-8 PO catalog, 56,523 bytes, 2,076 lines.
- Header keys:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Language: de`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Entry structure:
  - 359 runtime message entries (plus header entry).
  - 8 pluralized entries (`msgid_plural`).
  - 359 entries marked `c-format` (placeholder-sensitive).
- Validation snapshot:
  - `msgfmt --statistics`: 344 translated, 15 untranslated.
  - `msgfmt --check --check-format`: no format/syntax errors.

## Dependencies
- GNU gettext toolchain (`msgfmt`, `msgmerge`, `msgattrib`) during localization QA and build/release checks.
- `libintl`/locale resolution at runtime in pacman binaries.
- Source references point mainly to:
  - `src/pacman/pacman.c`
  - `src/pacman/util.c`
  - `src/pacman/callback.c`
  - `src/pacman/sync.c`
  - `src/pacman/package.c`

## Integration Role
Provides end-user German text for high-visibility flows: transaction conflict prompts, configuration errors, sync/query operations, and CLI help/usage flags. Missing entries fall back to untranslated msgid text (English).

## Risks
- 15 untranslated entries create mixed-language UX in German locale.
- All messages are `c-format`; placeholder order/count drift in future edits could cause runtime formatting faults if not revalidated.
- `PO-Revision-Date` is old (2010) relative to current POT date, so header metadata may not represent recent update cadence accurately.

## Study Notes
- Untranslated samples include newer/system-level strings such as sandbox user switching and `--sysroot`-related errors, indicating translation lag in recently added operational paths.
- No fuzzy or obsolete entries were present, suggesting active cleanup despite incomplete coverage.
