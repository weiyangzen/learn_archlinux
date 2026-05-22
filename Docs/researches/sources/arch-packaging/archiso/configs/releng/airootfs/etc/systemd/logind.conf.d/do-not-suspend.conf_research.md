# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/logind.conf.d/do-not-suspend.conf

## Purpose
This systemd-logind drop-in disables hardware-triggered suspend/hibernate actions in the ArchISO `releng` live environment. It ensures the live system stays active even if users press power-management keys or close a laptop lid.

## Important Symbols / Config
- `[Login]`: Section for `systemd-logind` behavior.
- `HandleSuspendKey=ignore`: Ignore suspend key events.
- `HandleHibernateKey=ignore`: Ignore hibernate key events.
- `HandleLidSwitch=ignore`: Ignore laptop lid-close events.

## Dependencies
- `systemd-logind` must be present and reading drop-ins from `/etc/systemd/logind.conf.d/`.
- Effective behavior depends on no higher-priority override re-enabling these actions.

## Integration Role
- Located in `airootfs/etc/...`, so it is baked into the live ISO root filesystem.
- Contributes to stable installer/live-session behavior by preventing automatic sleep during installs, demos, or unattended operations.

## Risks
- Power-management expectations differ from normal desktop installs; users may expect lid-close suspend and not get it.
- If reused outside live-media context, it can increase battery drain on laptops.
- Behavior may be superseded by other drop-ins if naming/order precedence changes.

## Study Notes
- File is plain ASCII text, 81 bytes, with minimal and explicit key handling.
- This is a policy override rather than a service unit; troubleshooting should include `loginctl` and drop-in precedence checks.
