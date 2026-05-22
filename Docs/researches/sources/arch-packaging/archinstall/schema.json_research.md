# Research: sources/arch-packaging/archinstall/schema.json

## Purpose
Describes expected structure for `archinstall` declarative configuration inputs (installer options, profiles, packages, services, locale, and boot/disk/network choices).

## Important symbols/config
- Schema ID/version marker: JSON Schema Draft 2020-12.
- Top-level required keys: `bootloader`, `kernels`, `mirror-region`.
- Defines enums for major install selections (bootloader types, kernel set, profile categories/details, graphics driver, greeter).
- Captures compound sections: `audio_config`, `network_config`, `profile`, package/service arrays, timezone/language settings.

## Dependencies
- Intended to be consumed by config validation tooling and documentation examples.
- Semantically linked to CLI options described in README/guided install docs.

## Integration role
Acts as machine-readable contract for user-provided JSON install configs and external automation around archinstall.

## Risks
- Contains several non-standard/invalid JSON Schema constructs (e.g., object keywords/typing inconsistencies, unusual `!`-prefixed required keys, malformed nested `required` usage), limiting validator interoperability.
- Potential drift from real runtime config parser behavior can mislead automation users.

## Study notes
Treat this schema as a guidance artifact first; strict validator compatibility should be verified before relying on it in external pipelines.
