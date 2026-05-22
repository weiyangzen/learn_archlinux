# Research: sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_nbd

## Purpose
mkinitcpio install hook for PXE with Network Block Device backend. Ensures kernel/client pieces needed to attach remote block storage during initramfs boot.

## Important Symbols And Config
- `build()`:
- `add_module "nbd"` to include NBD kernel support.
- `add_runscript` to include runtime logic.
- `add_binary nbd-client` for userspace connection handling.
- `help()`: documents PXE + NBD use case.

## Dependencies
- mkinitcpio API.
- Kernel `nbd` module availability.
- `nbd-client` userspace tool in host environment.

## Integration Role
One of the PXE transport backends, expected to compose with `archiso_pxe_common` for network setup and then switch to block-device style root access over NBD.

## Risks
- If `nbd` module or `nbd-client` is absent/mismatched, boot cannot attach remote root.
- Runtime reliability depends on network quality and NBD server readiness; no fallback logic in this install hook.

## Study Notes
- Very focused hook: only one module and one binary beyond runscript.
