# Research: sources/arch-packaging/aurweb/aurweb/routers/packages.py

## Purpose
Handles package listing/search, single package detail views, and bulk package actions from package list UI.

## Important Symbols / Config
- Routes:
- `GET /packages`
- `GET /packages/{name}`
- `POST /packages` (bulk actions)
- Core search path:
- `packages_get(...)` builds filters, sort, pagination, and cached query/count.
- Bulk action callbacks:
- `packages_unflag`, `packages_notify`, `packages_unnotify`, `packages_adopt`, `packages_disown`, `packages_delete`.
- `PACKAGE_ACTIONS`: action-string to callback dispatch map.
- Config:
- `options.max_search_results`
- `cache.expiry_time_search`

## Dependencies
- Search/build helpers: `PackageSearch`, `hash_query`, `db_count_cache`, `db_query_cache`.
- Package detail helpers: dependency lookups and relation grouping (`pkgutil.*`).
- Credential gates: multiple `creds.PKGBASE_*` checks.
- Package base action layer: `aurweb.pkgbase.actions` for mutating operations.

## Integration Role
Main package discovery and package-management UI backend. It links browsing/search concerns to package-base mutation operations used by maintainers and privileged users.

## Risks
- Bulk action behavior depends on deduplicating package IDs into base sets; bugs here can create partial updates.
- Several errors are marked TODO for translation and can reduce UX quality for non-English users.
- Delete action logs audit info but performs destructive operations; authorization and selection integrity are critical.

## Study Notes
- Maintainer/comaintainer/submitter searches intentionally avoid whitespace tokenization to preserve exact username matching.
- Package detail view performs batched dependency provider lookup to reduce per-dependency query overhead.
