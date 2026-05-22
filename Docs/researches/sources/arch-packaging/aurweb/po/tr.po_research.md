# Research: sources/arch-packaging/aurweb/po/tr.po

## Purpose
Turkish (`tr`) GNU gettext catalog for `aurweb`, localizing AUR interface text, package maintenance actions, account administration, request handling, and operational notifications.

## Important Symbols/Config
- Header config:
  - `Project-Id-Version: aurweb`
  - `Language: tr`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `Report-Msgid-Bugs-To` points to Arch Linux GitLab issue tracker.
- PO structures include references (`#:`), format flags (`#, php-format`), plural blocks, and translator metadata.
- Full-file metrics:
  - `526` translatable entries (excluding header)
  - `5` pluralized entries (all translated)
  - `66` `php-format` entries
  - `27` untranslated entries (`msgstr ""`)
  - `0` fuzzy flags

## Dependencies
- Loaded by gettext integration in `aurweb`.
- Key references span legacy and newer codepaths:
  - `html/*.php`, `lib/*.inc.php`, `template/*.php`
  - `templates/partials/*.html`, `aurweb/routers/accounts.py`, `scripts/notify.py`

## Integration Role
Provides Turkish text for end-user UI and maintainer workflows. The file is integrated deeply into package request and moderation paths (deletion/merge/orphan/disown), account forms, stats labels, and voting/proposal notifications.

## Risks
- `27` untranslated keys leave visible English fallbacks in important paths (notably Package Maintainer terminology, request guidance text, and some modern template strings).
- At least `3` untranslated entries are `php-format`, plus one untranslated brace-format notification subject (`Proposal {id}`), increasing risk of inconsistent mixed-language UX in notifications and privileged flows.
- Reference set includes a likely typo path `templaets/partials/packages/package_metadata.html`; this can complicate source-key tracing during maintenance.
- `POT-Creation-Date` (`2020-01-31`) suggests potential staleness against newer upstream message catalogs.

## Study Notes
- Untranslated hotspots cluster around Package Maintainer role transitions and newer UI fragments (`templates/partials/*`, `templates/requests.html`, `aurweb/routers/accounts.py`).
- Legacy core surfaces appear largely translated; gaps are concentrated in later-added strings.
