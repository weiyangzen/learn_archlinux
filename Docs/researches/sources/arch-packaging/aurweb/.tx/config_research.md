# Research: `sources/arch-packaging/aurweb/.tx/config`

## Purpose
This file configures the Transifex CLI mapping for the `aurweb` localization resource. It declares the Transifex host and binds one project resource to local gettext translation files under `po/`.

## Important Symbols / Config
- `[main]`
- `host = https://app.transifex.com`
- `[o:lfleischer:p:aurweb:r:aurwebpot]`: Fully qualified Transifex resource identifier.
- `file_filter = po/<lang>.po`: Per-language translation target pattern.
- `source_file = po/aurweb.pot`: Canonical template file uploaded to Transifex.
- `source_lang = en`: Source language for the template.

## Dependencies
- Transifex CLI tooling that reads `.tx/config` conventions.
- Existing `po/` directory layout, specifically `po/aurweb.pot` and language files `po/*.po`.
- Network access to `app.transifex.com` when sync operations are run outside this offline research task.

## Integration Role
- Serves as the bridge between local i18n assets and remote Transifex project `aurweb`.
- Enables pull/push workflows where `po/aurweb.pot` is source-of-truth and `po/<lang>.po` files are synchronized translations.

## Risks
- Resource key drift (`o:...:p:...:r:...`) can break sync silently if project/resource names change upstream.
- Path assumptions (`po/<lang>.po`, `po/aurweb.pot`) require stable repository layout.
- If `source_lang` mismatches actual template language, translation workflows may produce incorrect metadata.

## Study Notes
- File is minimal (149 bytes) and intentionally declarative.
- No secrets/tokens present; authentication is expected to come from external Transifex CLI/user environment.
- The config indicates a classic gettext-based localization pipeline for `aurweb`.
