# Research: sources/multimedia/pipewire/spa/plugins/alsa/acp/alsa-mixer.c

Source group: `group-025569-0f25938f72c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/spa/plugins/alsa/acp/acp.c`
- **Purpose**: Runtime implementation of ACP (ALSA Card Profile) for PipeWire SPA ALSA: card creation, profile/device/port graph assembly, profile switching, jack/ELD event handling, and volume/mute control bridging to ALSA mixer/UCM.
- **Important symbols/configuration**:
  - Global defaults: `DEFAULT_RATE=48000`, `DEFAULT_CHANNELS=255`, `VOLUME_ACCURACY`.
  - Channel translation: `channel_table`, `channel_names`, `channelmap_to_acp()`, `acp_channel_str()`.
  - Lifecycle/API: `acp_card_new()`, `acp_card_destroy()`, `acp_card_set_profile()`, `acp_device_set_port()`, `acp_device_set_volume()/set_mute()`.
  - Event path: `init_jacks()`, `report_jack_state()`, `init_eld_ctls()`, `hdmi_eld_changed()`.
  - Property-driven behavior via ACP/ALSA keys (e.g. `api.alsa.use-ucm`, `api.acp.auto-profile`, `api.acp.hidden-ports`, `api.acp.use-eld-channels`).
- **Dependencies**:
  - ALSA (`snd_ctl_*`, `snd_mixer_*`, UCM `snd_use_case_*`).
  - ACP/PA compatibility types (`pa_alsa_profile_set`, `pa_device_port`, `pa_proplist`, `pa_hashmap`, `pa_dynarray`).
  - SPA utils/json/string and IEC958 type helpers.
  - `alsa-mixer.c` and `alsa-ucm.c` for probing, paths, mixer/UCM controls.
- **Integration role**:
  - Converts probed ALSA/UCM model into exported `acp_card` objects used by higher PipeWire node/session logic.
  - Maintains reactive state (port/profile availability, ELD codec/channel hints) and emits callbacks via `acp_card_events`.
- **Risks**:
  - Complex dual-path logic (UCM vs legacy paths) increases divergence/edge-case risk.
  - Mutable `device_strings` rewriting for UCM prefix stripping is side-effect-prone.
  - Event ordering sensitivity (jack/profile availability updates) can cause transient wrong auto-switch behavior.
  - Many runtime property knobs; bad config values can silently degrade behavior (fallbacks to software volume/mute, hidden ports/profiles, etc.).
- **Study notes**:
  - Read in this order: `acp_card_new()` → `add_profiles()` → `acp_card_set_profile()` → `device_enable()` → mixer/jack/ELD callbacks.
  - Track where `impl->use_ucm`, `impl->auto_port`, and `impl->ignore_dB` branch behavior; these are core control pivots.

### `sources/multimedia/pipewire/spa/plugins/alsa/acp/acp.h`
- **Purpose**: Public ACP interface and data model contracts (card/profile/device/port structs, enums, flags, event callbacks, and control APIs).
- **Important symbols/configuration**:
  - Core enums: `acp_channel`, `acp_direction`, `acp_available`.
  - Identity/status flags: `ACP_PROFILE_*`, `ACP_PORT_*`, `ACP_DEVICE_*`.
  - Metadata keys: `ACP_KEY_IEC958_CODECS_DETECTED`, `ACP_KEY_AUDIO_CHANNELS_DETECTED`, `ACP_KEY_AUDIO_POSITION_DETECTED`, availability-group key.
  - API surface: card/profile/port selection, volume/mute getters/setters, poll-descriptor/event loop hooks, logging hooks.
- **Dependencies**:
  - C runtime types, `pollfd`, and ACP dictionary abstraction (`acp_dict`).
  - Implementation expects PulseAudio-style utility/container internals behind opaque usage.
- **Integration role**:
  - Boundary between ACP implementation and consumers (PipeWire ALSA monitor/session components).
  - Defines stable semantic contract for profile/port switching and property/event propagation.
- **Risks**:
  - Struct fields are directly consumable; ABI/layout changes are high-impact.
  - Flag semantics overlap (`ACTIVE`, `SAVE`, `HIDDEN`) require careful lifecycle handling by callers.
- **Study notes**:
  - Treat this as the canonical meaning of state bits and callback sequencing expectations before reading `.c` internals.

### `sources/multimedia/pipewire/spa/plugins/alsa/acp/alsa-mixer.c`
- **Purpose**: ALSA mixer/profile-set engine: parse profile/path config, probe hardware controls, model elements/jacks/options/settings, and perform mixer read/write operations (volume/mute/select/enumeration).
- **Important symbols/configuration**:
  - Config parsing/validation pipeline: `pa_alsa_profile_set_new()` + parse handlers (`mapping_parse_*`, `profile_parse_*`, `element_parse_*`, `jack_parse_*`, `decibel_fix_parse_db_values()`).
  - Probe and capability shaping: `pa_alsa_profile_set_probe()`, `pa_alsa_path_probe()`, `mapping_open_pcm()`, `path_set_condense()`, `profile_set_set_availability_groups()`.
  - Runtime mixer ops: `pa_alsa_path_get/set_volume()`, `pa_alsa_path_get/set_mute()`, `pa_alsa_path_select()`.
  - dB handling safeguards: `element_probe_volume()`, `element_ask_unmuted_dB_vol()`, decibel-fix interpolation and clamping.
- **Dependencies**:
  - ALSA mixer/PCM APIs, PulseAudio utility layer (`pa_config_parse`, hashmaps/idxsets/lists, proplists, channel maps/volume math).
  - `conf-parser.h`, `alsa-util.h`, `alsa-mixer.h`.
- **Integration role**:
  - Supplies ACP core (`acp.c`) with validated mappings/profiles/paths and safe mixer manipulation primitives.
  - Bridges static profile-set config files and dynamic per-device hardware probing.
- **Risks**:
  - Very high configuration complexity; malformed profile-set/path files can disable mappings/profiles.
  - Driver quirks are heavily worked around; regressions can appear when changing dB logic or subset-condensing heuristics.
  - Subset-condensing and required/required-any semantics can unintentionally drop usable paths if misconfigured.
- **Study notes**:
  - Follow data flow: config parse → verify (`mapping_verify/profile_verify`) → probe (`*_probe`) → prune/condense → runtime control.
  - Focus on dB fix and channel-mask override logic; these are common sources of non-obvious behavior.

