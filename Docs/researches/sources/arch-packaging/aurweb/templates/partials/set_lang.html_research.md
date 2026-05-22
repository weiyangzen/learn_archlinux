# Research: `sources/arch-packaging/aurweb/templates/partials/set_lang.html`

## Purpose
Language-selection control allowing users to switch UI locale while preserving current navigation context.

## Important Symbols And Config
- Form POST target: `/language`.
- Select options from `languages.items()`, with selected match on `language`.
- Hidden carry-over fields:
- `next` = `request.url.path`
- `q` = `request.query_params`

## Dependencies
- Context variables: `languages`, `language`, `request.url.path`, `request.query_params`.
- Backend `/language` endpoint must interpret `set_lang`, `next`, and `q`.

## Integration Role
Global localization control, included near top of content area to affect session/user language state and return user to current page.

## Risks
- Passing raw query params via hidden input may require strict server parsing/validation to avoid malformed redirects or parameter injection effects.
- Uses plain `Go` label without translation marker; possible localization inconsistency.

## Study Notes
- Explicitly preserves both path and query context, reducing user disruption when switching language during searches/list views.
