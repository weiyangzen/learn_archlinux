# Research: sources/arch-packaging/pacman/scripts/po/sr.po

## Purpose
Serbian Cyrillic (`sr`) gettext catalog for pacman script suite. Localizes build, key, repo, and validation output for Serbian users preferring Cyrillic script.

## Important Symbols / Config
- File type: GNU gettext PO, UTF-8 text.
- Header highlights:
  - `Language: sr`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Plural-Forms: nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);`
- Scale and coverage:
  - 1928 lines, 72221 bytes.
  - `msgid=344`, `msgid_plural=2`.
  - `sh-printf-format` flags: 202.
  - Empty translations detected: 82.
  - Fuzzy entries: 0.

## Dependencies
- Binds to pacman script sources via `#:` references; dominant dependencies are:
  - `scripts/makepkg.sh.in`
  - `scripts/pacman-key.sh.in`
  - `scripts/repo-add.sh.in`
  - multiple `scripts/libmakepkg/*` modules.
- Runtime behavior depends on gettext lookup and locale selection.

## Integration Role
Provides Cyrillic Serbian presentation of script-level diagnostics and usage text. It is a direct UX layer; logic remains in shell scripts, while this file controls language output.

## Risks
- 82 empty translations leave fallback English segments.
- Contains an invisible soft hyphen (`U+00AD`) at line 1928 in `msgstr "­Неуспело добављање извора %s"`; this can cause subtle copy/paste, rendering, or diff noise issues.
- Placeholder integrity is critical due to 202 `sh-printf-format` entries.

## Study Notes
- No fuzzy or obsolete blocks detected, so catalog hygiene is better than `sl.po`.
- Coverage breadth mirrors other locales, indicating synchronized msgid surface.
- Script is Cyrillic-specific counterpart to `sr@latin.po`; both should be maintained in lockstep semantically.
