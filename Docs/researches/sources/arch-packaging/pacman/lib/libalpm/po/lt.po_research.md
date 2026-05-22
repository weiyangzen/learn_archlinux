# Research: sources/arch-packaging/pacman/lib/libalpm/po/lt.po

## Purpose
Lithuanian (`lt`) gettext catalog for `libalpm` user-facing log/error strings. It localizes runtime output emitted by pacman's backend library.

## Important Symbols / Config
- File type: GNU gettext `.po` (UTF-8), 1256 lines, 34928 bytes.
- Header keys:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
  - `POT-Creation-Date: 2025-11-01 17:34+1000`
  - `Language: lt`
  - `Plural-Forms: nplurals=4; plural=...`
- Coverage metrics from full-file scan:
  - `entries=235`
  - `c-format flags=234`
  - `fuzzy=0`
  - `empty msgstr entries=30`
- Translation references span many `libalpm` modules, with high density in:
  - `error.c` (56 refs), `util.c` (29), `hook.c` (27), `signing.c` (25), `sync.c`/`dload.c`/`add.c` (20 each).

## Dependencies
- Generated/maintained against libalpm msgids extracted by gettext tooling.
- Consumed by runtime gettext lookup via locale settings and compiled `.mo` artifacts.
- Format correctness depends on `%` placeholder parity with source `msgid` where `c-format` is set.

## Integration Role
- One locale member in `lib/libalpm/po/` consumed by the i18n build system (`meson.build` in same directory).
- Provides localized output for package install/remove/sync, download, sandboxing, db consistency, hooks, signing, and errors.

## Risks
- 30 untranslated entries lead to fallback English output (mixed-language UX).
- Missing translations include newer/system-level diagnostics (e.g., temporary download directory ownership/user handling), so operator-facing error messages may be inconsistent.
- High `c-format` density means placeholder mismatch would be high impact; no fuzzy markers, but untranslated entries remain.

## Study Notes
- Catalog structure is standard: translator comments, header block, `#:` source refs, then `msgid`/`msgstr` pairs.
- Recent source template date (2025-11-01) suggests upstream message set changed recently relative to older revision metadata.
- Useful for localization QA targeting unfilled entries and format-string validation.
