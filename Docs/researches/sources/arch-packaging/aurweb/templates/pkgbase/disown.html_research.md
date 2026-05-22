# Research: sources/arch-packaging/aurweb/templates/pkgbase/disown.html

## Purpose
Renders disown workflow for a package base. It supports both self-disown (maintainer/co-maintainer path) and moderator-style disown (non-maintainer path with closure-comment behavior).

## Important Symbols / Config
- `is_maint`, `is_comaint`: branch UI behavior.
- If requester is not maintainer/co-maintainer:
  - shows closure notice,
  - shows comments textarea (`maxlength="{{ max_chars_comment }}"`).
- Else path injects hidden empty `comments` field.
- Confirmation checkbox `name="confirm" value="1"`.
- Form target: `POST /pkgbase/{{ pkgbase.Name }}/disown`.

## Dependencies
- Extends `partials/layout.html`.
- Uses `pkgbase.packages.all()` for human review of affected packages.
- Relies on backend role checks and request-closing side effects.

## Integration Role
Bridges ownership transitions in package governance; complements orphan request flow by providing the direct execution endpoint.

## Risks
- UI role branching can confuse users if they do not understand why comment input appears/disappears.
- Hidden empty comments field could mask accidental omissions unless backend enforces policy.
- As with other forms, all security checks must be server-side.

## Study Notes
Good example of permission-sensitive rendering in Jinja with minimal front-end logic while preserving a unified form endpoint.
