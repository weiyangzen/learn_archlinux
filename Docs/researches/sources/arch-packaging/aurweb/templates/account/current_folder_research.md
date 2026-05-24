# Folder Research: sources/arch-packaging/aurweb/templates/account

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/templates/account/comments.html`

- Status: `OK`
- Renders the account comments page for a specific user, including the page shell, heading, account-linked title text, and a repeated comment partial for each comment record.
- - Extends `partials/layout.html` and writes output in `block pageContent`.

### `sources/arch-packaging/aurweb/templates/account/delete.html`

- Status: `OK`
- Provides the irreversible account deletion confirmation page and credential check form for deleting an AUR account.
- - Extends `partials/layout.html`; content emitted through `pageContent` block.

### `sources/arch-packaging/aurweb/templates/account/edit.html`

- Status: `OK`
- Renders account edit/update flow for administrators or privileged users, including completion state, quick navigation links, and shared account form inclusion.
- - Extends `partials/layout.html` and fills `pageContent`.

### `sources/arch-packaging/aurweb/templates/account/index.html`

- Status: `OK`
- Displays account search results container, either rendering a no-result message or delegating to a reusable results partial.
- - Extends `partials/layout.html`.

### `sources/arch-packaging/aurweb/templates/account/search.html`

- Status: `OK`
- Provides the account search form UI for filtering users by identity fields, account type, suspension status, and result sort order.
- - Extends `partials/layout.html` and renders an `Accounts` page box.

### `sources/arch-packaging/aurweb/templates/account/show.html`

- Status: `OK`
- Renders detailed account profile information, guarded by authentication and partially gated by fine-grained permissions for management links.
- - Extends `partials/layout.html`; primary content is in `pageContent`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
