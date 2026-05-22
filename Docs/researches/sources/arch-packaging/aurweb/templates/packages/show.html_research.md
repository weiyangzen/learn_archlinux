# Research: `sources/arch-packaging/aurweb/templates/packages/show.html`

## Purpose
Package detail page template for a single package view. It composes the search header, package identity/details, actions, metadata, and comment system entrypoints.

## Important Symbols And Config
- Template inheritance: `{% extends "partials/layout.html" %}` and `pageContent` block.
- Core context objects:
  - `package` (`Name`, `Version`) used in title and downstream partials.
  - `pkgbase` (`ID`) used for comments context.
- Local template flags/aliases:
  - `show_package_details = True` before including details partial.
  - `pkgname = package.Name` and `pkgbase_id = pkgbase.ID` for comments partial.
- Client-side dependency:
  - `/static/js/comment-edit.js` loaded for inline/on-the-fly comment editing.

## Dependencies
- Includes:
  - `partials/packages/search.html`
  - `partials/packages/actions.html`
  - `partials/packages/details.html`
  - `partials/packages/package_metadata.html`
  - `partials/packages/comments.html`
- Expected translation filter:
  - `tr` used in heading label (`Package Details`).

## Integration Role
Serves as the package-centric route view (`/packages/<name>` style) that stitches together functional subviews: read-only details/metadata, interactive actions, and comments. It also carries forward search UI continuity by including the shared search partial at top.

## Risks
- Tight coupling to partial expectations: missing `pkgbase` or shape changes in `package` can break comments/details includes.
- Static JS inclusion assumes script availability and compatibility; failures degrade inline comment editing behavior.
- `show_package_details` flag is implicit contract with details partial; undocumented changes there may silently alter rendered fields.

## Study Notes
- Composition is intentionally thin; most behavior lives in partial templates and associated JS.
- The page establishes comment context variables explicitly just before comments include, making data flow easy to trace.
- Useful follow-up review points: permissions around actions/comments and graceful fallback when comment JS is unavailable.
