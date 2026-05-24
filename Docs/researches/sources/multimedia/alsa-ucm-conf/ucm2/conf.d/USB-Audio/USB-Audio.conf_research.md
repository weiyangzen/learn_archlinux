# Research: sources/multimedia/alsa-ucm-conf/ucm2/conf.d/USB-Audio/USB-Audio.conf

Source group: `group-023122-0f603438ffc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/conf.d/USB-Audio/USB-Audio.conf`

**Purpose**
- Central USB-audio UCM dispatcher for ALSA Use Case Manager (`Syntax 8`).
- Detects USB VID:PID from `${CardComponents}`, maps known devices to profile files, optionally applies mixer remap behavior, then includes the selected profile config.
- Provides extension hook for per-device overrides in `USB-Audio/conf.d/{VENDOR}-{DEVICE}.conf`.

**Important symbols / configuration**
- `Define.ProfileName` and `Define.MixerRemap`: main outputs of matching logic.
- `Define.SplitPCMPeriodTime 10000`: default 10ms period; overridden by env `UCM_USB_PERIOD_TIME` when set.
- `DefineRegex.USBID`: extracts `USBID1/USBID2` from `CardComponents` via `USB([0-9a-f]{4}):([0-9a-f]{4})`.
- `DefineMacro.StringMatch.If.m` / `DefineMacro.RegexMatch.If.m`: reusable match macros that set `ProfileName` (and optional `Remap`).
- Large device-specific mapping block: many `Macro.*` definitions and a few custom `If.*` blocks (notably MOTU model disambiguation using `${CardLongName}`).
- Final control flow:
  - Optional include: `/USB-Audio/conf.d/${USBID1}-${USBID2}.conf`
  - If `MixerRemap` set: include `/lib/card-init.conf` and `/lib/ctl-remap.conf`
  - If no `ProfileName`: hard error
  - Else include `/USB-Audio/${ProfileName}.conf`

**Dependencies**
- UCM runtime variables: `${CardComponents}`, `${CardLongName}`, `${env:UCM_USB_PERIOD_TIME}`.
- External include files:
  - `/USB-Audio/<profile>.conf`
  - `/USB-Audio/conf.d/<vid>-<pid>.conf` (optional)
  - `/lib/card-init.conf`
  - `/lib/ctl-remap.conf`
- Correct operation depends on profile files existing for all mapped `Profile` values.

**Integration role**
- Acts as the top-level routing layer between raw USB device identity and vendor/model-specific UCM profile implementations.
- Enables both upstream-maintained mappings (in this file) and local/customized extensions (optional `conf.d` include).

**Risks**
- Match-order sensitivity: first/earlier matching rules can affect selected profile.
- Regex maintenance burden: large compound regexes are error-prone and hard to audit.
- Strict failure path: unmatched devices emit `"UCM is not supported..."`, which can break audio policy expectations on new hardware.
- Environment override (`UCM_USB_PERIOD_TIME`) can introduce latency/xrun behavior changes if misconfigured.
- `MixerRemap` path relies on shared remap includes; bad remap assumptions may misroute controls.

**Study notes**
- Read this file as a dispatcher, not as per-device tuning logic; actual behavior is mostly in included profile files.
- Focus review on:
  - how `ProfileName` is set,
  - when `MixerRemap` is enabled,
  - the final include/error branch.
- For adding hardware support, prefer minimal new macro entries plus a dedicated profile file, and use `conf.d/<vid>-<pid>.conf` for local overrides without patching core mapping.

