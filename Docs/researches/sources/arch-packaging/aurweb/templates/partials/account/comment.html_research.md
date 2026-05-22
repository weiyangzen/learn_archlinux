# Research: sources/arch-packaging/aurweb/templates/partials/account/comment.html

## Purpose
Renders one account-comment entry header and body for package comments, including deleted/edited state handling and permission-aware visibility.

## Important Symbols / Config
- `comment`: primary record object with fields used here: `ID`, `CommentTS`, `DelTS`, `PackageBase.Name`, `Deleter`, `Editor`, `EditedTS`.
- `request.user`: caller context for permissions/preferences.
- `creds.COMMENT_VIEW_DELETED`: credential gate allowing view of deleted comments when approved by deleter.
- `request.user.HideDeletedComments`: user preference suppressing deleted comments from display.
- `timezone`: target timezone used with `dt | as_timezone(timezone)` (assigned to `commented_at`/`edited_on`, though not directly rendered).
- `datetime_display(...)`: display formatter for timestamps.
- `tr` filter: i18n translation of static string templates.
- Includes:
  - `partials/comment_actions.html`
  - `partials/comment_content.html`

## Dependencies
- Jinja2 template engine with custom filters/functions (`tr`, `dt`, `as_timezone`, `datetime_display`).
- Routing conventions for links:
  - `/pkgbase/<name>`
  - `/account/<username>/comments#comment-<id>`
  - `/account/<editor_username>`
- Credential model exposed in template context (`creds`, `request.user.has_credential`).

## Integration Role
Acts as a partial in account comment listings. It computes CSS classes for deleted comments, conditionally renders deleted content based on both authorization and user hide preference, and delegates actions/body rendering to shared comment partials for consistency across views.

## Risks
- `safe` is applied after formatting HTML anchors into translated strings; safety depends on trusted data and correct escaping upstream.
- `comment.PackageBase.Name` and `username` are inserted into URLs directly; if normalization/escaping is not guaranteed before context injection, malformed links or injection edge cases are possible.
- `commented_at`/`edited_on` are assigned but not used in output, which may indicate stale code or missed timezone-aware display usage.
- Nested conditionals are dense; policy regressions are easy if visibility rules change.

## Study Notes
- Visibility logic order:
  1. Deleted comment allowed if not deleted OR user has `COMMENT_VIEW_DELETED` approved by the deleter.
  2. Even if allowed, hidden when user preference `HideDeletedComments` is true and `DelTS` exists.
- Header ID format (`comment-<ID>`) anchors navigation from account comments page.
- Edited metadata is appended inline in a `<span class="edited">` only when `comment.Editor` is present.
