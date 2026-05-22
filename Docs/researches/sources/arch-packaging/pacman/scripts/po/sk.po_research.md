# Research: sources/arch-packaging/pacman/scripts/po/sk.po

## Purpose
Slovak (`sk`) gettext catalog for pacman script tooling. It localizes runtime/CLI messages for `makepkg`, `pacman-key`, `repo-add`, `pacman-db-upgrade`, and `libmakepkg` helper modules.

## Important Symbols / Config
- File type: GNU gettext PO, UTF-8 text.
- Header highlights:
  - `Language: sk`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Plural-Forms: nplurals=4; ...`
- Scale and coverage:
  - 1932 lines, 65109 bytes.
  - `msgid=344`, `msgid_plural=2`.
  - `sh-printf-format` flags: 202 (high placeholder sensitivity).
  - Empty translations detected: 79.

## Dependencies
- Upstream message templates come from pacman script sources referenced by `#:` comments.
- Main reference hotspots:
  - `scripts/makepkg.sh.in` (119)
  - `scripts/pacman-key.sh.in` (77)
  - `scripts/repo-add.sh.in` (63)
  - `scripts/libmakepkg/integrity/verify_signature.sh.in` (22)
- Depends on gettext tooling during build/runtime locale compilation/use.

## Integration Role
Participates in pacman scripts i18n pipeline; compiled `.mo` output is used when locale is Slovak. Coverage includes build lifecycle, key management, repo DB operations, and integrity/linting messages.

## Risks
- 79 empty `msgstr` entries leave English fallbacks in Slovak locale.
- Many untranslated lines are operational/help/security-sensitive (keyserver/WKD/signature and lockfile messaging), so mixed-language UX may affect troubleshooting clarity.
- `sh-printf-format` abundance means placeholder order and `%s` consistency must remain exact to avoid runtime formatting defects.

## Study Notes
- Structure is healthy overall (no fuzzy entries, no obsolete `#~` blocks).
- Plural logic is complex (`nplurals=4`); future edits must preserve plural slot correctness for pluralized msgids.
- This catalog is functionally broad and tightly coupled to script output stability rather than business logic changes.
