# Research: `details.html`

## Purpose
Renders primary package/package-base details table including clone URLs, metadata, maintainership, votes/popularity, timestamps, and optional package-specific fields.

## Important Symbols / Config
- Clone URLs: `git_clone_uri_anon`, `git_clone_uri_priv` formatted with `pkgbase.Name`.
- Conditional block `show_package_details` controls package-level fields (description, URL, licenses/groups/conflicts/provides/replaces).
- Keyword editing is permission-gated by `creds.PKGBASE_SET_KEYWORDS` with maintainer/comaintainer approval.
- Maintainer/comaintainer display varies by auth state.
- Voter list link gated by `creds.PKGBASE_LIST_VOTERS`.
- Includes `/static/js/copy.js` for click-to-copy links.

## Dependencies
- Expects rich context: `pkgbase`, optional `package`, dependency lists (`licenses`, `groups`, etc.), `comaintainers`, `popularity`.
- Uses filters/helpers: `tr`, `number_format`, `datetime_display`, `account_url`, `join`.
- Requires POST route for keyword updates: `/pkgbase/<name>/keywords`.

## Integration Role
Core informational block for package and pkgbase pages; bridges read-only package metadata with maintainer-editable tags/keywords.

## Risks
- Many optional variables increase chance of missing-context template failures in alternate render paths.
- Keyword update form lacks visible CSRF token in template.
- Copy script dependency can silently degrade UX if static asset path changes.

## Study Notes
- Supports both anonymous and authenticated identity linking behavior.
- Combines package and pkgbase concerns, controlled by `show_package_details`.
