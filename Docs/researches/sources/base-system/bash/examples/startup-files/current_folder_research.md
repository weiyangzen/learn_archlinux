# Folder Research: sources/base-system/bash/examples/startup-files

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bash/examples/startup-files/Bash_aliases`

- Status: `OK`
- Provides interactive convenience aliases and helper shell functions intended to be sourced from a user `~/.bash_aliases` file. It extends baseline bash sessions with cleanup utilities, history/job shortcuts, and csh-s...
- - `alias texclean=...`: removes common TeX build byproducts.

### `sources/base-system/bash/examples/startup-files/Bash_profile`

- Status: `OK`
- Sample login-shell initializer (Brian Fox variant). It sets minimal login-shell state and then delegates most setup to a per-user or canonical bashrc file.
- - `default_dir=/usr/local/lib/`: fallback location for canonical startup files.

### `sources/base-system/bash/examples/startup-files/Bashrc.bfox`

- Status: `OK`
- Comprehensive sample `.bashrc` (Brian Fox variant) for interactive sessions. It sets environment defaults, PATH composition, shell options, and loads user aliases.
- - `umask 002`: group-writable file defaults.

### `sources/base-system/bash/examples/startup-files/README`

- Status: `OK`
- Index and provenance note for the sample startup files directory. It explains authorship split and identifies each sample file's intent.
- - Provenance statement:

### `sources/base-system/bash/examples/startup-files/bash-profile`

- Status: `OK`
- Sample login-shell profile (Chet Ramey variant) that defines user environment variables, prompt settings, editor/pager tools, mail/history handling, and then sources `~/.bashrc`.
- - Mail/history:

### `sources/base-system/bash/examples/startup-files/bashrc`

- Status: `OK`
- Interactive-only bashrc sample (Chet Ramey variant) focused on aliases and utility functions for process management, terminal behavior, file ops, and convenience wrappers.
- - Interactivity gate:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
