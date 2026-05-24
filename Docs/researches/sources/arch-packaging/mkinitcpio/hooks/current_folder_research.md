# Folder Research: sources/arch-packaging/mkinitcpio/hooks

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 10
- Recursive files: 10
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio/hooks/consolefont`

- Status: `OK`
- Implements an initramfs runtime hook that loads a pre-bundled console font early in boot so prompt/output readability is correct before root filesystem handoff.
- - `run_hook()`: entrypoint executed by mkinitcpio hook framework.

### `sources/arch-packaging/mkinitcpio/hooks/encrypt`

- Status: `OK`
- Handles early-boot block-device decryption in initramfs, supporting LUKS and legacy plain dm-crypt flows, with optional keyfile retrieval and passphrase fallback.
- - `run_hook()`: primary decrypt orchestration.

### `sources/arch-packaging/mkinitcpio/hooks/keymap`

- Status: `OK`
- Loads a keyboard map in initramfs so early console input (notably encryption passphrases) matches user keyboard layout.
- - `run_hook()`: hook entrypoint.

### `sources/arch-packaging/mkinitcpio/hooks/memdisk`

- Status: `OK`
- Detects a memory-backed disk payload and exposes it as an MTD block device in initramfs.
- - `run_hook()`: executes memdisk detection and module loading.

### `sources/arch-packaging/mkinitcpio/hooks/meson.build`

- Status: `OK`
- Defines Meson build/install rules for mkinitcpio runtime hook scripts in this directory.
- - `hooks` array lists managed scripts:

### `sources/arch-packaging/mkinitcpio/hooks/resume`

- Status: `OK`
- Restores hibernated system state by writing resume device identifiers during initramfs boot.
- - `run_hook()`: main resume workflow.

### `sources/arch-packaging/mkinitcpio/hooks/shutdown`

- Status: `OK`
- Prepares shutdown initramfs content by snapshotting current initramfs runtime state and removing module tree before handoff.
- - `run_cleanuphook()`: cleanup-phase entrypoint.

### `sources/arch-packaging/mkinitcpio/hooks/sleep`

- Status: `OK`
- Introduces deterministic wait time (or wait-until-device) in initramfs to accommodate slow hardware/device discovery.
- - `run_hook()`: sleep orchestration.

### `sources/arch-packaging/mkinitcpio/hooks/udev`

- Status: `OK`
- Bootstraps udev in initramfs, triggers kernel uevents, waits for device graph stabilization, and cleanly tears down udev state.
- - `run_earlyhook()`:

### `sources/arch-packaging/mkinitcpio/hooks/usr`

- Status: `OK`
- Mounts a separate `/usr` filesystem defined in target root `fstab` during late initramfs stage.
- - `run_latehook()`: late-phase mount logic.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
