# Research: sources/multimedia/alsa-ucm-conf/ucm2/common/pcm/split.conf

Source group: `group-023116-4c50340f8c69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/common/pcm/hdmi.conf`

**Purpose**
- Provides reusable UCM macros to define HDMI PCM endpoints and related IEC958 control writes.
- Supports conditional creation for passthrough-capable HDMI devices and persistence of generated config.

**Important symbols/configuration**
- `DefineMacro.HdmiPCM`: builds `LibraryConfig.generic.Config.hdmi-pcm.pcm.hdmi."<Index>"`.
- `@args [ CARD AES0 AES1 AES2 AES3 ]`: runtime inputs for card and IEC958 status bytes.
- `slave.pcm { type hw; card $CARD; device $__Device }`: underlying hardware PCM route.
- `hooks.0 { type ctl_elems }`: writes:
  - `IEC958 Playback Default` (indexed, locked/preserved, 4 AES values)
  - `IEC958 Playback Switch` = `true`
- `hint.device`: set to hardware device id.
- `DefineMacro.HdmiPCMSave`: saves `hdmi-pcm` subtree via `cfg-save` into `${LibDir}/${__Name}.conf` (default `42-hdmi-pcm`).
- `DefineMacro.HdmiDevice.If.iec61937`: conditional wrapper using `__Iec61937Devices`, then calls `HdmiPCM`.

**Dependencies**
- ALSA UCM macro engine (`DefineMacro`, `Condition`, `LibraryConfig`, `FixedBootSequence`).
- ALSA control names `IEC958 Playback Default` / `Switch` must exist on target codec/driver.
- External `cfg-save` support and valid `LibDir`.

**Integration role**
- Card-specific UCM profiles can call these macros to standardize HDMI PCM/control setup and persist shared generated fragments.

**Risks**
- Regex in `HdmiDevice.If.iec61937` uses `[${var:__Dev}]` (character class), which is fragile for multi-digit device ids.
- Hardcoded control names may fail on devices with nonstandard ALSA ctl naming.
- Forced `IEC958 Playback Switch=true` may conflict with platform policy expectations.

**Study notes**
- This file is a “macro library” rather than a standalone profile.
- Persistence flow is explicit: generate under `hdmi-pcm` first, then call `HdmiPCMSave`.

---

### FILE: `sources/multimedia/alsa-ucm-conf/ucm2/common/pcm/split.conf`

**Purpose**
- Defines macros for channel-splitting/snooping PCM setups (primarily via `dshare`, optionally `dsnoop`) and associated UCM value export.

**Important symbols/configuration**
- Helper macros:
  - `SplitPCM_chnpos`: injects `slave.pcm.chmap` when `__HWChannelPosN` is present.
  - `SplitPCM_chn.If.a`: conditionally adds channel args/bindings (`CHN1..CHN7`) based on channel count regex.
  - `SplitPCMDevice_chnpos`: exports `Playback/CaptureChannelN` + `...ChannelPosN` values.
  - `SplitPCMDevice_addchn`: appends selected channel indices into composed PCM string.
- `DefineMacro.SplitPCM.If.a` (active when `@SplitPCM` is empty):
  - Defaults: `SplitPCMPeriodTime=20000`, `SplitPCMBufferTime=500000`, `Format=S16_LE`.
  - Creates `LibraryConfig.pcm.SubstiConfig.pcm."<Name>"` with `type dshare`, `ipc_key 6678293`, hw slave (`CARD`,`DEV`), bindings.
  - Applies channel positions for indices `0..31`.
  - Adds dynamic channel bindings for indices `1..7`.
  - If direction is `Capture`, overrides PCM type to `dsnoop`.
- `DefineMacro.SplitPCMDevice`:
  - Default `Device=0`.
  - If `@SplitPCM` is empty: exports direct HW-based UCM values (`<Direction>PCM=hw:<CardId>,<Device>`, `<Direction>Channels=<HWChannels>`).
  - If `@SplitPCM` is set: exports split PCM string `<Name>:<CardId>,<Device>,<channel list>` and `<Direction>Channels=<Channels>`.

**Dependencies**
- ALSA plugins: `dshare`, `dsnoop`, `hw`.
- UCM variable environment: `CardId`, direction names, channel/position variables.
- Correct caller-provided channel mapping metadata.

**Integration role**
- Enables card profiles to expose either raw HW PCM or split/mapped PCM endpoints depending on `@SplitPCM`, with consistent exported UCM metadata for playback/capture paths.

**Risks**
- Binding generation only covers `CHN0..CHN7`; practical mapping support appears capped at 8 bound channels despite broader channel regexes.
- Single fixed `ipc_key 6678293` could collide if multiple similar PCMs coexist.
- Behavior depends heavily on presence/absence of `@SplitPCM`, making profile-level variable control a critical switch.
- Regex-driven channel gating and sparse channel vars can silently produce partial mappings.

**Study notes**
- `SplitPCM` and `SplitPCMDevice` are complementary: one defines ALSA-lib PCM objects, the other publishes UCM-facing device/channel descriptors.
- Direction-sensitive behavior (`Capture` -> `dsnoop`) is the main playback/capture divergence.

