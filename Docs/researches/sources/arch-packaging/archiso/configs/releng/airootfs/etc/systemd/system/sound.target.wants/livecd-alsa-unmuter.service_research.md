# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/sound.target.wants/livecd-alsa-unmuter.service

## Purpose
This file is a `systemd` unit that ensures ALSA mixer controls are unmuted in the Arch live environment when accessibility mode is enabled. It exists to improve out-of-box audio availability for users booting with accessibility-focused kernel parameters.

## Important Symbols / Configuration
- `[Unit]`
- `Description=Unmute All Sound Card Controls For Use With The Live Arch Environment`: declares the unit intent.
- `Wants=systemd-udev-settle.service`: softly pulls in udev-settle so device enumeration can complete.
- `After=systemd-udev-settle.service sound.target`: ordering constraint to run after device settling and sound target timing.
- `ConditionKernelCommandLine=accessibility=on`: critical gate; service only runs when boot cmdline contains `accessibility=on`.
- `[Service]`
- `Type=oneshot`: run once and exit.
- `ExecStart=/usr/local/bin/livecd-sound -u`: invokes helper script/binary to unmute controls.
- `[Install]`
- `WantedBy=sound.target`: participates in startup via `sound.target`.

## Dependencies
- `systemd` unit framework and target ordering.
- `systemd-udev-settle.service` availability for hardware readiness timing.
- `/usr/local/bin/livecd-sound` executable must exist and support `-u` unmute behavior.
- Kernel boot command line management that can set `accessibility=on`.

## Integration Role
- Located in `sound.target.wants/`, so it is wired into sound initialization flow in the releng airootfs profile.
- Acts as a conditional accessibility hook rather than a global audio init step.
- Bridges boot-time config (`accessibility=on`) with concrete mixer state initialization.

## Risks / Operational Notes
- If `systemd-udev-settle.service` is slow or unavailable, startup ordering may degrade or the intended readiness guarantee may not hold.
- If `/usr/local/bin/livecd-sound` is missing or fails, users may still boot muted in accessibility mode.
- Scope is intentionally narrow: without `accessibility=on`, no unmute attempt occurs, which may surprise users expecting default unmute in all boots.

## Study Notes
- This unit is policy-driven by boot parameter, not by hardware detection outcome alone.
- The use of `oneshot` and `sound.target` alignment indicates a boot initialization concern, not a long-running daemon function.
- For deeper tracing, inspect the implementation of `/usr/local/bin/livecd-sound` and any releng bootloader config that injects `accessibility=on`.
