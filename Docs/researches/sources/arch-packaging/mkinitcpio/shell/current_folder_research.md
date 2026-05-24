# Folder Research: sources/arch-packaging/mkinitcpio/shell

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio/shell/bash-completion`

- Status: `OK`
- Provides Bash completion logic for `mkinitcpio` and `lsinitcpio`. It offers option completion plus context-aware argument completion for files, directories, kernel images, presets, and hooks.
- - `_detect_kver()`: Calls mkinitcpio helper functions script (`$MKINITCPIO_LIBRARY/functions` fallback `@INITCPIO_LIBDIR@/functions`) to validate and extract kernel version metadata from candidate files.

### `sources/arch-packaging/mkinitcpio/shell/meson.build`

- Status: `OK`
- Defines build/install rules for mkinitcpio shell completion assets (Bash and Zsh) using Meson.
- - `configure_file(input: 'bash-completion', output: 'mkinitcpio', configuration: conf_data, install_dir: bashcompletiondir, install_tag: 'completions')`

### `sources/arch-packaging/mkinitcpio/shell/zsh-completion`

- Status: `OK`
- Implements Zsh completion for `mkinitcpio` and `lsinitcpio` using native `_arguments` grammar, including rich option docs and domain-specific argument completion.
- - `#compdef lsinitcpio mkinitcpio`: Registers one completion script for both commands.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
