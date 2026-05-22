# Research: sources/arch-packaging/packages/systemd/35-systemd-udev-reload.hook

## Purpose
ALPM hook to reload udev rules and optionally retrigger devices after rule updates.

## Important symbols/config
- Trigger on `usr/lib/udev/rules.d/*` for install/upgrade/remove.
- Action: `systemd-hook udev-reload`.

## Dependencies
- Helper checks `/run/udev/control`, runs `udevadm control --reload`, optional `udevadm trigger -c change` and `settle`.
- Honors opt-out file `/etc/systemd/do-not-udevadm-trigger-on-update`.

## Integration role
- Keeps live device manager behavior aligned with packaged rule changes.

## Risks
- Triggering all devices can be expensive on large systems; opt-out exists for this reason.

## Study notes
- Guard rails in helper avoid failing transactions in non-live/chroot contexts.
