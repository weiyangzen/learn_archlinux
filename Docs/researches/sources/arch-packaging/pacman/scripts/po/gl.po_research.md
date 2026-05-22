# Research: `sources/arch-packaging/pacman/scripts/po/gl.po`

## Purpose
Galician (`Language: gl`) GNU gettext catalog for pacman's shell-script layer (`makepkg`, `pacman-key`, `repo-add`, `pacman-db-upgrade`, and `libmakepkg` modules). It localizes end-user help, warnings, validation failures, and operational status output.

## Important symbols and config
- Catalog type: UTF-8 PO text, 2008 lines, 66796 bytes.
- Header markers:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `PO-Revision-Date: 2011-08-08 22:35+0000`
  - `Last-Translator: Daniel, 2016`
  - `Language-Team: Galician (.../language/gl/)`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
- Entry structure:
  - 378 `msgid` entries including header (377 translatable messages).
  - 202 entries flagged `#, sh-printf-format` (format-string sensitive).
  - 2 pluralized entries (`msgid_plural`).
  - No `fuzzy`, `msgctxt`, `no-wrap`, or obsolete (`#~`) entries.
- Validation: `msgfmt -cv` succeeds; stats show 319 translated, 58 untranslated (84.62% translated).

## Dependencies
- Runtime dependency: gettext lookup in pacman shell scripts.
- Build/QA dependency: gettext tooling (`msgfmt`, `msgattrib`) for syntax and coverage checks.
- Source link dependency via `#:` references, mostly:
  - `scripts/makepkg.sh.in` (largest reference volume)
  - `scripts/pacman-key.sh.in`
  - `scripts/repo-add.sh.in`
  - `scripts/libmakepkg/*` lint/source/integrity/executable modules.

## Integration role
Acts as the Galician localization layer for script-generated text. During packaging/install, PO is compiled to MO and loaded by locale at runtime; untranslated entries fall back to English msgids.

## Risks
- Coverage gap: 58 untranslated entries means frequent English fallback in a Galician session.
- Untranslated hotspots are concentrated in operationally important flows:
  - `pacman-key` key management messaging.
  - `repo-add` repository database workflow/help text.
  - Some `makepkg` options/help and lint diagnostics.
- High number of `sh-printf-format` entries increases placeholder-ordering risk if future edits are not format-checked.
- `PO-Revision-Date` is stale relative to modern template date; metadata may not reflect current maintenance cadence.

## Study notes
- Priority improvement path: complete untranslated blocks in `pacman-key.sh.in` and `repo-add.sh.in` first, then remaining `makepkg` option/help strings.
- Keep `%s` placeholders strictly aligned with msgid in all `sh-printf-format` entries.
- Re-run `msgfmt -cv` plus untranslated listing (`msgattrib --untranslated`) after each localization batch.
