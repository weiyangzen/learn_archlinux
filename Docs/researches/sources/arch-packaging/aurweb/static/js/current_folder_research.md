# Folder Research: sources/arch-packaging/aurweb/static/js

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 7
- Recursive files: 7
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/static/js/comment-edit.js`

- Status: `OK`
- Implements async “edit comment” behavior on package base pages: locate the clicked comment, fetch server-rendered edit form HTML, inject it inline, and focus the textarea.
- - `add_busy_indicator(sibling)`: inserts spinner image (`/static/images/ajax-loader.gif`) after trigger element.

### `sources/arch-packaging/aurweb/static/js/copy.js`

- Status: `OK`
- Adds click-to-copy behavior for elements marked with `.copy`.
- - DOMContentLoaded hook scans `document.querySelectorAll('.copy')`.

### `sources/arch-packaging/aurweb/static/js/typeahead-home.js`

- Status: `OK`
- Bootstraps home-page package search autocomplete by wiring home search field/form into shared `typeahead` module.
- - `input`: `#pkgsearch-field`

### `sources/arch-packaging/aurweb/static/js/typeahead-pkgbase-merge.js`

- Status: `OK`
- Enables package-base autocomplete for merge target field in merge workflow.
- - `input`: `#merge_into`

### `sources/arch-packaging/aurweb/static/js/typeahead-pkgbase-request.js`

- Status: `OK`
- Controls request-form UI dynamics (merge section + contextual hints) and initializes package-base autocomplete for merge target in request creation flow.
- - `showHideMergeSection()`: toggles `#merge_section` by `#id_type` value (`'merge'` shows, otherwise hides).

### `sources/arch-packaging/aurweb/static/js/typeahead-requests.js`

- Status: `OK`
- Initializes package-base autocomplete for requests/todo filtering form.
- - `input`: `#id_filter_pkg_name`

### `sources/arch-packaging/aurweb/static/js/typeahead.js`

- Status: `OK`
- Defines reusable client-side autocomplete module (`typeahead`) for package/package-base suggestions, including RPC fetch, dropdown rendering, keyboard navigation, and optional submit-on-select behavior.
- - Module state: `input`, `form`, `suggest_type`, `list`, `submit` (closure-scoped mutable globals).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
