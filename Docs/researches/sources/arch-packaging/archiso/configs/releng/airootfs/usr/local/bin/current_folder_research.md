# Folder Research: sources/arch-packaging/archiso/configs/releng/airootfs/usr/local/bin

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archiso/configs/releng/airootfs/usr/local/bin/Installation_guide`

- Status: `OK`
- Small launcher script in the ArchISO releng live environment that opens the official Arch Wiki installation guide in the user’s default URL handler.
- - `exec xdg-open 'https://wiki.archlinux.org/title/Installation_guide'`: replaces the shell process and delegates URL opening.

### `sources/arch-packaging/archiso/configs/releng/airootfs/usr/local/bin/choose-mirror`

- Status: `OK`
- Boot-time helper that rewrites pacman mirror configuration based on kernel command-line parameters in the ArchISO live environment.
- - `get_cmdline()`: parses `/proc/cmdline` tokens and extracts `<key>=<value>` entries.

### `sources/arch-packaging/archiso/configs/releng/airootfs/usr/local/bin/livecd-sound`

- Status: `OK`
- Live media audio initialization and sound-card selection utility. It can unmute/configure mixer controls across cards and assist users in selecting a default playback card using audible prompts.
- - CLI options:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
