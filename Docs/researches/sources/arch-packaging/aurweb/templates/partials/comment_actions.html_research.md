# Research: `sources/arch-packaging/aurweb/templates/partials/comment_actions.html`

## Purpose
Renders per-comment moderation/action controls: delete, edit, pin/unpin, and undelete, based on comment state and user permissions.

## Important Symbols And Config
- Context symbols: `comment`, `request.url.path`, `creds`, `request.user.nonce`.
- Permission checks:
- `creds.COMMENT_DELETE` approved against comment author.
- `creds.COMMENT_EDIT` approved against comment author.
- `creds.COMMENT_PIN` approved against `comment.maintainers()`.
- `creds.COMMENT_UNDELETE` approved against comment author.
- Action endpoints:
- `/pkgbase/<base>/comments/<id>/delete|edit|pin|unpin|undelete`
- Inline JS hook:
- Binds `handleEditCommentClick(event, "<pkgbase>")` on `DOMContentLoaded`.

## Dependencies
- Backend comment model fields: `ID`, `User`, `PackageBase.Name`, `PinnedTS`, `Deleter`.
- Client JS must provide `handleEditCommentClick`.
- CSP nonce support via `request.user.nonce`.

## Integration Role
Implements the operational controls for comment lifecycle management and moderation within package pages, bridging server authorization, route conventions, and frontend edit behavior.

## Risks
- Inline script per comment can add DOM/event overhead on large comment lists.
- UI permission checks must mirror backend route checks; mismatch may expose confusing failures.
- Action forms use image submit controls with tiny icons; accessibility can degrade despite `alt`/`title`.

## Study Notes
- Branching first on `comment.Deleter` clearly separates active-comment actions from undelete flow.
- Consistently forwards `next=request.url.path`, preserving user return location after actions.
