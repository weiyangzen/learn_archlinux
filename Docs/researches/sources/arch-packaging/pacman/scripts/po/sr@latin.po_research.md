# Research: sources/arch-packaging/pacman/scripts/po/sr@latin.po

## Purpose
Serbian Latin (`sr@latin`) gettext catalog for pacman scripts. It serves users requiring Latin-script Serbian while preserving the same functional message set as the Serbian locale.

## Important Symbols / Config
- File type: GNU gettext PO, UTF-8 text.
- Header highlights:
  - `Language: sr@latin`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Plural-Forms: nplurals=3; ...` (same Serbian plural model as `sr.po`).
- Scale and coverage:
  - 1930 lines, 63164 bytes.
  - `msgid=344`, `msgid_plural=2`.
  - `sh-printf-format` flags: 202.
  - Empty translations detected: 83.
  - Fuzzy entries: 0.

## Dependencies
- Same script reference topology as sibling locale files:
  - heavy on `makepkg`, `pacman-key`, `repo-add`, `libmakepkg`.
- Consumed through gettext locale machinery at runtime.

## Integration Role
Acts as Latin-script UX layer for pacman shell tooling output, parallel to Cyrillic `sr.po`. It should track msgid evolution together with other locale catalogs.

## Risks
- 83 empty translations cause mixed-language output.
- Same invisible soft hyphen issue observed at line 1930 in `msgstr "­Neuspelo dobavljanje izvora %s"`.
- Any drift from `sr.po` can produce cross-script inconsistency for equivalent Serbian messages.

## Study Notes
- No fuzzy/obsolete blocks detected.
- Similar footprint and reference distribution strongly suggests near-lockstep maintenance with `sr.po`.
- Latin/Cyrillic pair can benefit from QA checks that validate semantic equivalence and placeholder parity.
