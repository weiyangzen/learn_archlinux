# Research: sources/arch-packaging/mkinitcpio/tmpfiles/20-mkinitcpio.conf

## Purpose
This tmpfiles.d fragment ensures runtime shutdown support for `mkinitcpio` by creating `/run/initramfs` and pre-seeding a shutdown hook configuration file under that directory.

## Important Symbols / Config
- `d /run/initramfs 0755 root root`
  - Declares a runtime directory with root ownership and standard executable permissions.
- `f+ /run/initramfs/mkinitcpio-shutdown.conf 0644 root root - HOOKS=(sd-shutdown)\n`
  - Creates or overwrites (`f+`) a config file that forces shutdown initramfs hook selection to `sd-shutdown`.

## Dependencies
- `systemd-tmpfiles` semantics and parser (the line format is tmpfiles syntax).
- Runtime tmpfs `/run` availability during booted system operation.
- `mkinitcpio` shutdown flow consuming `/run/initramfs/mkinitcpio-shutdown.conf`.

## Integration Role
- Acts as the runtime bridge between package install-time assets and shutdown-time behavior.
- Complements the Meson install rule in `tmpfiles/meson.build`, which deploys this file into the system tmpfiles configuration directory.

## Risks
- Hardcoded `HOOKS=(sd-shutdown)` assumes systemd-based shutdown path; non-systemd expectations could diverge.
- `f+` overwrite behavior may replace local runtime customizations if administrators modify that file during session.
- If tmpfiles processing is skipped or fails, shutdown ramfs config may be absent, affecting shutdown hook behavior.

## Study Notes
- The file is intentionally minimal and operationally focused: one directory declaration plus one generated config payload.
- Trailing `\n` in payload is explicit, indicating the resulting file should end with newline.
