# Research Report: sources/arch-packaging/archinstall/archinstall/locales/de/LC_MESSAGES/base.po

## Purpose
- German gettext source catalog for `archinstall` base UI/CLI messages.
- Provides localized strings spanning installer workflows: bootloader, partitioning, filesystem, encryption/LUKS/LVM, networking/wifi, mirrors/repos, profiles/desktop, users/passwords, and TUI navigation/help.

## Important Symbols / Config
- Header section defines catalog metadata and encoding:
  - `Language: de`
  - `Content-Type: text/plain; charset=UTF-8`
  - `X-Generator: Poedit 3.6`
- Catalog scale observed:
  - `675` `msgid` entries and `675` `msgstr` entries.
  - `3` fuzzy-marked entries (`#, fuzzy`).
  - `31` empty `msgstr ""` lines detected (includes header and untranslated items).
- Uses Python-style interpolation markers heavily (`#, python-brace-format`), including positional `{}` and named placeholders like `{max_downloads}` / `{error}`.
- Contains obsolete entries (`#~`) retained for history/reference near file end.

## Dependencies
- Upstream POT/message extraction process from archinstall source code.
- gettext toolchain (`msgfmt`, runtime gettext loader) compiling this file into `base.mo`.
- Runtime safety depends on placeholder parity between `msgid` and `msgstr`.

## Integration Role
- This is the editable source-of-truth for German localization quality.
- Downstream `base.mo` is generated from it and consumed by archinstall runtime when locale `de` is selected.
- Directly impacts UX clarity for critical installation decisions (disk wiping, encryption warnings, credentials, network setup).

## Risks
- Placeholder integrity risk: translated strings with changed/missing placeholder tokens can break runtime formatting.
- Some fuzzy and untranslated strings indicate incomplete localization coverage (notably newer UI/features such as additional font package descriptions).
- Terminology consistency drifts in places (`Laufwerk/Festplatte/Gerät`, `Superuser/sudoer`) can reduce UX cohesion.
- Minor language issues/typos exist (e.g., “syncronization”, mixed capitalization), suggesting need for linguistic QA pass.

## Study Notes
- Prioritize QA on strings tagged `python-brace-format` and all security/disk-destructive prompts.
- Review fuzzy/untranslated sections before release to avoid partial English fallback in German mode.
- Keep `.po` and compiled `.mo` synchronized in CI/release steps to prevent stale runtime catalogs.
