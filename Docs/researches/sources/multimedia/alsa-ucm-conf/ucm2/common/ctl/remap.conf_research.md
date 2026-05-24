# Research: sources/multimedia/alsa-ucm-conf/ucm2/common/ctl/remap.conf

Source group: `group-023115-9e1f32142ff8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-ucm-conf/ucm2/common/ctl/led.conf`

**Purpose**
- Defines reusable UCM macros for sound control LED behavior and control creation.
- Encodes project policy: LED state should follow only built-in speaker/microphone resources (not arbitrary stream routing or external devices).

**Important symbols / configuration**
- `DefineMacro.SetLED`
  - Args: `LED` (`speaker`/`mic`), `Action` (`attach`/`detach`), `CtlId`, optional `Mode` (`on`/`off`/`follow-mute`/`follow-route`).
  - `If.a`: one-time module load guard via `SndCtlLedModprobe`; runs `modprobe snd_ctl_led`.
  - `If.b`: if `__Mode` is set, writes to `/class/sound/ctl-led/${__LED}/mode`.
  - `If.c`: always writes attach/detach mapping to `/class/sound/ctl-led/${__LED}/card${CardNumber}/${__Action}:${__CtlId}`.
- `DefineMacro.CtlNew.FixedBootSequence`
  - Helper wrapper for `cset-new "${__Arg}"` to create control elements.

**Dependencies**
- ALSA UCM macro engine (`DefineMacro`, `If`, `FixedBootSequence`, `sysw`, `cset-new`).
- Linux kernel module `snd_ctl_led`.
- Sysfs interface under `/class/sound/ctl-led/...`.
- `CardNumber` and macro vars supplied by higher-level UCM card/profile configs.

**Integration role**
- Shared control-layer primitive used by card-specific UCM profiles to bind mixer controls to mic/speaker LEDs consistently.
- Bridges UCM policy to kernel LED control through sysfs writes, avoiding direct sound-server LED authority.

**Risks / caveats**
- Hard-coded paths (`/sbin/modprobe`, sysfs layout) may vary across distros/initramfs/containerized setups.
- Leading `-` in commands suggests “ignore failures”; silent failure can hide missing module/path issues.
- `CtlId` formatting must match expected ALSA control identifier syntax; malformed IDs likely fail at runtime.
- Behavior depends on boot sequencing and variable initialization order.

**Study notes**
- The long header comment is a design rationale, not just docs: it constrains intended use (built-in devices only).
- Check where `SetLED` is invoked in card-specific `HiFi.conf`/`*.conf` to see actual attach points and mute-route semantics.
- Validate whether current kernel/userspace still expose identical ctl-led sysfs nodes on target systems.

---

## `sources/multimedia/alsa-ucm-conf/ucm2/common/ctl/remap.conf`

**Purpose**
- Provides macros to remap logical ALSA control names/channels to hardware control indices through `ctl.default.map`.
- Supports compatibility/normalization when hardware channel ordering or naming differs from expected app-facing controls.

**Important symbols / configuration**
- `DefineMacro.CtlRemapMonoVolSw`
  - Args: `Dst`, `Src`, `Index`.
  - Maps:
    - `"${Dst} Volume"` -> `"${Src} Volume"` with `vindex.0 = Index`
    - `"${Dst} Switch"` -> `"${Src} Switch"` with `vindex.0 = Index`
- `DefineMacro.CtlRemapStereoVolSw`
  - Args: `Dst`, `Src`, `Index0`, `Index1`.
  - Same mapping pattern, but `vindex.0/1` for stereo channel remap.
- Uses `LibraryConfig.pcm.SubstiConfig` and `evali` to enforce integer index evaluation.

**Dependencies**
- ALSA config substitution/remap machinery (`LibraryConfig`, `ctl.default.map`).
- Existence of source controls (`${Src} Volume/Switch`) in underlying driver/control namespace.
- Correct macro invocation from card/profile configs that need remapped user-visible control names.

**Integration role**
- Common abstraction layer for card definitions: keeps per-device files cleaner by centralizing standard mono/stereo volume+switch remap patterns.
- Helps expose stable logical controls to higher layers (mixer UIs, policy, UCM verbs) despite hardware quirks.

**Risks / caveats**
- Wrong index mapping can swap channels, break mute semantics, or create confusing UI behavior.
- If source controls don’t exist exactly by name, remap entries become ineffective.
- Potential collisions if multiple remaps target same destination control names without coordination.
- Limited scope: only `Volume` and `Switch` patterns are handled here.

**Study notes**
- Trace actual macro call sites to confirm which codecs/cards rely on remapping and why.
- Compare with card mixer topology (`amixer controls/contents`) to verify channel/index assumptions.
- Useful audit point when debugging “left/right reversed” or “mute affects wrong path” issues.

