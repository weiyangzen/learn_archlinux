# Research: sources/arch-packaging/aurweb/po/Makefile

## Purpose
Build-and-maintenance driver for AURWeb localization artifacts. It compiles `.po` catalogs into `.mo` binaries, regenerates the translation template (`aurweb.pot`), merges updates into language catalogs, and installs locale outputs into the runtime tree.

## Important Symbols / Config
- `DESTDIR=..`, `PREFIX=/web/locale`: install target root and locale prefix.
- `POFILES`: authoritative language catalog list (e.g., `ar.po`, `ast.po`, `zh_CN.po`).
- Derived variables:
  - `MOFILES = ${POFILES:.po=.mo}`
  - `LOCALES = ${MOFILES:.mo=}`
  - `UPDATEPOFILES = ${POFILES:.po=.po-update}`
- `MSGID_BUGS_ADDRESS`: issue tracker URL embedded into POT metadata.
- Pattern rules:
  - `%.mo: %.po` via `msgfmt --check`
  - `%.po-update: %.po aurweb.pot` via `msgmerge -U --no-location`
- `update-pot` extracts strings from Python files under `../aurweb` using `xgettext --keyword=translate` and version from `../pyproject.toml`.

## Dependencies
- GNU gettext toolchain: `msgfmt`, `msgmerge`, `xgettext`.
- Shell tools: `find`, `sort`, `sed`, `cp`, `mkdir`, `rm`.
- Source-tree dependencies: `../aurweb/**/*.py`, `../pyproject.toml`, `aurweb.pot`.

## Integration Role
Bridges application source and deployable i18n assets:
- Source text extraction (`update-pot`) -> template (`aurweb.pot`)
- Template merge (`update-po`) -> refreshed language catalogs
- Catalog compile (`all`) -> runtime `.mo`
- Deployment (`install`) -> locale directories consumed by web runtime.

## Risks
- `POFILES` is manual: new locale files can exist but be omitted from build/install.
- `--no-location` in `msgmerge` reduces location noise but can make debugging source context harder.
- `update-pot` only scans Python (`POTFILES-py`), while catalogs include strings from PHP/templates; extraction coverage may depend on additional generation flow outside this Makefile.
- Install/uninstall removes whole `LC_MESSAGES` directory per locale; risky if colocated non-aurweb files exist.

## Study Notes
- File is small but central for translation lifecycle hygiene.
- `.PHONY` covers operational targets and avoids stale-file target collisions.
- `msgfmt --check` enforces format-string sanity before artifact generation.
