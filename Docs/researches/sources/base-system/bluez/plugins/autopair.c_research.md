# Research: `sources/base-system/bluez/plugins/autopair.c`

## Purpose
Provides automatic PIN-code heuristics for legacy Bluetooth pairing, with special handling for Nintendo Wii family devices and class-based fallback behavior for common peripherals.

## Important symbols/config
- Wii identification tables:
  - `wii_ids[][2]` (VID/PID tuples)
  - `wii_names[]` (name-based matches)
- `wii_pincb()`: returns host adapter address bytes as 6-byte PIN for Wii-compatible devices.
- `autopair_pincb()`: main callback implementing class-specific PIN strategies.
- Retry/pairing behavior:
  - Audio/Video classes: tries `0000`, `1234`, `1111` in attempt order.
  - Joystick/gamepad/remote, pointing, printer: tries `0000` once.
  - Keyboards/combo: random 6-digit PIN (`DisplayPinCode`) with fallback to `0000` when fast reject occurs.

## Dependencies
- BlueZ adapter/device interfaces and pin callback registration.
- Bluetooth class constants and SDP headers.
- Entropy/randomness from `util_getrandom` plus legacy `srand` seeding from `/dev/urandom`.
- GLib string helpers (`g_str_equal`, `G_N_ELEMENTS`).

## Integration role
- Registers an adapter driver `autopair_driver`.
- `autopair_probe()` installs `autopair_pincb` via `btd_adapter_register_pin_cb`.
- `autopair_remove()` unregisters callback.
- Alters user interaction by supplying PINs automatically before standard agent UX is required.

## Risks
- Uses weak/default PINs (`0000`, `1234`, `1111`) for convenience; this intentionally lowers security for compatibility.
- Device-class and name heuristics can misclassify devices, causing failed pair attempts or unintended PIN choices.
- `autopair_init()` seeds `srand`, but pairing PIN generation uses `util_getrandom`; seed step appears vestigial and may confuse maintainers.

## Study notes
- Attempt counters are central: most branches cap retries aggressively to avoid endless loops.
- iCade devices are explicitly excluded from keyboard random-PIN path.
- Wii support assumes pairing through sync-button workflow and not 1+2 temporary discovery mode.
