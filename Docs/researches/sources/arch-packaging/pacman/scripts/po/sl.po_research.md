# Research: sources/arch-packaging/pacman/scripts/po/sl.po

## Purpose
Slovenian (`sl`) gettext catalog for pacman scripts. Provides localized CLI/status/error strings across packaging, keyring, and repository-maintenance script flows.

## Important Symbols / Config
- File type: GNU gettext PO, UTF-8 text.
- Header highlights:
  - `Language: sl`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Plural-Forms: nplurals=4; plural=(n%100==1 ? 0 : n%100==2 ? 1 : n%100==3 || n%100==4 ? 2 : 3);`
- Scale and coverage:
  - 1921 lines, 59842 bytes.
  - `msgid=344`, `msgid_plural=2`.
  - `sh-printf-format` flags: 202.
  - Empty translations detected: 139.
  - Fuzzy entries: 3.
  - Obsolete entries: 1 old message pair retained as `#~`.

## Dependencies
- References the same pacman script surfaces as peer locales via `#:` metadata.
- Highest concentration in:
  - `scripts/makepkg.sh.in`, `scripts/pacman-key.sh.in`, `scripts/repo-add.sh.in`.
- Depends on gettext extraction/merge lifecycle and compiled locale deployment.

## Integration Role
This file is the Slovenian localization layer for script output. It influences user-visible diagnostics, option help text, and validation messages in the shell tooling ecosystem around pacman.

## Risks
- Highest incompleteness in this group (139 empty translations), including options/help and operational errors.
- 3 fuzzy records indicate translation uncertainty and potential semantic drift from current msgids.
- One obsolete `#~` entry implies historical churn; not harmful at runtime, but it signals maintenance lag.
- Placeholder-heavy format strings require strict `%s` fidelity; fuzzy examples already show wording drift risk.

## Study Notes
- Fuzzy entries observed in `vcs.sh`, lint config character validation, and generic `%s not found` messaging.
- Mixed translated/untranslated output is likely in active workflows.
- Prioritize this locale first if localization quality hardening is planned.
