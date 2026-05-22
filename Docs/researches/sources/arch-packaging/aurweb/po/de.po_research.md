# Research: sources/arch-packaging/aurweb/po/de.po

## Purpose
German (`Language: de`) GNU gettext catalog for `aurweb`, covering UI and backend/user-facing messages for AUR operations.

## Important Symbols / Config
- Catalog metadata:
  - `Project-Id-Version: aurweb`
  - `POT-Creation-Date: 2020-01-31 09:29+0100`
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - UTF-8 catalog text
- Formatting-sensitive entries:
  - `66` `php-format` messages
  - Placeholder styles in source ids: `%s`, `%d`, `{id}`
- Structural/coverage stats:
  - `msgid_total=527`, `msgid_plural=5`, `msgctxt=0`, `obsolete=0`
  - `491 translated`, `35 untranslated`
  - `fuzzy=0`

## Dependencies
- GNU gettext tooling (`msgfmt` compile/check).
- Cross-stack extraction references from:
  - PHP-era files (`html/`, `lib/`, `template/`)
  - Python/Jinja files (`aurweb/`, `templates/`, `scripts/notify.py`)

## Integration Role
- Primary German locale source for package discovery, account workflows, request lifecycle, moderation/proposal flows, and error/notification messaging.
- Supports both web templates and mail/notification text, so defects propagate to multiple channels.

## Risks
- Remaining `35` untranslated strings are clustered near newer template/router paths and critical error/notification phrases (e.g., internal server error set, closure-comment helper, account deletion confirmation).
- Placeholder-bearing strings require strict token preservation to prevent runtime formatting bugs.
- One reference typo (`templaets/...`) indicates extractor/reference hygiene issue across locale set.
- Some semantic oddity detected: translation for `"%d package request found."` uses wording aligned with package rather than request (`"%d Paket gefunden."`), potentially imprecise in context.

## Study Notes
- All 5 plural message blocks are translated with 2-form German indexing (`msgstr[0..1]`).
- Highest reference density is the same as sibling locale files, led by `lib/pkgbasefuncs.inc.php` and account/package templates.
- `msgfmt -c` passes, indicating compile-safe syntax.
