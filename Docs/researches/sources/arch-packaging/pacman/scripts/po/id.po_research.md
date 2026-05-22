# Research: sources/arch-packaging/pacman/scripts/po/id.po

## Purpose
Indonesian (`Language: id`) GNU gettext catalog for Pacman script-facing messages (mainly `makepkg`, `pacman-key`, `pacman-db-upgrade`, `repo-add`, and `libmakepkg` modules). It localizes CLI output and help text for package build, signing, integrity, source retrieval, and repository maintenance workflows.

## Important symbols/config
- Catalog header:
  - `Project-Id-Version: Arch Linux Pacman package manager`
  - `POT-Creation-Date: 2025-11-01 20:25+1000`
  - `Language: id`
  - `Plural-Forms: nplurals=1; plural=0;`
- Translation entry volume:
  - `msgid` entries: 378
  - `msgid_plural` entries: 2
  - Empty singular `msgstr ""`: 83
  - Empty plural slots: 2 (`msgstr[0]`)
- Scope markers (`#:` references) cover:
  - `scripts/makepkg.sh.in`
  - `scripts/pacman-key.sh.in`
  - `scripts/repo-add.sh.in`
  - `scripts/pacman-db-upgrade.sh.in`
  - `scripts/libmakepkg/*` (integrity, source, lint, tidy, util, executable)

## Dependencies
- Runtime consumer: shell scripts linked against gettext/NLS message lookup at runtime.
- Build/update toolchain: gettext PO tooling (`xgettext`/`msgmerge`/`msgfmt`) and upstream `.pot` template refresh.
- External localization workflow context from header: Transifex language team URL.

## Integration role
- Provides Indonesian localization for high-impact operational messages, including:
  - Dependency resolution and build stages.
  - Keyring and signature verification diagnostics.
  - Repository DB lock/sign/verify flows.
- Integrated by msgid key matching; every upstream msgid change requires this file to be merged/refreshed to avoid fallback to English.

## Risks
- Coverage gaps are significant (83 empty `msgstr`), including some newer/security-sensitive or lint-related strings.
- Empty plural translations (`Disabled %s key(s)`, `Locally signed %s key(s)`) can produce missing localized output.
- Quality inconsistencies and typos exist (for example option/help wording and occasional spelling issues), which can reduce CLI clarity.
- Header `PO-Revision-Date` is stale (`2011-08-08`) despite newer translator records, reducing trust in metadata freshness.

## Study notes
- Best next maintenance target is completion of empty strings in:
  - `pacman-key` remote/signature error paths.
  - `repo-add` lock/retry and DB-status notices.
  - `libmakepkg` lint and executable requirement diagnostics.
- Run `msgfmt --check` after updates to catch placeholder/format mismatches (`%s`, `%i`, plural forms).
- Compare against `it.po` for recently translated terms when filling missing entries.
