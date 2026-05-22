# Research: sources/arch-packaging/mkinitcpio-archiso/install/archiso_loop_mnt

## Purpose
Minimal mkinitcpio install hook for loop-device boot path support. It only ensures the associated runtime script is packed.

## Important Symbols And Config
- `build()`: calls `add_runscript` only.
- `help()`: documents scope as "boot via loop device".

## Dependencies
- mkinitcpio install-hook API: `add_runscript`.
- Runtime behavior depends on corresponding runtime hook script (outside this file).

## Integration Role
Acts as a thin feature toggle to include loop-mount runtime logic in initramfs when selected in mkinitcpio hooks.

## Risks
- By design it adds no explicit modules/binaries; it assumes prerequisites are provided by other hooks (notably base `archiso`).
- If used without its expected companion hooks, runtime mount flow may fail due to missing tools/modules.

## Study Notes
- This script is intentionally small; most loop logic lives in runtime hook components, not this install-time file.
