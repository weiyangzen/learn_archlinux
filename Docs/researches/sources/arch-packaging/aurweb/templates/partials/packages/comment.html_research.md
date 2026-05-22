# Research: `comment.html`

## Purpose
Renders a single package comment entry with author metadata, timestamps, edit history, deletion visibility rules, and action/content sub-partials.

## Important Symbols / Config
- Core object: `comment` (`User`, `Deleter`, `Editor`, `CommentTS`, `EditedTS`, `DelTS`, `ID`).
- CSS state classes: `comment-deleted` added to header/content when deleted.
- Visibility checks:
  - Deleted comment viewing: `creds.COMMENT_VIEW_DELETED` with `approved=[comment.Deleter]`.
  - User preference suppression: `request.user.HideDeletedComments`.
- Includes: `partials/comment_actions.html`, `partials/comment_content.html`.

## Dependencies
- Time formatting chain: `dt`, `as_timezone(timezone)`, `datetime_display`.
- Account links depend on `/account/<username>` route and authenticated session.
- Translation and safe HTML rendering via `tr` and `safe`.

## Integration Role
Serves as reusable atomic renderer for pinned/latest comment lists while centralizing sensitive deletion/edit presentation rules.

## Risks
- `comment.User.Username` is referenced before null fallback assignment; template engine must tolerate absent nested attrs or this can error for deleted users.
- `safe` usage on composed strings relies on upstream escaping discipline.

## Study Notes
- Combines strict moderation logic with user-facing chronology in one place.
- Uses `<deleted-account>` placeholder to preserve thread continuity after account removal.
