# Research: sources/arch-packaging/aurweb/templates/pkgbase/comments/edit.html

## Purpose
This template renders the AUR web UI page for editing an existing package-base comment. It provides the comment edit form, context text about auto-linking and markdown support, and enforces comment size constraints in the UI.

## Important symbols and config
- `comment.PackageBase.Name`: Used in page heading and form action URL to target the correct package base.
- `comment.ID`: Embedded in form action URL to address the specific comment being edited.
- `next`: Hidden input used for post-submit navigation/redirect flow.
- `comment.Comments`: Pre-fills `<textarea>` with existing comment body.
- `max_chars_comment`: Applied to UI text and `maxlength` attribute for client-side length limit.
- `tr` filter: Translation/localization wrapper for user-facing strings.
- `format(...)` + `safe`: Injects a markdown syntax help hyperlink into translated text.

## Dependencies
- Extends `partials/layout.html`, so final page structure/styles/scripts come from the shared layout.
- Depends on backend view/controller context providing `comment`, `next`, and `max_chars_comment`.
- Posts to route pattern `/pkgbase/{name}/comments/{id}` with `method="post"`, so backend must implement update handling there.

## Integration role
- UI endpoint in the package comment lifecycle: this page is the edit stage between viewing comments and submitting an updated comment.
- Connects frontend constraints (`maxlength`) with backend policy (`max_chars_comment` value supplied by server).
- Helps moderation/readability by documenting automatic link conversion and partial markdown support at the point of editing.

## Risks and observations
- Typo in user-facing text: `partiaully` should likely be `partially`; appears inside a translatable string and may propagate to localization catalogs.
- `safe` usage is acceptable here because anchor HTML is static in template code; however, this pattern should remain limited to trusted static fragments.
- Client-side `maxlength` can be bypassed; backend validation must still enforce comment length.
- `textarea` content is directly templated; escaping behavior must remain correct in the templating engine to avoid XSS.

## Study notes
- Template uses straightforward server-rendered form composition without JS dependency.
- Translation and formatting are tightly coupled in one string block; refactors should preserve localization token order.
- Route design uses package base + comment ID, indicating comment edits are scoped under pkgbase resources rather than a global comment endpoint.
