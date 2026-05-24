# Research: sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/USB-Audio.conf

Source group: `group-023025-1ccc71c385f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/alsa-ucm-conf/ucm2/USB-Audio/USB-Audio.conf`

### Purpose
Top-level ALSA UCM2 dispatcher for USB audio cards. It detects USB VID:PID from `CardComponents`, selects a device profile (`ProfileName`), optionally enables mixer control remapping, allows per-device override includes, and finally includes the chosen profile config or throws an explicit unsupported-device error.

### Important symbols and configuration
- `Syntax 8`: UCM syntax version requirement.
- `Define.ProfileName`, `Define.MixerRemap`: mutable selectors initialized empty.
- `Define.SplitPCMPeriodTime 10000`: default 10ms period; override via env var.
- `DefineRegex.USBID`: parses `CardComponents` with `USB([0-9a-f]{4}):([0-9a-f]{4})` for later optional include path.
- `If.env1`: if `UCM_USB_PERIOD_TIME` is set, overrides `SplitPCMPeriodTime`.
- `DefineMacro.StringMatch.If.m` / `DefineMacro.RegexMatch.If.m`: reusable matching macros that set `ProfileName` (+ optional `Remap`).
- Device mapping block:
  - Many `Macro.*` entries map VID:PID (string or regex) to profile paths like `Realtek/ALC4080`, `Focusrite/Scarlett-2i`, etc.
  - Some mappings include `Remap='yes'` to trigger ctl remap include.
  - Special conditional branches for devices requiring extra name disambiguation (`If.motu-m246`, `If.motu-D828`) using `CardLongName`.
- `If.opt.Append.Include.opt`: optional per-device extension file `/USB-Audio/conf.d/${USBID1}-${USBID2}.conf`.
- `If.mixremap`: when `MixerRemap` non-empty, includes `/lib/card-init.conf` and `/lib/ctl-remap.conf`.
- `If.inc`: hard gate:
  - empty `ProfileName` => error `UCM is not supported for this USB device (...)`
  - else include `/USB-Audio/${ProfileName}.conf`.

### Dependencies
- ALSA UCM runtime (parser/execution of `Syntax 8`, macros, conditionals, include semantics).
- Variables supplied by ALSA stack: `CardComponents`, `CardLongName`, environment (`UCM_USB_PERIOD_TIME`).
- Profile files under `/USB-Audio/...` and shared libs under `/lib/card-init.conf`, `/lib/ctl-remap.conf`.
- Optional vendor/device drop-ins under `/USB-Audio/conf.d/`.

### Integration role
Acts as the USB-audio routing/index layer in `ucm2`: central place where hardware IDs are associated with profile implementations. It decouples device detection from per-device profile details and supports additive local overrides without modifying the core mapping table.

### Risks / maintenance concerns
- Regex complexity and growth (especially large Realtek blocks) increases mismatch/maintenance risk.
- Unmatched devices fail hard with explicit error; good for visibility, but no generic fallback profile.
- Reliance on `CardLongName` substring checks for some MOTU cases may break with firmware/localization/name-format changes.
- Optional include path depends on correct `USBID` extraction; malformed `CardComponents` skips custom overrides silently.
- `MixerRemap` enablement is binary by presence; incorrect remap flag in mapping can alter control behavior globally for that device profile.

### Study notes
- Trace flow in this order: defaults → env override → macro/device matching → optional conf.d include → optional remap includes → final profile include/error.
- For adding a device, prefer smallest precise match (string when possible, regex when family-wide), then validate whether remap is required.
- If debugging unsupported hardware, inspect:
  1. actual `CardComponents` string format,
  2. regex coverage,
  3. resulting `ProfileName`,
  4. existence of included profile file.

