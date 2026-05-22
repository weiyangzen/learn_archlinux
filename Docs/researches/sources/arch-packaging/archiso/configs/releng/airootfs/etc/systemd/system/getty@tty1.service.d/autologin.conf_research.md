# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/getty@tty1.service.d/autologin.conf

## Purpose
This file is a systemd drop-in override for `getty@tty1.service` in Archiso `releng`. It replaces the default getty start command so the live environment auto-logs in as `root` on virtual console `tty1`.

## Important Symbols / Config
- `[Service]`: Drop-in applies service-level overrides.
- `ExecStart=`: Clears all inherited `ExecStart` entries from the base unit before redefining.
- `ExecStart=-/usr/bin/agetty --noreset --noclear --autologin root - ${TERM}`:
  - `-` prefix: systemd treats non-zero exit as non-fatal for restart handling.
  - `--autologin root`: enables passwordless root login on tty1.
  - `--noreset --noclear`: preserves terminal state/display behavior suitable for live boot UX.
  - `- ${TERM}`: binds to current terminal line and propagates terminal type.

## Dependencies
- `systemd` drop-in processing for templated unit `getty@tty1.service`.
- `/usr/bin/agetty` from util-linux.
- Runtime environment variable `TERM` provided by systemd/session context.
- Archiso `releng` profile build/install path conventions.

## Integration Role
Placed at `.../getty@tty1.service.d/autologin.conf`, this drop-in is merged at boot with the upstream `getty@tty1.service` unit inside the live ISO rootfs (`airootfs`). It is one piece of live-media ergonomics, ensuring immediate shell access without credential prompts.

## Risks
- Security: automatic root shell on local console is high risk outside controlled live/install media contexts.
- Drift risk: if upstream `agetty` flags or unit semantics change, behavior may silently differ.
- Assumption risk: relies on tty1 being the intended primary interactive console.

## Study Notes
- The blank `ExecStart=` line is required in systemd drop-ins to replace, not append to, inherited command entries.
- This pattern is common in installer/live images but should not be reused in persistent multi-user systems without compensating controls.
