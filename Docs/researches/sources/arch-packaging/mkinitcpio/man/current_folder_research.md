# Folder Research: sources/arch-packaging/mkinitcpio/man

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 4
- Recursive files: 4
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio/man/lsinitcpio.1.adoc`

- Status: `OK`
- Defines the `lsinitcpio(1)` man page in AsciiDoc. It documents how to inspect mkinitcpio-generated initramfs images, including listing, extracting, and split-viewing early/main CPIO sections.
- - Manpage metadata attributes: `:manmanual:`, `:mansource:`, `:manversion:` with `@VERSION@` substitution.

### `sources/arch-packaging/mkinitcpio/man/meson.build`

- Status: `OK`
- Meson build script for mkinitcpio manual pages. It controls whether docs are built, how AsciiDoc/man conversions occur, distribution-time doc generation hooks, and install of resulting manpages.
- - Gate: `if not want_docs` then `subdir_done()` to skip all doc work.

### `sources/arch-packaging/mkinitcpio/man/mkinitcpio.8.adoc`

- Status: `OK`
- Primary operational man page for `mkinitcpio(8)`. It specifies command-line interface, preset model, install-hook API, runtime-hook semantics, and early CPIO/UKI behavior used to build Arch Linux initramfs images.
- - Global command options documented in depth: `-c`, `-g`, `-k`, `-p`, `-P`, `-R`, `-S`, `-A`, `-I`, `-t`, `-r`, `-z`, `--nopost`, `-U` and verbosity/help/version controls.

### `sources/arch-packaging/mkinitcpio/man/mkinitcpio.conf.5.adoc`

- Status: `OK`
- Defines the `mkinitcpio.conf(5)` configuration reference, documenting image-content and compression-related variables consumed by `mkinitcpio`.
- - Config path model:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
