# Research: `sources/arch-packaging/archinstall/archinstall/scripts/guided.py`

## Purpose
Primary guided-install entrypoint for `archinstall`. It drives menu collection, configuration persistence/confirmation, filesystem mutation, and full OS provisioning through `Installer`.

## Important symbols / config
- `show_menu(...)`: builds `GlobalMenu`, includes upgrade notice from `check_version_upgrade()`, exits on cancel.
- `perform_installation(...)`: full install workflow and post-install actions.
- `main(...)`: orchestration for menu/config/validation/filesystem/app install.
- Critical enums/models:
- `DiskLayoutType.Pre_mount` path branching.
- `EncryptionType.NO_ENCRYPTION` gate for key-file generation.
- `Bootloader.NO_BOOTLOADER` skip condition.
- `PostInstallationAction` (`EXIT`, `REBOOT`, `CHROOT`).
- Uses persisted config via `ConfigurationOutput.write_debug()` and `.save()`.

## Dependencies
- Core install stack: `Installer`, `FilesystemHandler`, `MirrorListHandler`, `AuthenticationHandler`, `ApplicationHandler`, `profile_handler`.
- Validation/UI: `validate_bootloader_layout`, `GlobalMenu`, `tui`, `delayed_warning`, translation `tr`.
- Network/packages/services/custom hooks: `install_network_config`, additional packages, services, custom commands, btrfs snapshots.

## Integration role
- Acts as the feature-complete installer script in this folder.
- Bridges user-selected config to low-level operations in `archinstall.lib.*`.
- Ensures both pre-install (`on_target=False`) and target-time (`on_target=True`) mirror application.
- Provides safety gate for silent/config-file mode with explicit bootloader-layout validation before destructive operations.

## Risks
- Highly stateful execution path; failures can happen at many config-dependent branches.
- Calls `os.system('reboot')`; external command execution and system context assumptions apply.
- Broad `except Exception: pass` around chroot shell hides root-cause diagnostics.
- Recursive `main(...)` re-entry on abort/warning rejection can repeat flow indefinitely if user repeatedly cancels.

## Study notes
- Install sequence is: mount -> sanity check -> optional encryption key files -> base install -> mirrors-on-target -> swap/bootloader/network/auth/apps/profile/packages/time/NTP/accessibility -> snapshots -> custom commands -> `genfstab`.
- `run_mkinitcpio` is disabled when UKI mode is enabled in bootloader config.
- Post-install profile hooks run in two phases: `post_install(...)` then optional user `provision(...)`.
