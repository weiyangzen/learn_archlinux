# Research: `sources/arch-packaging/aurweb/templates/partials/comment_content.html`

## Purpose
Displays comment body content and applies deleted-state styling.

## Important Symbols And Config
- Computes CSS class:
- Base: `article-content`
- Adds `comment-deleted` when `comment.Deleter` is set.
- Content source preference:
- `comment.RenderedComment | safe` if available.
- Fallback to raw `comment.Comments`.

## Dependencies
- Comment object fields: `ID`, `RenderedComment`, `Comments`, `Deleter`.
- CSS styles for `article-content` and `comment-deleted`.

## Integration Role
Central rendering point for comment text in package discussions, coordinating markdown/rendered output and moderation-state presentation.

## Risks
- `safe` relies on backend sanitization of `RenderedComment`; unsafe renderer output would lead to XSS.
- Fallback raw comments path may render unformatted text inconsistently with expected markdown output.

## Study Notes
- ID naming convention (`comment-<id>-content`) supports JS targeting for in-place edits/reloads.
