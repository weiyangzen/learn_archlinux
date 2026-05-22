# Research: sources/arch-packaging/mkinitcpio/libalpm/hooks/60-mkinitcpio-remove.hook

## Purpose
This libalpm hook triggers initramfs cleanup before a transaction when kernel images or mkinitcpio packages are being removed. It ensures stale initcpio artifacts are removed in sync with kernel/package removal operations.

## Important Symbols / Config
- `[Trigger]` `Type = Path`, `Operation = Remove`, `Target = usr/lib/modules/*/vmlinuz`
- `[Trigger]` `Type = Package`, `Operation = Remove`, `Target = mkinitcpio`, `mkinitcpio-git`
- `[Action]` `When = PreTransaction`
- `[Action]` `Exec = /usr/share/libalpm/scripts/mkinitcpio remove`
- `NeedsTargets` passes matched targets to the action script.

## Dependencies
- pacman/libalpm hook execution system.
- External script: `/usr/share/libalpm/scripts/mkinitcpio` with `remove` subcommand.
- Expected filesystem layout under `/usr/lib/modules/*/vmlinuz`.

## Integration Role
Acts as a pre-transaction safeguard in Arch package lifecycle. It coordinates with mkinitcpio’s script logic so removal events are processed before package transaction finalization.

## Risks
- Broad path glob could match multiple kernels; script correctness is critical.
- If the external script path/subcommand changes, hook becomes broken but still installable.
- PreTransaction failures can block package operations.

## Study Notes
- Complements the post-transaction install/update hook (`90-mkinitcpio-install.hook`) to form remove/install lifecycle coverage.
- The explicit package triggers (`mkinitcpio`, `mkinitcpio-git`) ensure behavior even without direct kernel path matches.
