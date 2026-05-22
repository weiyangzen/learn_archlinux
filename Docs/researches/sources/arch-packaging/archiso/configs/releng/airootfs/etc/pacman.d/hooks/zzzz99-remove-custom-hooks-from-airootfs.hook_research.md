# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/pacman.d/hooks/zzzz99-remove-custom-hooks-from-airootfs.hook

## Purpose
This pacman hook removes custom hook files used only during ISO construction (workaround for FS#49347) so they are not active when `pacstrap` is run in the live system.

## Important Symbols / Config
- `[Trigger]`
- `Operation = Install`, `Operation = Upgrade`, `Operation = Remove`
- `Type = Package`
- `Target = *` (fires on any package transaction)
- `[Action]`
- `When = PostTransaction`
- `Depends = sh`, `Depends = coreutils`, `Depends = grep`
- `Exec = /bin/sh -c "rm -- $(grep -Frl 'remove from airootfs' /etc/pacman.d/hooks/)"`
- Filename prefix `zzzz99` suggests late ordering among hooks.

## Dependencies
- Shell pipeline tools: POSIX `sh`, `rm` from `coreutils`, `grep`.
- Pacman hook framework across all transaction operations.

## Integration Role
- Safety/cleanup hook for the releng `airootfs` customization phase.
- Scans `/etc/pacman.d/hooks/` for files containing sentinel text `remove from airootfs` and deletes them.
- Coordinates with other build-only hooks (including `uncomment-mirrors.hook`) by using shared marker text.

## Risks
- Command substitution with `rm -- $(...)` can fail noisily or unexpectedly if no matches are found, filenames contain whitespace/newlines, or shell glob/word-splitting edge cases occur.
- `Target = *` on install/upgrade/remove means frequent execution; operationally acceptable but increases exposure to edge-case failures.
- Relies on a text sentinel inside files; accidental marker reuse could delete unintended hooks.

## Study Notes
- Comments document direct provenance: Arch bug tracker FS#49347 workaround.
- This is a self-pruning mechanism for build-time pacman hooks to prevent leakage into live environment behavior.
