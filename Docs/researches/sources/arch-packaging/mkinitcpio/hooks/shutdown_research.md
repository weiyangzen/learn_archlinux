# Research: sources/arch-packaging/mkinitcpio/hooks/shutdown

## Purpose
Prepares shutdown initramfs content by snapshotting current initramfs runtime state and removing module tree before handoff.

## Important Symbols and Config
- `run_cleanuphook()`: cleanup-phase entrypoint.
- Actions:
  - `rm -rf /usr/lib/modules`
  - `cp -ax /. /run/initramfs`

## Dependencies
- Core utilities: `rm`, `cp` supporting archive/preserve semantics.
- Writable runtime target: `/run/initramfs`.

## Integration Role
- Executes in cleanup phase after core hook tasks.
- Supports shutdown/reboot workflows that rely on preserved initramfs environment.

## Risks
- Aggressive recursive copy from `/` can be expensive in constrained initramfs memory conditions.
- Removing `/usr/lib/modules` assumes no later cleanup stage needs module files.

## Study Notes
- Script is intentionally minimal and assumes mkinitcpio shutdown pipeline expectations around `/run/initramfs` staging.
