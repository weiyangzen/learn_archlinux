# Folder Research: sources/arch-packaging/aurweb/static/css

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 6
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/aurweb/static/css/archnavbar`

## Direct File Signals

### `sources/arch-packaging/aurweb/static/css/archweb.css`

- Status: `OK`
- Primary shared stylesheet for Arch web properties. It defines the global Arch navbar, reset/base typography, 2-column layout, reusable table/form components, and many page-specific modules (news, package listings/deta...
- - Global shell: `#archnavbar`, `#archnavbarlogo`, `#archnavbarlist` with aggressive `!important` to resist host stylesheet conflicts.

### `sources/arch-packaging/aurweb/static/css/aurweb.css`

- Status: `OK`
- AUR-specific override/extension stylesheet layered on `archweb.css`. It adjusts branding, package/comment interaction styling, and several AUR workflow UI details without redefining the whole base theme.
- - Branding overrides: `#archnavbar.anb-aur ...` active nav highlight; `#archnavbarlogo` swapped to `archnavbar/aurlogo.png`.

### `sources/arch-packaging/aurweb/static/css/cgit.css`

- Status: `OK`
- Styling for cgit pages embedded in the Arch/AUR web shell. It combines Arch navbar/header treatment with comprehensive cgit UI styling for repository lists, logs, blobs, diffs, stats graphs, and syntax-highlighted sou...
- - Shared shell: `#archnavbar*`, `#footer`, and AUR-active navbar/logo override for consistent site framing.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
