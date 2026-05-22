# Research: sources/arch-packaging/aurweb/templates/account/comments.html

## Purpose
Renders the account comments page for a specific user, including the page shell, heading, account-linked title text, and a repeated comment partial for each comment record.

## Important Symbols and Config
- Extends `partials/layout.html` and writes output in `block pageContent`.
- Uses translation filter `| tr` for visible strings.
- Formats a heading string (`Comments for %s%s%s`) with a manually assembled anchor to `/account/<username>` and marks it `| safe`.
- Includes client script `/static/js/comment-edit.js` for in-page comment editing behavior.
- Iterates `comments` and includes `partials/account/comment.html` for each item.
- Expected context variables: `username`, `comments`.

## Dependencies
- Template dependencies: `partials/layout.html`, `partials/account/comment.html`.
- Static asset dependency: `/static/js/comment-edit.js`.
- Runtime templating helpers: `tr`, `format`, `safe`.

## Integration Role
Acts as the account-comment listing view in the AUR account area. It composes shared layout + comment item partials while relying on JS for interactive editing.

## Risks
- `| safe` is used around formatted HTML in the title; safety depends on upstream escaping guarantees for `username` and format behavior.
- Page behavior can degrade if `comment-edit.js` fails to load or if per-comment partial markup drifts from JS expectations.

## Study Notes
- Presentation logic is minimal; most comment rendering responsibility is delegated to `partials/account/comment.html`.
- Route conventions are hardcoded (e.g., `/account/%s`), indicating tight coupling with current URL patterns.
