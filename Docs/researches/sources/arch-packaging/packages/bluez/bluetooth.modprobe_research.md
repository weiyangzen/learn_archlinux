## Purpose
Modprobe configuration snippet installed by the `bluez` package to set default behavior for the `btusb` kernel module.

## Important Symbols And Config
- Comment states `reset=1` is considered safe for recent devices and mitigates multiple issues.
- Active setting:
  - `options btusb reset=1`

## Dependencies
- Requires kernel `btusb` module and modprobe configuration processing (`/usr/lib/modprobe.d/` path in packaging).
- Installed by `PKGBUILD` into `bluetooth-usb.conf`.

## Integration Role
- Runtime kernel-driver tuning tied to BlueZ daemon operation and device initialization reliability.
- Part of distribution-level behavior customization beyond upstream defaults.

## Risks
- Behavior can vary across older/quirky adapters; a global default may regress edge hardware.
- Kernel changes to `btusb` option semantics could make this ineffective or problematic.

## Study Notes
- If Bluetooth adapter bring-up fails intermittently, verify this setting is loaded and test with/without `reset=1`.
