# File Research: sources/base-system/bluez/doc/org.bluez.ThermometerWatcher.rst

## Purpose
Specifies callback interface `org.bluez.ThermometerWatcher1` used to receive scanned thermometer measurements.

## Important Symbols / Config
- Callback: `MeasurementReceived(dict measurement)`.
- Measurement encoding uses IEEE-11073 mantissa/exponent representation plus special sentinel values.
- Additional fields: `Unit`, optional `Time`, optional `Type`, `Measurement` (`final` or `intermediate`).

## Dependencies
- Registered through `ThermometerManager1`.
- Requires client-side decoding logic for medical float format.

## Integration Role
Event ingestion endpoint for health/telemetry consumers.

## Risks
- Incorrect exponent/mantissa handling leads to invalid readings.
- Optional location/type fields are device-dependent and may be absent.

## Study Notes
- Build robust parser for sentinel values (`NaN`, infinities, NRes), not just normal numeric path.
