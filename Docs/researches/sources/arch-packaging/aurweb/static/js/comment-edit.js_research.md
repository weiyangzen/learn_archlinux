# Research: sources/arch-packaging/aurweb/static/js/comment-edit.js

## Purpose
Implements async “edit comment” behavior on package base pages: locate the clicked comment, fetch server-rendered edit form HTML, inject it inline, and focus the textarea.

## Important Symbols / Config
- `add_busy_indicator(sibling)`: inserts spinner image (`/static/images/ajax-loader.gif`) after trigger element.
- `remove_busy_indicator(sibling)`: removes immediate next sibling, assumed to be spinner.
- `getParentsUntil(elem, className)`: climbs DOM to nearest matching ancestor (used with `.comment-header`).
- `handleEditCommentClick(event, pkgbasename)`: main flow; derives `comment_id` from `comment-header-*` id, calls `GET /pkgbase/<pkgbase>/comments/<id>/form?next=<pathname>` with `credentials: 'same-origin'`, injects `data.form`.

## Dependencies
- Browser DOM APIs (`querySelector`, `insertAdjacentElement`, ancestor traversal).
- Fetch API and JSON response contract (`{ form: "..." }`).
- Existing page markup conventions:
- Comment header id contains comment id after `-`.
- Editable container is `nextElementSibling` of header.

## Integration Role
Bridges static comment display and server-side edit form rendering without full-page navigation. Keeps CSP-safe external JS handling for interactive edit behavior.

## Risks
- `remove_busy_indicator` blindly removes `nextElementSibling`; DOM drift can remove wrong node.
- No null-guards for missing `.comment-header`, malformed ids, or absent textarea.
- `replace` path depends on server always returning valid JSON and `form` key.
- Error handling logs only to console; no user-facing failure feedback.

## Study Notes
- Endpoint pattern and `next` propagation imply backend wants redirect context after submit.
- Spinner dimensions are numeric (auto-coerced to px in style fields).
- Handler is likely bound from templates; verify where `handleEditCommentClick` is attached when tracing full comment lifecycle.
