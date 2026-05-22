# Research: sources/base-system/bluez/src/btd.h

## Purpose
Global daemon configuration/types header containing runtime option structs, feature enums, and top-level daemon/plugin entry points.

## Important symbols/config
- Mode/cache enums: `bt_mode_t`, `bt_gatt_cache_t`, secure-connection and MPS modes, GATT export mode.
- Default tuning structs: `btd_br_defaults`, `btd_le_defaults`, `btd_defaults`, including scan/conn intervals and adv monitor scan durations.
- Feature option sub-structs: AVDTP/AVRCP, adv monitor sampling, CSIS config (`sirk`, encryption, rank/size).
- Main global config struct: `struct btd_opts` (name/class/pairing/discovery/privacy/kernel list/experimental flags/GATT options/etc.).
- Globals/APIs: `extern struct btd_opts btd_opts`, plugin/rfkill init/cleanup, main config retrieval, kernel experimental check, daemon exit.

## Dependencies
- Requires `queue` type and GLib `GKeyFile` via declarations.

## Integration role
- Central compile-time/runtime configuration contract shared across nearly all BlueZ source modules.

## Risks
- Wide shared mutable global (`btd_opts`) can create hidden coupling and order-dependent behavior.
- Evolving this header impacts many modules; ABI/API stability within tree is critical.

## Study notes
- Cross-reference with `main.conf` parser to see how each field is populated and defaulted.
