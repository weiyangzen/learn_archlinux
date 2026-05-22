# Research: sources/arch-packaging/mkinitcpio/hooks/sleep

## Purpose
Introduces deterministic wait time (or wait-until-device) in initramfs to accommodate slow hardware/device discovery.

## Important Symbols and Config
- `run_hook()`: sleep orchestration.
- Environment/config variables:
  - `sleeptime`: desired delay seconds; defaults to `5` if unset/non-positive.
  - `sleepdevice`: optional device spec to poll instead of fixed sleep.
- Behavior:
  - If `sleepdevice` set: `poll_device "${sleepdevice}" "${sleeptime}"`.
  - Otherwise: log and `sleep "${sleeptime}"`.

## Dependencies
- Helpers: `poll_device`, `msg` from mkinitcpio runtime.
- Shell numeric comparison support.

## Integration Role
- Generic timing guard hook used when ordering/race issues appear during early boot.
- Can improve reliability for subsequent hooks that need block devices to exist.

## Risks
- Over-long sleeps delay boot.
- Too-short `sleeptime` with `sleepdevice` may still miss late hardware.
- Blind delays can mask underlying driver or uevent ordering defects.

## Study Notes
- Flexible design: polling path is more targeted than unconditional sleep and should be preferred when possible.
