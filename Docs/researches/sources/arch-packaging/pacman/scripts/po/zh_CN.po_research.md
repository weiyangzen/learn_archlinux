# Research: sources/arch-packaging/pacman/scripts/po/zh_CN.po

## Purpose
Simplified Chinese (`zh_CN`) GNU gettext catalog for Pacman shell scripts (`makepkg`, `pacman-key`, `repo-add`, and `libmakepkg` modules). It localizes operator-facing logs, prompts, warnings, and errors emitted by `.sh.in` script templates.

## Important Symbols / Config
- Header metadata:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `Report-Msgid-Bugs-To: https://gitlab.archlinux.org/pacman/pacman/-/issues`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: zh_CN`
  - `Plural-Forms: nplurals=1; plural=0;`
- Format-sensitive entries:
  - `#, sh-printf-format` appears 202 times; `%s`/`%i` placeholders must remain semantically aligned.
- Plural handling:
  - 2 plural blocks (`msgid_plural`) in `scripts/pacman-key.sh.in` use single `msgstr[0]` due to Chinese plural form rule.
- Coverage stats from `msgfmt --check --check-format -v`:
  - `376 translated messages, 1 untranslated message.`

## Dependencies
- Runtime i18n flow depends on gettext tooling and locale selection in pacman scripts.
- Reference anchors (`#:`) tie strings to script sources, especially:
  - `scripts/makepkg.sh.in` (119 refs)
  - `scripts/pacman-key.sh.in` (77 refs)
  - `scripts/repo-add.sh.in` (63 refs)
  - plus multiple `scripts/libmakepkg/*` modules.

## Integration Role
- Acts as locale resource consumed after template expansion/installation into message catalogs (`.mo` generation in packaging workflows).
- Ensures Chinese output consistency across packaging lifecycle stages: source retrieval, checksum/signature verification, linting, packaging, install, and repo DB updates.

## Risks
- One untranslated string remains:
  - `scripts/libmakepkg/lint_pkgbuild/arch.sh.in:91`
  - `Overriden %s in package_%s() contains value not in global directive: '%s'`
- Placeholder integrity risk is structurally high because of 202 `sh-printf-format` strings; regressions here would cause malformed runtime output or incorrect diagnostics.
- Metadata staleness: `PO-Revision-Date` remains legacy (`2011-08-08`), so header revision field is not a reliable freshness indicator.

## Study Notes
- No fuzzy entries (`#, fuzzy` absent) and no obsolete entries (`#~` absent), indicating relatively clean catalog maintenance.
- No `msgctxt` usage; disambiguation relies purely on source references and msgid text.
- Stylistically, zh_CN uses concise imperative/diagnostic phrasing compatible with command-line UX.
