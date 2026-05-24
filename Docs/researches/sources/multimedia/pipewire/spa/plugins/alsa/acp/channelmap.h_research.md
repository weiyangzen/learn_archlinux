# Research: sources/multimedia/pipewire/spa/plugins/alsa/acp/channelmap.h

Source group: `group-025570-7e0e1f03e3ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/alsa-mixer.h`
- Purpose: Core ACP ALSA control model; defines mixer/path/profile/device data structures and function contracts used across probing, volume/mute control, and port/profile creation.
- Important symbols/configuration: `pa_alsa_path`, `pa_alsa_element`, `pa_alsa_option`, `pa_alsa_jack`, `pa_alsa_mapping`, `pa_alsa_profile`, `pa_alsa_profile_set`; control policy enums (`*_use_t`, `pa_alsa_required_t`, `pa_alsa_direction_t`); `POSITION_MASK_CHANNELS`.
- Dependencies: ALSA (`asoundlib.h`), ACP/card abstractions, device-port API, UCM interfaces, utility helpers.
- Integration role: Central schema shared by mixer probing (`pa_alsa_path_probe`), runtime volume/mute ops, UCM-driven port creation, and profile-set probing.
- Risks: Many interlinked ownership relationships (lists/hashmaps/dynarrays + raw pointers); duplicate typedef aliases (`pa_alsa_profile` repeated) increase maintenance confusion; probe-time flags vs runtime flags can desync if lifecycle ordering is wrong.
- Study notes: Track lifecycle edges first (`*_new/_free`, probe/select/set callbacks), then follow mapping->device->port linking and where `path` vs `path_set` are chosen.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/alsa-ucm.c`
- Purpose: ALSA UCM implementation layer: discovers verbs/devices/modifiers, converts them into ACP mappings/profiles/ports, probes viability, and applies runtime UCM state transitions.
- Important symbols/configuration: static tables `types[]`, `item[]`, `verb_info[]`, `dev_info[]`; profile construction (`ucm_create_verb_profiles`, subset iterators), runtime switching (`pa_alsa_ucm_set_profile`, `pa_alsa_ucm_set_port`), role-triggered modifiers (`pa_alsa_ucm_roled_stream_begin/end`), split PCM handling (`pa_alsa_ucm_split`, `ucm_split_to_channel_map`).
- Dependencies: ALSA UCM APIs (`snd_use_case_*`), ALSA mixer/PCM utilities, ACP collections (`pa_idxset`, `pa_hashmap`, dynarray), port API.
- Integration role: Bridge from declarative UCM config to concrete PipeWire ACP card profiles/ports; also mediates jack availability and intended roles metadata.
- Risks: High complexity with many stateful transitions; unsanitized UCM channel parsing called out in code (`pa_assert_se` on config-derived value); enabling/disabling order constraints (modifiers before devices) are fragile; split PCM “broken” fallback can silently degrade routing.
- Study notes: Read in flow order: query/open UCM -> get verbs/devices/modifiers -> build mappings/profiles -> probe -> runtime set_profile/set_port -> cleanup.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/alsa-ucm.h`
- Purpose: Public UCM interface and data model declarations used by ACP card/mapping code.
- Important symbols/configuration: UCM proplist key namespace (`PA_ALSA_PROP_UCM_*`), structs (`pa_alsa_ucm_device`, `modifier`, `verb`, `config`, mapping/profile context, port data, split/volume), runtime APIs (`query_profiles`, `add_profile_set`, `set_profile`, role begin/end).
- Dependencies: `compat.h`, ALSA UCM type (or dummy typedef when unavailable), `alsa-mixer.h`.
- Integration role: Contract boundary between generic ACP logic and UCM-backed implementations.
- Risks: Macro duplication exists (`PA_ALSA_PROP_UCM_PLAYBACK_MASTER_TYPE` and `...CAPTURE_MASTER_TYPE` defined twice), which can hide mistakes and complicate grep-based maintenance.
- Study notes: Keep a map of which struct fields are ownership-bearing pointers vs references into other objects; this header is the canonical source for that model.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/alsa-util.c`
- Purpose: ALSA PCM/mixer utility implementation: open/configure PCM, probe supported formats/rates, create/read proplist metadata, mixer wrapper/event plumbing, HDMI ELD parsing.
- Important symbols/configuration: `pa_alsa_set_hw_params`, `pa_alsa_set_sw_params`, `pa_alsa_open_by_device_string/template/mapping`, `pa_alsa_open_mixer_by_name`, custom mixer class event handler, `pa_alsa_get_supported_rates/formats`, `pa_alsa_get_hdmi_eld`.
- Dependencies: ALSA PCM/mixer/hctl APIs, ACP logging/util types, optional udev integration, SPA IEC958 codec enums.
- Integration role: Low-level execution engine beneath profile probing and runtime stream setup; also provides mixer/jack detection and hardware metadata used in port/profile properties.
- Risks: Multiple fallback paths (format endianness swaps, `plug:` retry, period/buffer permutations) make behavior robust but hard to reason about; global ALSA error-handler refcount is not fully thread-safe by comment; custom mixer element plumbing is sensitive to add/remove event sequencing.
- Study notes: Focus on failure recovery ladders in open/setup paths and on where “probe-only” mixers are promoted to runtime use.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/alsa-util.h`
- Purpose: Utility API surface for ALSA PCM setup/open/close, mixer access, metadata init, capability queries, and HDMI ELD parsing.
- Important symbols/configuration: ACP error code enum (`PA_ALSA_ERR_*`), hw/sw params setters, PCM open variants, mixer open/find APIs, driver-name helpers, supported-rate/format queries, `pa_hdmi_eld`.
- Dependencies: ALSA core headers, ACP compatibility layer, mixer model types.
- Integration role: Shared helper interface used by mixer/UCM/card codepaths.
- Risks: Contains declarations for some `#if 0`/legacy APIs in comments, which can mislead readers about active surface.
- Study notes: Use this as a call-map index before diving into `alsa-util.c`.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/array.h`
- Purpose: Small generic dynamic byte-array utility used by ACP helper code.
- Important symbols/configuration: `pa_array` struct (`data/size/alloc/extend`), growth helpers (`pa_array_ensure_size`, `pa_array_add`), fixed-capacity append, typed accessor macros, remove/memmove macro.
- Dependencies: libc memory/string/errno.
- Integration role: Lightweight internal container underpinning string/utility routines (for example replacements/assembly patterns).
- Risks: Macro-heavy API has type/pointer footguns (`pa_array_consume` macro shape, unchecked casts); no bounds metadata beyond byte sizing; callers must manage element semantics.
- Study notes: Treat as low-level primitive; audit callers for index checks and object lifetime, not inside this header alone.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/card.h`
- Purpose: Declares ACP card object aggregating policy flags, UCM/profile state, ports/profiles/jacks, and output arrays for exported ACP entities.
- Important symbols/configuration: `pa_card` fields (`use_ucm`, `soft_mixer`, `auto_profile`, `ignore_dB`, `disable_pro_audio`, `use_eld_channels`, rate/channel preferences), embedded `pa_alsa_ucm_config`, `pa_alsa_profile_set`.
- Dependencies: `compat.h`, ACP card base/event interfaces.
- Integration role: Top-level runtime state holder tying ALSA/UCM probing to ACP card lifecycle and callbacks.
- Risks: Many booleans alter behavior combinations; correctness depends on consistent initialization and profile/port synchronization.
- Study notes: Track which fields are configuration inputs vs mutable runtime state (especially `ucm`, `profile_set`, `ports/profiles/jacks`).

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/channelmap.h`
- Purpose: Channel map/position model and helpers (validation, parse, auto-init, masks, string conversion).
- Important symbols/configuration: `PA_CHANNELS_MAX`, `pa_channel_position_t`, `pa_channel_map`, `pa_channel_map_init_auto/extend`, parse shortcuts (`stereo`, `surround-*`), position masks.
- Dependencies: SPA defs and ACP string/assert utilities.
- Integration role: Fundamental audio topology representation used by mappings, PCM open/probing, and UCM split remapping.
- Risks: Aux fallback may hide unsupported canonical layouts; parsing accepts aliases but fails hard on unknown tokens; hardcoded presets cover common but not exhaustive layouts.
- Study notes: For routing bugs, compare requested map, ALSA-probed map, and any UCM split remap outputs.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/compat.c`
- Purpose: Compatibility/shim implementations for PulseAudio-like constructs in ACP: device-port construction, availability signaling, description synthesis, and data-path lookup.
- Important symbols/configuration: `pa_device_port_new_data_*`, `pa_device_port_new/free/set_available`, `pa_alsa_device_init_description`, `get_data_path` search order with env overrides (`ACP_PATHS_DIR`, `ACP_PROFILES_DIR`) and XDG/etc defaults.
- Dependencies: SPA string/cleanup helpers, ACP data structures (`device-port`, `alsa-mixer`), environment/filesystem access.
- Integration role: Glue layer used across ACP modules to create ports and locate profile/path config files.
- Risks: File resolution depends on environment and distro paths; subtle behavior changes possible across deployments; availability callbacks require valid `card->events`.
- Study notes: For missing profile/path issues, inspect `get_data_path` precedence and effective env vars first.

## `sources/multimedia/pipewire/spa/plugins/alsa/acp/compat.h`
- Purpose: Core compatibility foundation: common types, logging/assert macros, memory/string helpers, parsing helpers, sample spec utilities, and includes for ACP container abstractions.
- Important symbols/configuration: logging bridge (`_acp_log_level/_func` + `pa_log_*`), memory helpers (`pa_x*`), string split/replace/strip helpers, numeric parsers (`pa_atou/atoi/atod`), sample format/spec model, direction/availability enums.
- Dependencies: libc, SPA string/i18n helpers, ACP containers (`array/llist/hashmap/dynarray/idxset/proplist`), `channelmap.h`, `volume.h`.
- Integration role: Shared base header used by nearly every ACP source; defines the “PulseAudio-like” API surface within PipeWire ACP.
- Risks: Macro-heavy patterns can obscure control flow and type issues; global logging state is mutable and cross-cutting.
- Study notes: Keep this header handy as the semantic dictionary when reading ACP code; many helpers emulate PulseAudio conventions with PipeWire internals.

