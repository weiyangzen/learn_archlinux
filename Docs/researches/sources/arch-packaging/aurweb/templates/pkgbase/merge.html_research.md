# Research: sources/arch-packaging/aurweb/templates/pkgbase/merge.html

## Purpose
Implements irreversible pkgbase merge UI: merge current base into target base, delete current package set, and close related requests.

## Important Symbols / Config
- `errors`: translated validation errors.
- `pkgbase.packages.all()`: enumerates packages that will be deleted.
- Hidden `next` field for redirect continuation.
- `comments` textarea with `maxlength="{{ max_chars_comment }}"`.
- Target input: `name="into"`, default `value="{{ into }}"`, `autocomplete="off"`.
- Confirmation checkbox `name="confirm"`.
- Form target: `POST /pkgbase/{{ pkgbase.Name }}/merge`.
- JS: `/static/js/typeahead-pkgbase-merge.js` for target lookup assistance.

## Dependencies
- Extends `partials/layout.html`.
- Relies on backend merge semantics, closure-comment fallback, and validation that target exists and is legal.

## Integration Role
High-impact admin/maintenance action in package lifecycle, linked to request handling and package identity consolidation.

## Risks
- Irreversible operation; UI protection is textual + checkbox only.
- Typeahead aids UX but introduces dependency on client JS availability.
- Potential accidental self-merge/invalid target unless backend hard-blocks.

## Study Notes
Follows the same destructive-action pattern as delete/disown while adding target-discovery affordance via typeahead.
