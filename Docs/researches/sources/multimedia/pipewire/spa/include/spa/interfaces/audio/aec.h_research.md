# Research: sources/multimedia/pipewire/spa/include/spa/interfaces/audio/aec.h

Source group: `group-025553-7fc36765f983`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/pipewire/spa/include/spa/interfaces/audio/aec.h`

### Purpose
Defines SPA’s C interface contract for an Audio AEC (Acoustic Echo Cancellation) component in PipeWire: object metadata, event callbacks, method vtable, and inline dispatch wrappers for callers.

### Important symbols / configuration
- `SPA_TYPE_INTERFACE_AUDIO_AEC`: interface type identifier (`... "Audio:AEC"`).
- `SPA_VERSION_AUDIO_AEC = 1`: base interface version.
- `struct spa_audio_aec`: runtime interface handle with:
  - `iface` (generic SPA interface dispatch anchor),
  - `name`, `info` (`spa_dict` metadata),
  - `latency` (string field, likely human/config-facing latency descriptor).
- `struct spa_audio_aec_info`:
  - `change_mask` with `SPA_AUDIO_AEC_CHANGE_MASK_PROPS`,
  - `props` dictionary for mutable property state.
- `struct spa_audio_aec_events` (versioned):
  - `info(void *data, const struct spa_audio_aec_info *info)` notification when info changes.
- `struct spa_audio_aec_methods` (versioned, current `SPA_VERSION_AUDIO_AEC_METHODS = 3`):
  - Core lifecycle/process: `add_listener`, `init`, `run`, `set_props`.
  - v1 extensions: `activate`, `deactivate`.
  - v2 extensions: `enum_props`, `get_params`, `set_params` (POD-based param model).
  - v3 extension: `init2` with separate mutable `play/rec/out` audio formats.
- `SPA_API_AUDIO_AEC` macro controls inline vs exported API behavior depending on `SPA_API_IMPL`.

### Dependencies
- SPA core headers:
  - `spa/pod/builder.h` (parameter building),
  - `spa/utils/dict.h` (key/value props),
  - `spa/utils/hook.h` (listener hooks),
  - `spa/param/audio/raw.h` (raw audio format descriptors).
- Relies on `spa_api_method_r(...)` dispatch macro (defined elsewhere in SPA interface framework).

### Integration role
- Acts as a stable ABI boundary between PipeWire/SPA hosts and AEC plugin implementations.
- Inline wrappers (`spa_audio_aec_*`) provide version-gated dynamic dispatch with `-ENOTSUP` fallback, so hosts can call newer methods safely against older implementations.
- Supports both simple init (`init`) and negotiation-oriented init (`init2`) for format adaptation across playback/capture/output paths.

### Risks / gotchas
- Version mismatch handling is caller-visible: unsupported methods return `-ENOTSUP`; callers must branch correctly.
- `run` uses channel-pointer arrays (`const float *rec[]`, etc.); incorrect channel count/layout agreement can silently break processing.
- `latency` is a raw `const char *`; ownership/lifetime conventions are not documented here.
- Both legacy (`set_props`) and POD param APIs coexist; inconsistent use may desync effective configuration.
- `init` vs `init2` ambiguity requires implementation/caller policy for preferred path.

### Study notes
- Treat this header as interface definition only; behavior, expected dict keys, and param schema live in implementations/related docs.
- Follow method-version comments (`since 0.3.58`, `version 1:2`, `1:3`) to map runtime capability checks.
- For research continuity, inspect concrete AEC backends to learn:
  - expected `args` keys,
  - `enum_props/get_params/set_params` POD formats,
  - activation semantics and real latency reporting.

