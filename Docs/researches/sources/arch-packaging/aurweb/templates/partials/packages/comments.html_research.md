# Research: `comments.html`

## Purpose
Composes the full comments section on package pages: add-comment box, pinned comments, latest comments, and pagination controls.

## Important Symbols / Config
- Auth gate: add form shown only if `request.user.is_authenticated()`.
- Inputs referenced by comments listing logic: `pinned_comments`, `comments`, `comments_total`, `O`, `PP`, `prefix`.
- Pagination variables: `page = int(O / PP)`, `pages = ceil(comments_total / PP)`.
- Uses `pager_nav` filter for top and bottom navigation.

## Dependencies
- Includes partials:
  - `partials/packages/comment_form.html`
  - `partials/packages/comment.html`
- Relies on comments query objects supporting `.count()` and `.all()`.

## Integration Role
Container-level orchestrator for comment UX; delegates row rendering to `comment.html` and editing/new submission to `comment_form.html`.

## Risks
- Required context comment header lists `pkgname`/`pkgbase-id` but template actually uses `pkgbase` via included form; mismatch can confuse maintainers.
- Division-based page math requires numeric `O` and `PP` integrity.

## Study Notes
- Clean separation between pinned and chronological streams.
- Duplicate pager at header/footer improves long-thread navigation.
