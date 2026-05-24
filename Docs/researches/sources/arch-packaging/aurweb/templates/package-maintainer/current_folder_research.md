# Folder Research: sources/arch-packaging/aurweb/templates/package-maintainer

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/templates/package-maintainer/index.html`

- Status: `OK`
- Renders the package maintainer voting overview page in aurweb. It presents high-level maintainer statistics and three vote-related sections: current votes, past votes, and a per-maintainer recent-vote summary.
- - `package_maintainer_count`, `active_package_maintainer_count`: displayed in the statistics table.

### `sources/arch-packaging/aurweb/templates/package-maintainer/show.html`

- Status: `OK`
- Renders the detail page for a single package-maintainer proposal/vote. It shows proposal details, conditionally exposes voter results after vote end, and renders either an error message or the voting action form.
- - `voteinfo.End`: vote end timestamp used in time gating.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
