# File Research: sources/base-system/bluez/doc/org.bluez.Thermometer.rst

## Purpose
Legacy Health Thermometer interface documentation for `org.bluez.Thermometer1` device-side properties.

## Important Symbols / Config
- Properties: `Intermediate`, optional `Interval`, optional `Maximum`, optional `Minimum`.
- Interval semantics: seconds; `0` disables periodic measurement.

## Dependencies
- Part of older BlueZ health profile APIs (2011-era docs).
- Related watcher/manager APIs in companion files.

## Integration Role
Represents per-device measurement interval capabilities and support flags for thermometer monitoring stacks.

## Risks
- Old API surface may be deprecated or unavailable in modern deployments.
- Optional properties require capability probing before writes.

## Study Notes
- Use this with `ThermometerManager`/`ThermometerWatcher` references for complete flow.
