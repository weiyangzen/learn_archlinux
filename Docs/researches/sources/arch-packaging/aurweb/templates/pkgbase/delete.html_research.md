# Research: sources/arch-packaging/aurweb/templates/pkgbase/delete.html

## Purpose
Implements the irreversible package-base deletion confirmation page. It informs the operator which packages will be deleted and requires explicit confirmation before submit.

## Important Symbols / Config
- `errors`: translated validation/authorization failures.
- `pkgbase.Name` and `pkgbase.packages.all()`: identifies delete scope.
- `next`: hidden field for post-action redirect flow.
- `comments` textarea with `maxlength="{{ max_chars_comment }}"`.
- Confirmation checkbox `name="confirm" value="1"`.
- Form target: `POST /pkgbase/{{ pkgbase.Name }}/delete`.

## Dependencies
- Extends `partials/layout.html`.
- Depends on backend closure-comment autogeneration when comments omitted.
- Depends on backend workflow that also closes related package requests.

## Integration Role
Provides a critical destructive-action UI within pkgbase moderation/maintenance lifecycle, tied to request closure mechanics.

## Risks
- Strong dependence on server-side confirmation enforcement; client checkbox is not sufficient security.
- Placeholder text is not translated, creating minor localization inconsistency.
- Mis-click risk remains despite warning text; no secondary typed confirmation.

## Study Notes
Pattern mirrors merge/disown templates: warning copy, optional comments for request closure, hidden `next`, and confirmation checkbox.
