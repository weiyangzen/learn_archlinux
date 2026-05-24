# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/acp3xalc5682m98/acp3xalc5682m98.conf

Source group: `group-023128-6cf72e11a686`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/acp3xalc5682m98/acp3xalc5682m98.conf`

**Purpose**
- Machine-detection gate for ALSA UCM2 profile loading on specific ChromeOS Zork-family devices.
- Only enables the `HiFi` use case when DMI identifiers match known models/SKUs.

**Important symbols / configuration**
- `Syntax 4`: requires UCM syntax v4 parser behavior.
- `Define { Found="" 1mic="" }`: initializes feature flags.
- `If.zork`: top-level guard requiring `product_family == "Google_Zork"`.
- Model matching:
  - `If.1mic`: product names mapped to single-mic variants; sets `Found=y` and `1mic=y`.
  - `If.2mic`: product names mapped to other supported variants; sets `Found=y`.
- `If.shuboz`: special-case routing by `product_name == "Shuboz"` and SKU regex buckets:
  - One SKU list sets `Found=y` + `1mic=y`.
  - Another SKU list sets `Found=y`.
- `If.found`: checks `Found` is non-empty; if true, includes `HiFi.conf` as `"HiFi"` use case.

**Dependencies**
- Runtime DMI sysfs keys:
  - `/sys/devices/virtual/dmi/id/product_family`
  - `/sys/devices/virtual/dmi/id/product_name`
  - `/sys/devices/virtual/dmi/id/product_sku`
- Local UCM include: `HiFi.conf`.
- ALSA UCM condition types: `String`, `RegexMatch`, `Empty`.

**Integration role**
- Acts as a selector/dispatcher in `ucm2/conf.d/...` for the ACP3x + ALC5682 platform.
- Delegates actual audio routing/control details to `HiFi.conf` once hardware identity is approved.

**Risks**
- Hardcoded model/SKU allowlists can become stale as new board variants appear.
- Exact DMI string/regex matching is brittle to naming/casing/format differences.
- If no condition matches, no `HiFi` section is loaded, causing silent non-activation on near-compatible devices.

**Study notes**
- Verify target hardware DMI values first; this file is purely identity gating.
- Track how `1mic` is consumed in downstream includes (likely in `HiFi.conf`) to understand mic-topology differences.
- For debugging, evaluate conditions in order: `Google_Zork` family -> model/SKU branch -> `Found` gate.

