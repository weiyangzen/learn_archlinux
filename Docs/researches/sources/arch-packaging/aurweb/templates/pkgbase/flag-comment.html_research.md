# Research: sources/arch-packaging/aurweb/templates/pkgbase/flag-comment.html

## Purpose
Displays the full reason/comment attached to an out-of-date flag for a pkgbase, including who flagged it and when.

## Important Symbols / Config
- `pkgbase.FlaggerComment`: main quoted content.
- `pkgbase.Flagger.Username`, `pkgbase.OutOfDateTS`: actor and timestamp.
- Conditional user-link wrapping based on `request.user.is_authenticated()`.
- Helper vars:
  - `wrap` for optional anchor tags,
  - `flagged_at` computed as timezone-adjusted datetime (`dt | as_timezone(timezone)`),
  - `username` formatted with wrappers.
- Return button action: `/pkgbase/{{ pkgbase.Name }}`.

## Dependencies
- Extends `partials/layout.html`.
- Uses template filters/helpers: `tr`, `format`, `safe`, `dt`, `as_timezone`, `date_display`.

## Integration Role
Acts as an explanatory detail page for a moderation signal (out-of-date flag), likely linked from pkgbase details.

## Risks
- `flagged_at` is calculated but not rendered directly; possible dead variable or historical refactor residue.
- `|safe` is used with constructed HTML wrappers; safety depends on escaping of user-derived fields.
- Formatting mixes timezone handling and date helpers, which can drift if conventions change.

## Study Notes
Template emphasizes readable provenance and minimal navigation, with light conditional personalization for authenticated viewers.
