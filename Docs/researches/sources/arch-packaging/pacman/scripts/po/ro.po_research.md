# Research: sources/arch-packaging/pacman/scripts/po/ro.po

## Purpose
Romanian GNU gettext catalog for pacman script tooling. It maps upstream English message IDs to Romanian output for shell interfaces in `makepkg`, `pacman-key`, `repo-add`, `pacman-db-upgrade`, and `libmakepkg` submodules.

## Important Symbols And Config
- Header metadata:
- `Language: ro`
- `POT-Creation-Date: 2025-11-01 20:25+1000`
- `Last-Translator: Arthur Țițeică <arthur.titeica@gmail.com>, 2013`
- `Plural-Forms: nplurals=3; plural=(n==1?0:(((n%100>19)||((n%100==0)&&(n!=0)))?2:1));`
- Catalog syntax constructs:
- `msgid`/`msgstr`
- plural blocks (`msgid_plural`, `msgstr[n]`)
- `#, sh-printf-format` guards for argument placeholders
- `#:` script path and line references for traceability

## Dependencies
- Depends on gettext processing during build/packaging.
- Tied directly to message extraction set from `scripts/` sources, with highest coupling to:
- `scripts/makepkg.sh.in`
- `scripts/pacman-key.sh.in`
- `scripts/repo-add.sh.in`
- `scripts/libmakepkg/*` lint/integrity/source helpers.

## Integration Role
- Supplies localized CLI text for Romanian users when locale selection targets `ro`.
- Influences help/usage readability and diagnostic clarity in package build, signing, and repo-management workflows.
- Acts as one locale peer among many under `scripts/po/`, sharing common POT lineage.

## Risks
- Partial translation state: `msgfmt --statistics` shows `350 translated messages, 27 untranslated messages`.
- Untranslated clusters are concentrated in newer or specialized flows:
- `pacman-key` key-signature trust/error messages
- `repo-add` lock/retry and database state messages
- `libmakepkg` lint rules (`xdata`, architecture constraints, package suffix checks).
- This can produce mixed-language output during operational failures, reducing troubleshooting quality.

## Study Notes
- File size and type observed: `66940 bytes`, UTF-8 gettext text.
- Structural counts observed:
- `378` `msgid` entries
- `0` fuzzy entries
- `0` obsolete entries.
- Syntax/format validation passes (`msgfmt -c`).
