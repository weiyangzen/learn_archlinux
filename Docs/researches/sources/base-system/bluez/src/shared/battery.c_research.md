# Research: `sources/base-system/bluez/src/shared/battery.c`

## Purpose
Implements a small battery smoothing/filter helper that stores recent charge samples and returns either raw percentage or averaged value when oscillation is detected.

## Important Symbols and Config
- `struct bt_battery`:
  - `last_charges` queue of recent samples.
  - `avg_charge` cached average.
  - `is_fluctuating` flag controlling output mode.
- Tunables from header:
  - `LAST_CHARGES_SIZE` (window size = 8).
  - `MAX_CHARGE_STEP` (step threshold = 5).
- APIs:
  - `bt_battery_new()`.
  - `bt_battery_free()`.
  - `bt_battery_charge()`.

## Dependencies
- BlueZ shared `queue` and `util` pointer-int conversion helpers.
- Standard `stdlib.h`/`stdint.h`.

## Integration Role
- Utility component intended to sanitize noisy battery readings before exposing them to upper layers.
- Keeps CPU/memory overhead low via fixed window and simple spike/direction logic.

## Risks and Edge Cases
- `bt_battery_free()` destroys queue but does not free the `bt_battery` object itself (caller-visible leak risk).
- `bt_battery_new()` does not guard failed queue allocation.
- Uses integer arithmetic and signed deltas from `uint8_t`; behavior is simple but can be sensitive near wrap boundaries.
- Fluctuation semantics are non-intuitive: large step (`abs(step) >= MAX_CHARGE_STEP`) disables averaging and returns raw values.

## Study Notes
- Filtering only activates after queue reaches 8 samples.
- Oscillation detection is direction-change based (`spikes > 1`), then output returns `avg_charge`.
- Good candidate for unit tests with synthetic noisy traces.
