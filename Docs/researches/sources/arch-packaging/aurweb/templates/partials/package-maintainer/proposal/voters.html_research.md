# Research: `voters.html`

## Source
- Path: `sources/arch-packaging/aurweb/templates/partials/package-maintainer/proposal/voters.html`
- Size: 250 bytes
- Type: HTML/Jinja2 template fragment

## Purpose
Displays the list of users who have voted on a proposal, with direct links to each voter account page.

## Important Symbols And Template Inputs
- `voters`: iterable collection of voter objects.
- `voter.Username`: identifier used for both display and URL segment.
- Filters:
  - `tr` for heading localization,
  - `quote_plus` for URL path safety,
  - `e` for escaped username rendering.

## Rendering/Behavior Notes
- Renders localized heading `Voters` and unordered list `#voters`.
- Each list item links to `/account/<username>` using URL-encoded username.
- Loop-only structure; no explicit empty-state branch in this partial.

## Dependencies
- Backend context that supplies `voters` in expected object shape.
- Account route availability at `/account/<username>`.
- Template filter support for `quote_plus` and `e`.

## Integration Role
Read-only transparency component in proposal detail pages, complementing aggregate vote stats with concrete participant identity.

## Risks / Observations
- No built-in empty message can produce a blank section when `voters` is empty.
- Uses usernames directly in route path; account route assumptions must stay stable.
- Privacy expectations for voter disclosure are enforced elsewhere, not in this template.

## Study Notes
- If product policy changes around anonymity, this partial is a direct control point for exposure.
- Consider adding empty-state copy at call site if blank list is undesirable UX.
