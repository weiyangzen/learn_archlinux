# Research: sources/arch-packaging/mkinitcpio/hooks/resume

## Purpose
Restores hibernated system state by writing resume device identifiers during initramfs boot.

## Important Symbols and Config
- `run_hook()`: main resume workflow.
- Boot args:
  - `noresume` disables all actions.
  - `resume=<device>` selects hibernation device.
  - `rootdelay` influences device resolution timing.
- Systemd path support:
  - If executable exists at `/usr/lib/systemd/systemd-hibernate-resume`, the hook delegates and returns.
- Kernel interface:
  - Requires `/sys/power/resume`.
  - Writes `major:minor` derived from `stat -Lc '0x%t 0x%T'` on resolved device.

## Dependencies
- Helpers/tools: `getarg`, `resolve_device`, `err`, `stat`, shell redirection/process substitution.
- Kernel hibernation support and resume sysfs interface.

## Integration Role
- Early-boot state restoration hook, before normal root startup continuation.
- Interacts with device discovery timing through `resolve_device` and `rootdelay`.

## Risks
- Missing/incorrect `resume=` causes explicit failure return.
- If device resolution races with slow hardware and `rootdelay` is too low, resume can fail.
- Delegation to systemd helper changes behavior surface relative to direct sysfs write path.

## Study Notes
- Clean short-circuit structure: `noresume` -> systemd helper -> manual path.
- Clear diagnostics improve field debugging of resume misconfiguration.
