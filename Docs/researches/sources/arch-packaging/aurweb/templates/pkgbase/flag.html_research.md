# Research: sources/arch-packaging/aurweb/templates/pkgbase/flag.html

## Purpose
Provides the form to flag a pkgbase as out-of-date, with guidance to avoid misuse (bug reports, VCS package version misunderstandings).

## Important Symbols / Config
- `pkgbase.packages.all()`: lists affected package names.
- VCS heuristic warning: `pkgbase.Name.endswith(('-cvs', '-svn', '-git', '-hg', '-bzr', '-darcs'))`.
- `errors`: translated list for validation feedback.
- `comments` textarea with `maxlength="{{ max_chars_comment }}"`.
- Submit target: `POST /pkgbase/{{ pkgbase.Name }}/flag`.

## Dependencies
- Extends `partials/layout.html`.
- Relies on backend max comment length and server-side flag policy checks.
- Translation filter `tr` used broadly; one TODO notes translation gap in warning copy.

## Integration Role
Captures structured staleness reports feeding maintainer review workflows and the flag-comment display page.

## Risks
- VCS detection by suffix can miss edge cases or produce false assumptions.
- TODO comment indicates localization incompleteness.
- No inline URL validation despite recommendation to include release links.

## Study Notes
This is a policy-heavy form: the largest portion is behavioral guidance, while the actual input surface is intentionally small.
