# Research: sources/multimedia/wireplumber/tests/scripts/config/wireplumber.conf

Source group: `group-026395-962745f2a45a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/wireplumber/tests/scripts/config/wireplumber.conf`

### Purpose
This is a WirePlumber test configuration fixture that does two things:
1. Preloads a minimal PipeWire module set via `context.modules`.
2. Declares a `wireplumber.settings.schema` for policy/runtime settings with types, defaults, and (for numeric fields) bounds.

### Important Symbols / Configuration
- `context.modules`:
  - `libpipewire-module-protocol-native`
  - `libpipewire-module-metadata`
  - `libpipewire-module-spa-device-factory`
  - `libpipewire-module-spa-node-factory`
  - `libpipewire-module-client-node`
  - `libpipewire-module-client-device`
  - `libpipewire-module-adapter`
- `wireplumber.settings.schema` groups:
  - `bluetooth.*`: persistent storage, auto profile switching.
  - `device.*`: restore profile/routes; default sink/source route volumes (`float`, `0.0..1.0`).
  - `linking.*`: runtime stream moving and follow-default-device behavior.
  - `monitor.camera-discovery-timeout`: `int`, bounded `0..60000`, default `1000`.
  - `node.features.audio.*`: DSP conversion toggle, monitor/control ports.
  - `node.stream.*`: restore props/target; default playback/capture volumes.
  - `node.filter.forward-format`, `node.restore-default-targets`.

### Dependencies
- Depends on PipeWire core modules named in `context.modules`.
- Depends on WirePlumber’s settings/schema machinery that validates and exposes these keys.
- Likely consumed by test scripts/policy code that reads these setting names exactly.

### Integration Role
- Acts as a controlled baseline config for tests under `tests/scripts`.
- Encodes expected setting metadata (type/default/range), enabling tests for parsing, validation, and policy behavior with deterministic defaults.

### Risks / Footguns
- Key-name drift: any rename in policy scripts can silently desynchronize tests.
- Default behavior assumptions are strong (many `true` defaults); tests may pass with permissive policy while masking stricter real-world configs.
- Volume defaults/ranges are normalized floats; misinterpretation as percentages can cause logic errors.
- Missing module or module load-order differences can invalidate test assumptions.

### Study Notes
- Trace where each schema key is read in test Lua/scripts to map config-to-behavior coverage.
- Compare this fixture against production/default WirePlumber config to identify intentional test simplifications.
- Verify whether bounds (`min/max`) are actively asserted in tests or only declared.

