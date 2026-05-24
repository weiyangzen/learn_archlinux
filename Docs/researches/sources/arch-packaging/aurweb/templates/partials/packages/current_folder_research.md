# Folder Research: sources/arch-packaging/aurweb/templates/partials/packages

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 15
- Recursive files: 15
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/templates/partials/packages/actions.html`

- Status: `OK`
- Renders the package details page action panel (`Package Actions`) for a `pkgbase`, combining read-only links and stateful user actions (vote, notify, flag, requests, adopt/disown, admin actions).
- - Required context: `pkgbase.Name`; state booleans like `out_of_date`, `voted`, `notified`; `requests` count.

### `sources/arch-packaging/aurweb/templates/partials/packages/comment.html`

- Status: `OK`
- Renders a single package comment entry with author metadata, timestamps, edit history, deletion visibility rules, and action/content sub-partials.
- - Core object: `comment` (`User`, `Deleter`, `Editor`, `CommentTS`, `EditedTS`, `DelTS`, `ID`).

### `sources/arch-packaging/aurweb/templates/partials/packages/comment_form.html`

- Status: `OK`
- Provides both create and edit comment forms for pkgbase pages, switching action URL and button labels based on presence of `comment`.
- - `action` route selection:

### `sources/arch-packaging/aurweb/templates/partials/packages/comments.html`

- Status: `OK`
- Composes the full comments section on package pages: add-comment box, pinned comments, latest comments, and pagination controls.
- - Auth gate: add form shown only if `request.user.is_authenticated()`.

### `sources/arch-packaging/aurweb/templates/partials/packages/details.html`

- Status: `OK`
- Renders primary package/package-base details table including clone URLs, metadata, maintainership, votes/popularity, timestamps, and optional package-specific fields.
- - Clone URLs: `git_clone_uri_anon`, `git_clone_uri_priv` formatted with `pkgbase.Name`.

### `sources/arch-packaging/aurweb/templates/partials/packages/package_metadata.html`

- Status: `OK`
- Displays dependency graph surfaces for a package: dependencies, reverse dependencies, and source file links, with truncation controls and virtual provider annotations.
- - Counts/limits: `dependencies_count`, `required_by_count`, `max_listing`, flags `all_deps`, `all_reqs`.

### `sources/arch-packaging/aurweb/templates/partials/packages/pkgbase_metadata.html`

- Status: `OK`
- Lists all package names belonging to a package base (`pkgbase`) with links to individual package detail pages.
- - Inputs: `packages_count`, iterable `packages` with `result.Name`.

### `sources/arch-packaging/aurweb/templates/partials/packages/requests.html`

- Status: `OK`
- Renders tabular view of package requests (e.g., deletion/merge/orphan-related workflow requests) with package linkage, filer, date, and status.
- - Iteration object: `requests` with fields `PackageBase`, `PackageBaseName`, `RequestType`, `MergeBaseName`, `Comments`, `User`, `RequestTS`.

### `sources/arch-packaging/aurweb/templates/partials/packages/results.html`

- Status: `OK`
- Renders a simpler package list result table (name/version/votes/popularity/description/maintainer), with optional voted/notify columns for authenticated users.
- - Optional table id via `table_id`.

### `sources/arch-packaging/aurweb/templates/partials/packages/search.html`

- Status: `OK`
- Provides the full advanced package search criteria form, including search domain, query text, out-of-date filter, sorting, sort direction, and page size.
- - Form submits `GET /packages` and resets offset with hidden `O=0`.

### `sources/arch-packaging/aurweb/templates/partials/packages/search_actions.html`

- Status: `OK`
- Renders bulk action controls for selected search results, including action dropdown, confirmation checkbox, and submit button.
- - Action values: `unflag`, `adopt`, `disown`, `delete` (privileged), `notify`, `unnotify`.

### `sources/arch-packaging/aurweb/templates/partials/packages/search_results.html`

- Status: `OK`
- Renders the main searchable/sortable package results table with optional selection checkboxes and authenticated-only voted/notify columns.
- - Computes `reverse_order` from `SO` for clickable sort toggling.

### `sources/arch-packaging/aurweb/templates/partials/packages/search_widget.html`

- Status: `OK`
- Provides compact sidebar/header package search widget for quick keyword searches.
- - GET form to `/packages` with hidden `O=0` offset reset.

### `sources/arch-packaging/aurweb/templates/partials/packages/statistics.html`

- Status: `OK`
- Displays platform/package aggregate statistics and optionally includes personalized “My Statistics” for authenticated users.
- - Metrics rendered: `package_count`, `orphan_count`, `seven_days_old_added`, `seven_days_old_updated`, `year_old_updated`, `never_updated`, `user_count`, `package_maintainer_count`.

### `sources/arch-packaging/aurweb/templates/partials/packages/updates.html`

- Status: `OK`
- Renders recent package updates widget with RSS links for latest and modified package feeds.
- - Title links to expanded listing: `/packages/?SB=l&SO=d`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
