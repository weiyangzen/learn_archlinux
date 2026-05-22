# Research: sources/base-system/bluez/unit/test-battery.c

## Purpose
Unit tests for `bt_battery_charge()` smoothing/filtering behavior over charge-report sequences, including monotonic trends, fluctuation handling, anomalies, and coarse device reporting steps.

## Important Symbols / Config
- `DATA_SIZE` = 10 sample points per scenario.
- Helpers:
  - `calculate_average()`: average of last `LAST_CHARGES_SIZE` readings.
  - `process_data()`: feeds charge sequence into battery state machine.
- Test cases:
  - `test_discharging`, `test_charging`, `test_discharge_started`, `test_charge_started`.
  - `test_fluctuations`, `test_fluctuations_with_anomaly`, `test_fluctuations_with_old_anomaly`.
  - `test_bad_battery`, `test_device_report_5_percent`, `test_device_report_10_percent`.
- `main` registers each scenario via `tester_add`.

## Dependencies
- `src/shared/battery.h` for battery algorithm and constants.
- BlueZ tester framework + GLib assertions.

## Integration Role
- Protects battery estimation logic from regressions in charge trend interpretation.
- Encodes realistic report patterns from devices that do not report smooth 1% changes.

## Risks / Observations
- Test expectations are mostly direct equality with incoming sample, except selected average-based scenarios; algorithmic nuance beyond those cases may be untested.
- Manual memory handling appears inconsistent: `bt_battery_free(battery); free(battery);` suggests potential double-free pattern depending on ownership semantics.

## Study Notes
- Verify `bt_battery_free` contract in implementation before modifying tests.
- `LAST_CHARGES_SIZE` (from battery header) drives averaging expectations; keep aligned if algorithm changes.
